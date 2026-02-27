#!/usr/bin/env python3
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import fnmatch
import json
import sys
import time
from pathlib import Path

import boto3
from tqdm import tqdm

REGION = "us-east-1"
CLUSTER_IDENTIFIER = "northone-backoffice-core-prod-redshiftcluster-1fgeptaajucrt"
DATABASE = "backoffice-prod"
DB_USER = "northone"
IAM_ROLE_ARN = "arn:aws:iam::403888327586:role/lambda-s3-redshift-role"
S3_BUCKET = "redshift-export-pwsh-403888327586-20260224194713"
EXPORT_PREFIX_ROOT = "redshift-backup"
POLL_SECONDS = 3
MAX_CONCURRENT_UNLOADS = 3
SORT_TABLES_BY_ESTIMATED_ROWS_ASC = True

# One fixed export namespace. No run-id prompts.
FIXED_EXPORT_ID = "main"
FIXED_EXPORT_PREFIX = f"{EXPORT_PREFIX_ROOT}/{FIXED_EXPORT_ID}"
FIXED_LOCAL_EXPORT_DIR_NAME = f"redshift-backup-{FIXED_EXPORT_ID}"

# Keep False for large datasets so export never triggers full download automatically.
AUTO_DOWNLOAD_AFTER_EXPORT = False

# Default skip list. Patterns match schema.table, table, and schema.
EXCLUDE_TABLE_GLOBS: list[str] = ["__segment*"]

SCRIPT_DIR = Path(__file__).resolve().parent
TABLE_LIST_PATH = SCRIPT_DIR / "backofffice-prod-tables.json"
LOCAL_EXPORTS_ROOT = SCRIPT_DIR / "exports"
COMPLETION_MARKER_FILE = "__UNLOAD_COMPLETE__.json"

TERMINAL_STATUSES = {"FINISHED", "FAILED", "ABORTED"}

session = boto3.Session(region_name=REGION)
redshift_data = session.client("redshift-data")
s3 = session.client("s3")
sts = session.client("sts")


def quote_identifier(value: str) -> str:
    return '"' + value.replace('"', '""') + '"'


def format_gb(size_bytes: int) -> str:
    return f"{size_bytes / (1024 ** 3):.2f}"


def format_mb(size_bytes: int) -> str:
    return f"{size_bytes / (1024 ** 2):.2f}"


def print_table(rows: list[dict], columns: list[tuple[str, str]]) -> None:
    if not rows:
        print("(none)")
        return

    widths: dict[str, int] = {}
    for header, key in columns:
        widths[key] = len(header)

    for row in rows:
        for header, key in columns:
            widths[key] = max(widths[key], len(str(row.get(key, ""))))

    header_line = "  ".join(f"{header:<{widths[key]}}" for header, key in columns)
    separator = "  ".join("-" * widths[key] for _, key in columns)
    print(header_line)
    print(separator)

    for row in rows:
        print("  ".join(f"{str(row.get(key, '')):<{widths[key]}}" for _, key in columns))


def read_single_char() -> str:
    if not sys.stdin.isatty():
        return sys.stdin.read(1)

    try:
        import msvcrt  # type: ignore

        return str(msvcrt.getwch())
    except ImportError:
        import termios
        import tty

        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            return sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


def read_menu_key(prompt: str, valid_keys: set[str]) -> str:
    upper_valid = {k.upper() for k in valid_keys}

    while True:
        print(prompt, end="", flush=True)
        key = read_single_char().upper()
        if not key:
            return "X"
        if key in {"\r", "\n"}:
            continue
        print(key)
        if key in upper_valid:
            return key


def parse_runtime_exclude_globs() -> list[str]:
    parser = argparse.ArgumentParser(description="Redshift E2E Export + S3 Monitor")
    parser.add_argument(
        "--exclude-glob",
        action="append",
        default=[],
        help="Repeatable glob pattern to skip tables (matches schema.table, table, and schema). Supports comma-separated values.",
    )
    args = parser.parse_args()

    patterns: list[str] = []
    for raw_value in args.exclude_glob:
        for part in str(raw_value).split(","):
            cleaned = part.strip()
            if cleaned:
                patterns.append(cleaned)

    return patterns


def should_skip_table(schema: str, table: str, exclude_globs: list[str]) -> bool:
    table_ref = f"{schema}.{table}".lower()
    schema_l = schema.lower()
    table_l = table.lower()

    for pattern in exclude_globs:
        pat = pattern.lower()
        if fnmatch.fnmatchcase(table_ref, pat):
            return True
        if fnmatch.fnmatchcase(table_l, pat):
            return True
        if fnmatch.fnmatchcase(schema_l, pat):
            return True

    return False


def load_table_targets(exclude_globs: list[str]) -> tuple[list[tuple[str, str]], int]:
    items = json.loads(TABLE_LIST_PATH.read_text())

    seen: set[tuple[str, str]] = set()
    tables: list[tuple[str, str]] = []
    excluded_count = 0

    for item in items:
        schema = str(item.get("schema", ""))
        table = str(item.get("name", ""))
        table_type = str(item.get("type", ""))

        if not schema or not table:
            continue
        if table_type not in {"TABLE", "EXTERNAL TABLE"}:
            continue
        if schema in {"pg_catalog", "information_schema"}:
            continue
        if should_skip_table(schema, table, exclude_globs):
            excluded_count += 1
            continue

        key = (schema, table)
        if key in seen:
            continue

        seen.add(key)
        tables.append(key)

    tables.sort(key=lambda x: (x[0], x[1]))
    return tables, excluded_count


def record_field_value(field: dict) -> str | int | float | bool | None:
    if "stringValue" in field:
        return field["stringValue"]
    if "longValue" in field:
        return int(field["longValue"])
    if "doubleValue" in field:
        return float(field["doubleValue"])
    if "booleanValue" in field:
        return bool(field["booleanValue"])
    return None


def query_rows(sql: str) -> list[list[str | int | float | bool | None]]:
    response = redshift_data.execute_statement(
        ClusterIdentifier=CLUSTER_IDENTIFIER,
        Database=DATABASE,
        DbUser=DB_USER,
        Sql=sql,
    )
    statement_id = response["Id"]

    while True:
        time.sleep(POLL_SECONDS)
        status = redshift_data.describe_statement(Id=statement_id)
        current_status = str(status.get("Status", "UNKNOWN"))
        if current_status == "FINISHED":
            break
        if current_status in {"FAILED", "ABORTED"}:
            return []

    rows: list[list[str | int | float | bool | None]] = []
    next_token: str | None = None
    while True:
        params: dict[str, str] = {"Id": statement_id}
        if next_token:
            params["NextToken"] = next_token
        result = redshift_data.get_statement_result(**params)
        for record in result.get("Records", []):
            rows.append([record_field_value(field) for field in record])
        next_token = result.get("NextToken")
        if not next_token:
            break

    return rows


def fetch_estimated_row_counts() -> dict[tuple[str, str], int]:
    sql = (
        'SELECT "schema", "table", tbl_rows '
        "FROM svv_table_info "
        "WHERE \"schema\" NOT IN ('pg_catalog', 'information_schema')"
    )
    rows = query_rows(sql)
    estimates: dict[tuple[str, str], int] = {}

    for row in rows:
        if len(row) < 3:
            continue
        schema = str(row[0] or "")
        table = str(row[1] or "")
        tbl_rows = row[2]
        if not schema or not table or tbl_rows is None:
            continue
        estimates[(schema, table)] = int(float(tbl_rows))

    return estimates


def execute_redshift_statement(sql: str, progress_label: str) -> dict:
    response = redshift_data.execute_statement(
        ClusterIdentifier=CLUSTER_IDENTIFIER,
        Database=DATABASE,
        DbUser=DB_USER,
        Sql=sql,
    )
    statement_id = response["Id"]
    started_at = time.time()
    last_status = ""
    last_heartbeat_at = started_at

    tqdm.write(f"{progress_label} STATEMENT {statement_id}")

    while True:
        time.sleep(POLL_SECONDS)
        status = redshift_data.describe_statement(Id=statement_id)
        current_status = str(status.get("Status", "UNKNOWN"))
        now = time.time()

        if current_status != last_status:
            tqdm.write(f"{progress_label} REDSHIFT {current_status}")
            last_status = current_status
            last_heartbeat_at = now
        elif current_status not in TERMINAL_STATUSES and (now - last_heartbeat_at) >= 60:
            elapsed = int(now - started_at)
            tqdm.write(f"{progress_label} REDSHIFT {current_status} ({elapsed}s)")
            last_heartbeat_at = now

        if current_status in TERMINAL_STATUSES:
            status["Id"] = statement_id
            return status


def unload_table(schema: str, table: str, run_prefix: str, progress_label: str) -> dict:
    quoted_schema = quote_identifier(schema)
    quoted_table = quote_identifier(table)
    table_prefix = f"{run_prefix}/{schema}/{table}/"
    s3_target = f"s3://{S3_BUCKET}/{table_prefix}part_"
    escaped_target = s3_target.replace("'", "''")

    sql = (
        f"UNLOAD ('SELECT * FROM {quoted_schema}.{quoted_table}')\n"
        f"TO '{escaped_target}'\n"
        f"IAM_ROLE '{IAM_ROLE_ARN}'\n"
        "FORMAT AS PARQUET\n"
        "ALLOWOVERWRITE\n"
        "PARALLEL ON;"
    )

    result = execute_redshift_statement(sql, progress_label)
    return {
        "schema": schema,
        "table": table,
        "status": result.get("Status", "UNKNOWN"),
        "error": result.get("Error", ""),
        "statement_id": result.get("Id", ""),
        "table_prefix": table_prefix,
    }


def list_s3_objects(prefix: str):
    paginator = s3.get_paginator("list_objects_v2")
    for page in paginator.paginate(Bucket=S3_BUCKET, Prefix=prefix):
        for obj in page.get("Contents", []):
            yield obj


def completion_marker_key(table_prefix: str) -> str:
    return f"{table_prefix}{COMPLETION_MARKER_FILE}"


def s3_prefix_stats(prefix: str) -> tuple[int, int]:
    files = 0
    total_bytes = 0
    marker_key = completion_marker_key(prefix)

    for obj in list_s3_objects(prefix):
        key = str(obj.get("Key", ""))
        if key.endswith("/"):
            continue
        if key == marker_key:
            continue

        files += 1
        total_bytes += int(obj.get("Size", 0))

    return files, total_bytes


def read_completion_marker(table_prefix: str) -> dict | None:
    marker_key = completion_marker_key(table_prefix)
    response = s3.list_objects_v2(Bucket=S3_BUCKET, Prefix=marker_key, MaxKeys=1)
    for obj in response.get("Contents", []):
        if str(obj.get("Key", "")) == marker_key:
            body = s3.get_object(Bucket=S3_BUCKET, Key=marker_key)["Body"].read().decode("utf-8")
            return json.loads(body)
    return None


def write_completion_marker(table_prefix: str, schema: str, table: str, files: int, total_bytes: int, statement_id: str) -> None:
    marker_key = completion_marker_key(table_prefix)
    payload = {
        "schema": schema,
        "table": table,
        "files": files,
        "bytes": total_bytes,
        "statement_id": statement_id,
        "completed_at_unix": int(time.time()),
        "export_id": FIXED_EXPORT_ID,
    }
    s3.put_object(
        Bucket=S3_BUCKET,
        Key=marker_key,
        Body=json.dumps(payload).encode("utf-8"),
        ContentType="application/json",
    )


def delete_completion_marker(table_prefix: str) -> None:
    marker_key = completion_marker_key(table_prefix)
    s3.delete_object(Bucket=S3_BUCKET, Key=marker_key)


def is_table_confirmed_complete(table_prefix: str) -> tuple[bool, int, int]:
    marker = read_completion_marker(table_prefix)
    if not marker:
        return False, 0, 0

    expected_files = int(marker.get("files", -1))
    expected_bytes = int(marker.get("bytes", -1))
    if expected_files < 0 or expected_bytes < 0:
        return False, 0, 0

    actual_files, actual_bytes = s3_prefix_stats(table_prefix)
    if actual_files == expected_files and actual_bytes == expected_bytes:
        return True, actual_files, actual_bytes

    return False, actual_files, actual_bytes


def local_dir_stats(path: Path) -> tuple[int, int]:
    if not path.exists():
        return 0, 0

    files = 0
    total_bytes = 0

    for item in path.rglob("*"):
        if item.is_file():
            files += 1
            total_bytes += item.stat().st_size

    return files, total_bytes


def download_prefix(prefix: str, local_root: Path) -> dict:
    local_root.mkdir(parents=True, exist_ok=True)

    downloaded_files = 0
    downloaded_bytes = 0
    skipped_files = 0
    skipped_bytes = 0

    pbar = tqdm(desc="Download files", unit="file")
    for obj in list_s3_objects(prefix):
        key = str(obj.get("Key", ""))
        size = int(obj.get("Size", 0))

        if key.endswith("/"):
            continue

        relative = key[len(prefix) :] if key.startswith(prefix) else key
        if not relative:
            continue

        target_path = local_root / relative
        target_path.parent.mkdir(parents=True, exist_ok=True)

        if target_path.exists() and target_path.is_file() and target_path.stat().st_size == size:
            skipped_files += 1
            skipped_bytes += size
            pbar.update(1)
            pbar.set_postfix(downloaded=downloaded_files, skipped=skipped_files)
            continue

        s3.download_file(S3_BUCKET, key, str(target_path))
        downloaded_files += 1
        downloaded_bytes += size
        pbar.update(1)
        pbar.set_postfix(downloaded=downloaded_files, skipped=skipped_files)

    pbar.close()

    return {
        "downloaded_files": downloaded_files,
        "downloaded_bytes": downloaded_bytes,
        "skipped_files": skipped_files,
        "skipped_bytes": skipped_bytes,
    }


def export_database(exclude_globs: list[str]) -> None:
    run_prefix = FIXED_EXPORT_PREFIX
    local_run_dir = LOCAL_EXPORTS_ROOT / FIXED_LOCAL_EXPORT_DIR_NAME
    local_run_dir.mkdir(parents=True, exist_ok=True)

    tables, excluded_count = load_table_targets(exclude_globs)
    if SORT_TABLES_BY_ESTIMATED_ROWS_ASC:
        print("Loading estimated row counts from svv_table_info (metadata only)...")
        estimates = fetch_estimated_row_counts()
        known_count = sum(1 for table_key in tables if table_key in estimates)
        unknown_count = len(tables) - known_count
        tables.sort(
            key=lambda table_key: (
                0,
                estimates[table_key],
                table_key[0],
                table_key[1],
            )
            if table_key in estimates
            else (
                1,
                0,
                table_key[0],
                table_key[1],
            )
        )
        print(
            "Table ordering: estimated rows ascending "
            f"(known={known_count}, unknown={unknown_count})"
        )
    total = len(tables)

    print("")
    print(f"Export namespace: {FIXED_EXPORT_ID}")
    print(f"S3 prefix: s3://{S3_BUCKET}/{run_prefix}/")
    print("Resume mode: strict (table skipped only when completion marker + exact file/size match is confirmed)")
    print(f"Max concurrent UNLOADs: {MAX_CONCURRENT_UNLOADS}")
    if exclude_globs:
        print(f"Exclude globs: {', '.join(exclude_globs)}")
    else:
        print("Exclude globs: (none)")
    print(f"Tables excluded by glob: {excluded_count}")
    print(f"Tables to process: {total}")

    success = 0
    skipped = 0
    failures: list[dict] = []
    finished_bytes = 0

    pbar = tqdm(total=total, desc="Export tables", unit="table")
    print(f"UNLOAD workers: {MAX_CONCURRENT_UNLOADS} (strict max concurrent)")

    def process_table_job(job: tuple[int, str, str]) -> dict:
        index, schema, table = job
        table_prefix = f"{run_prefix}/{schema}/{table}/"
        progress_label = f"[{index}/{total}] {schema}.{table}"

        confirmed, existing_files, existing_bytes = is_table_confirmed_complete(table_prefix)
        if confirmed:
            return {
                "kind": "SKIP",
                "index": index,
                "schema": schema,
                "table": table,
                "table_prefix": table_prefix,
                "table_files": existing_files,
                "table_bytes": existing_bytes,
            }

        delete_completion_marker(table_prefix)

        tqdm.write(f"[{index}/{total}] UNLOAD {schema}.{table}")
        result = unload_table(schema, table, run_prefix, progress_label)
        status = str(result.get("status", "UNKNOWN"))

        if status == "FINISHED":
            table_files, table_bytes = s3_prefix_stats(table_prefix)
            write_completion_marker(
                table_prefix=table_prefix,
                schema=schema,
                table=table,
                files=table_files,
                total_bytes=table_bytes,
                statement_id=str(result.get("statement_id", "")),
            )
            return {
                "kind": "SUCCESS",
                "index": index,
                "schema": schema,
                "table": table,
                "table_prefix": table_prefix,
                "table_files": table_files,
                "table_bytes": table_bytes,
            }

        return {
            "kind": "FAILED",
            "index": index,
            "schema": schema,
            "table": table,
                "status": status,
                "error": str(result.get("error", "")),
            }

    with ThreadPoolExecutor(max_workers=MAX_CONCURRENT_UNLOADS) as executor:
        jobs = [(index, schema, table) for index, (schema, table) in enumerate(tables, start=1)]
        futures = [executor.submit(process_table_job, job) for job in jobs]
        for future in as_completed(futures):
            result = future.result()
            kind = str(result.get("kind", "FAILED"))
            index = int(result.get("index", 0))
            schema = str(result.get("schema", ""))
            table = str(result.get("table", ""))

            if kind == "SKIP":
                skipped += 1
                table_prefix = str(result.get("table_prefix", ""))
                table_files = int(result.get("table_files", 0))
                table_bytes = int(result.get("table_bytes", 0))
                tqdm.write(
                    f"[{index}/{total}] SKIP {schema}.{table} "
                    f"(confirmed complete in s3://{S3_BUCKET}/{table_prefix}, files={table_files}, size_mb={format_mb(table_bytes)})"
                )
            elif kind == "SUCCESS":
                success += 1
                table_files = int(result.get("table_files", 0))
                table_bytes = int(result.get("table_bytes", 0))
                finished_bytes += table_bytes
                tqdm.write(
                    f"[{index}/{total}] STATUS {schema}.{table} => FINISHED "
                    f"(files={table_files}, size_mb={format_mb(table_bytes)})"
                )
            else:
                failures.append(
                    {
                        "schema": schema,
                        "table": table,
                        "status": str(result.get("status", "UNKNOWN")),
                        "error": str(result.get("error", "")),
                    }
                )
                tqdm.write(f"[{index}/{total}] STATUS {schema}.{table} => {result.get('status', 'UNKNOWN')}")

            pbar.update(1)
            pbar.set_postfix(success=success, skipped=skipped, failed=len(failures))

    pbar.close()

    print("")
    print(f"Export complete. Success: {success} | Skipped: {skipped} | Failed: {len(failures)} | Total: {total}")
    print(f"Finished tables written size (GB): {format_gb(finished_bytes)}")

    if failures:
        print("Failures:")
        for item in failures:
            print(f"- {item['schema']}.{item['table']} => {item['status']}")

    if AUTO_DOWNLOAD_AFTER_EXPORT:
        print("")
        print("AUTO_DOWNLOAD_AFTER_EXPORT is ON. Downloading now...")
        stats = download_prefix(f"{run_prefix}/", local_run_dir)
        print(f"Downloaded files: {stats['downloaded_files']}")
        print(f"Downloaded size (GB): {format_gb(stats['downloaded_bytes'])}")
        print(f"Skipped existing files: {stats['skipped_files']}")
        print(f"Skipped size (GB): {format_gb(stats['skipped_bytes'])}")
        print(f"Local path: {local_run_dir}")
    else:
        print("")
        print("Auto-download is OFF. Use D action only when you intentionally want to pull data locally.")


def scan_fixed_export() -> dict:
    prefix = f"{FIXED_EXPORT_PREFIX}/"
    table_map: dict[str, dict] = {}
    total_objects = 0
    total_bytes = 0

    for obj in list_s3_objects(prefix):
        key = str(obj.get("Key", ""))
        size = int(obj.get("Size", 0))
        if key.endswith(f"/{COMPLETION_MARKER_FILE}"):
            continue

        total_objects += 1
        total_bytes += size

        parts = key.split("/")
        if len(parts) < 5:
            continue
        if parts[0] != EXPORT_PREFIX_ROOT or parts[1] != FIXED_EXPORT_ID:
            continue

        schema = parts[2]
        table = parts[3]
        if not schema or not table:
            continue

        table_key = f"{schema}.{table}"
        entry = table_map.setdefault(
            table_key,
            {
                "schema": schema,
                "table": table,
                "s3_files": 0,
                "s3_bytes": 0,
            },
        )
        entry["s3_files"] += 1
        entry["s3_bytes"] += size

    local_run_dir = LOCAL_EXPORTS_ROOT / FIXED_LOCAL_EXPORT_DIR_NAME
    local_files, local_bytes = local_dir_stats(local_run_dir)

    table_rows: list[dict] = []
    for table_key in sorted(table_map.keys()):
        row = table_map[table_key]
        local_table_dir = local_run_dir / row["schema"] / row["table"]
        local_table_files, local_table_bytes = local_dir_stats(local_table_dir)

        table_rows.append(
            {
                "schema": row["schema"],
                "table": row["table"],
                "s3_files": row["s3_files"],
                "s3_mb": format_mb(row["s3_bytes"]),
                "local": "YES" if local_table_dir.exists() else "NO",
                "local_files": local_table_files,
                "local_mb": format_mb(local_table_bytes),
            }
        )

    return {
        "total_objects": total_objects,
        "total_bytes": total_bytes,
        "tables": table_rows,
        "local_dir": local_run_dir,
        "local_files": local_files,
        "local_bytes": local_bytes,
    }


def main() -> None:
    identity = sts.get_caller_identity()
    LOCAL_EXPORTS_ROOT.mkdir(parents=True, exist_ok=True)

    runtime_exclude_globs = parse_runtime_exclude_globs()
    active_exclude_globs = EXCLUDE_TABLE_GLOBS + runtime_exclude_globs

    print("Redshift E2E Export + S3 Monitor")
    print(f"AWS account: {identity['Account']}")
    print(f"Bucket: {S3_BUCKET}")
    print(f"Fixed export id: {FIXED_EXPORT_ID}")
    print(f"Fixed S3 prefix: s3://{S3_BUCKET}/{FIXED_EXPORT_PREFIX}/")
    print(f"Local exports root: {LOCAL_EXPORTS_ROOT}")
    if active_exclude_globs:
        print(f"Active exclude globs: {', '.join(active_exclude_globs)}")
    else:
        print("Active exclude globs: (none)")

    start = read_menu_key("Type C to continue or X to exit: ", {"C", "X"})
    if start == "X":
        return

    while True:
        print("")
        print("E  Export/resume fixed dataset")
        print("S  Scan fixed export totals")
        print("X  Exit")

        choice = read_menu_key("Choose action key: ", {"E", "S", "X"})

        if choice == "X":
            break

        if choice == "E":
            export_database(active_exclude_globs)
            continue

        if choice == "S":
            s3.head_bucket(Bucket=S3_BUCKET)
            scan = scan_fixed_export()

            print("")
            print("Bucket exists: YES")
            print(f"Export id: {FIXED_EXPORT_ID}")
            print(f"Total objects under fixed prefix: {scan['total_objects']}")
            print(f"Total size under fixed prefix (GB): {format_gb(scan['total_bytes'])}")
            print(f"Tables present in fixed prefix: {len(scan['tables'])}")
            print(f"Local files in fixed export dir: {scan['local_files']}")
            print(f"Local size in fixed export dir (GB): {format_gb(scan['local_bytes'])}")
            continue


if __name__ == "__main__":
    main()
