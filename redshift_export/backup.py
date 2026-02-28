#!/usr/bin/env python3
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
import fnmatch
import json
import random
from rich.text import Text
from threading import Lock
import time
from pathlib import Path
from typing import Callable, Sequence

import boto3
from textual import events
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Center, Container, Horizontal, Middle
from textual.screen import ModalScreen
from textual.widgets import (
    Button,
    ContentSwitcher,
    DataTable,
    Footer,
    Header,
    Input,
    Label,
    LoadingIndicator,
    OptionList,
    ProgressBar,
    RichLog,
    Rule,
    Static,
    TabbedContent,
    TabPane,
)
from textual.widgets.option_list import Option

from .ui_common import BASE_APP_CSS, format_exception_details

REGION = "us-east-1"
CLUSTER_IDENTIFIER = "northone-backoffice-core-prod-redshiftcluster-1fgeptaajucrt"
DATABASE = "backoffice-prod"
DB_USER = "northone"
IAM_ROLE_ARN = "arn:aws:iam::403888327586:role/lambda-s3-redshift-role"
S3_BUCKET = "redshift-export-pwsh-403888327586-20260224194713"
EXPORT_PREFIX_ROOT = "redshift-backup"
POLL_SECONDS = 3
MAX_CONCURRENT_UNLOADS = 3
SORT_TABLES_BY_ESTIMATED_ROWS_ASC = False

FIXED_EXPORT_ID = "main"
FIXED_EXPORT_PREFIX = f"{EXPORT_PREFIX_ROOT}/{FIXED_EXPORT_ID}"
FIXED_LOCAL_EXPORT_DIR_NAME = f"redshift-backup-{FIXED_EXPORT_ID}"
AUTO_DOWNLOAD_AFTER_EXPORT = False

EXCLUDE_TABLE_GLOBS: list[str] = ["__segment*"]

MODULE_DIR = Path(__file__).resolve().parent
REPO_ROOT = MODULE_DIR.parent
TABLE_LIST_PATH = MODULE_DIR / "backofffice-prod-tables.json"
LOCAL_EXPORTS_ROOT = REPO_ROOT / "exports"
COMPLETION_MARKER_FILE = "__UNLOAD_COMPLETE__.json"

TERMINAL_STATUSES = {"FINISHED", "FAILED", "ABORTED"}

session = boto3.Session(region_name=REGION)
redshift_data = session.client("redshift-data")
s3 = session.client("s3")
sts = session.client("sts")

LogCallback = Callable[[str], None]
ProgressCallback = Callable[[int, int], None]
TableEventCallback = Callable[[str, str, str, str], None]

AUTO_REFRESH_SECONDS = 0
MAX_JOB_LOG_LINES = 1200
MAX_EVENT_LINES = 400
LOADING_ASCII_ART = """
         ###*******+++
       #####*******+++++
##*++++*####*******+++++###*+++
##*++++*####*******++++*###*+++
##*++++*####*******++++*###*+++
##*++++*####*******++++*###*+++
##*++++*####*******++++*###*+++
##*++++*####*******++++*###*+++
##*++++*####*******++++*###*+++
##*++++*####*******++++*###*+++
##*++++*####*******++++*###*+++
##*++++*####*******++++*###*+++
##*++++*####*******+++++###*+++
       #####*******+++++
         ###*******+++
""".strip("\n")

PRELOADER_NOTES = [
    "Loading table targets from configuration",
    "Building Redshift backup snapshot context",
    "Checking S3 bucket access and inventory",
    "Classifying table states from targets and objects",
    "Preparing export controls and job state",
    "Tip: continue working in tabs while exports run",
    "Tip: use Export All for full coverage from one action",
]


def quote_identifier(value: str) -> str:
    return '"' + value.replace('"', '""') + '"'


def format_gb(size_bytes: int) -> str:
    return f"{size_bytes / (1024 ** 3):.2f}"


def format_mb(size_bytes: int) -> str:
    return f"{size_bytes / (1024 ** 2):.2f}"


def display_count(value: int | None, *, loaded: bool, blank_if_zero: bool = False) -> str:
    if not loaded or value is None:
        return "-"
    if blank_if_zero and value == 0:
        return "-"
    return str(value)


def display_size_gb(size_bytes: int | None, *, loaded: bool, blank_if_zero: bool = False) -> str:
    if not loaded or size_bytes is None:
        return "-"
    if blank_if_zero and size_bytes == 0:
        return "-"
    return format_gb(size_bytes)


def display_size_mb(size_bytes: int | None, *, loaded: bool, blank_if_zero: bool = False) -> str:
    if not loaded or size_bytes is None:
        return "-"
    if blank_if_zero and size_bytes == 0:
        return "-"
    return format_mb(size_bytes)


def display_progress(done: int | None, total: int | None) -> str:
    if done is None or total is None:
        return "-"
    if done <= 0 and total <= 0:
        return "-"
    return f"{done}/{total}"


def compact_text(value: str, max_len: int) -> str:
    text = str(value or "").strip()
    if not text:
        return "-"
    if len(text) <= max_len:
        return text
    return f"{text[: max_len - 3]}..."


def format_unix_timestamp(timestamp: float | int | None) -> str:
    if timestamp is None:
        return "-"
    try:
        ts = float(timestamp)
    except (TypeError, ValueError):
        return "-"
    if ts <= 0:
        return "-"
    return datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")


class TableBackupState(str, Enum):
    COMPLETE = "COMPLETE"
    PARTIAL = "PARTIAL"
    MISSING = "MISSING"
    ORPHAN = "ORPHAN"
    ERROR = "ERROR"


def table_state_label(state: TableBackupState) -> str:
    if state == TableBackupState.COMPLETE:
        return "DONE"
    if state == TableBackupState.PARTIAL:
        return "PARTIAL"
    if state == TableBackupState.MISSING:
        return "NOT STARTED"
    if state == TableBackupState.ERROR:
        return "ERROR"
    if state == TableBackupState.ORPHAN:
        return "EXTRA"
    return state.value


@dataclass
class TableStateRow:
    schema: str
    table: str
    table_ref: str
    target_listed: bool
    state: TableBackupState
    s3_files: int
    s3_bytes: int
    last_update: str
    local: str
    local_files: int
    local_bytes: int
    error: str | None = None

    @property
    def s3_mb(self) -> str:
        return format_mb(self.s3_bytes)


@dataclass
class BackupSnapshot:
    collected_at: float
    account: str
    bucket_access: str
    context_error: str
    table_rows: list[TableStateRow]
    target_tables: set[tuple[str, str]]
    totals: dict[str, int]
    global_inventory_summary: dict[str, int]


@dataclass
class ExportJobState:
    job_id: int
    scope_type: str
    scope_label: str
    table_key: tuple[str, str] | None
    strict_skip_checks: bool = False
    status: str = "RUNNING"
    started_at: float = field(default_factory=time.time)
    finished_at: float | None = None
    progress_done: int = 0
    progress_total: int = 0
    current_table: str = "-"
    current_phase: str = "-"
    current_status: str = "-"
    summary: dict | None = None
    error: str | None = None
    logs: list[str] = field(default_factory=list)

    @property
    def started_text(self) -> str:
        return format_unix_timestamp(self.started_at)

    @property
    def finished_text(self) -> str:
        return format_unix_timestamp(self.finished_at)


def normalize_exclude_patterns(values: Sequence[str]) -> list[str]:
    patterns: list[str] = []
    for raw_value in values:
        for part in str(raw_value).split(","):
            cleaned = part.strip()
            if cleaned:
                patterns.append(cleaned)
    return patterns


def parse_runtime_exclude_globs(argv: Sequence[str] | None = None) -> list[str]:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument(
        "--exclude-glob",
        action="append",
        default=[],
        help="Repeatable glob pattern to skip tables. Matches schema.table, table, and schema.",
    )
    args, _ = parser.parse_known_args(argv)
    return normalize_exclude_patterns(args.exclude_glob)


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
    items = json.loads(TABLE_LIST_PATH.read_text(encoding="utf-8"))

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


def execute_redshift_statement(sql: str, progress_label: str, log: LogCallback) -> dict:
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

    log(f"{progress_label} STATEMENT {statement_id}")

    while True:
        time.sleep(POLL_SECONDS)
        status = redshift_data.describe_statement(Id=statement_id)
        current_status = str(status.get("Status", "UNKNOWN"))
        now = time.time()

        if current_status != last_status:
            log(f"{progress_label} REDSHIFT {current_status}")
            last_status = current_status
            last_heartbeat_at = now
        elif current_status not in TERMINAL_STATUSES and (now - last_heartbeat_at) >= 60:
            elapsed = int(now - started_at)
            log(f"{progress_label} REDSHIFT {current_status} elapsed={elapsed}s")
            last_heartbeat_at = now

        if current_status in TERMINAL_STATUSES:
            status["Id"] = statement_id
            return status


def unload_table(
    schema: str,
    table: str,
    run_prefix: str,
    progress_label: str,
    log: LogCallback,
) -> dict:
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

    result = execute_redshift_statement(sql, progress_label, log)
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


def is_s3_not_found_error(error: BaseException) -> bool:
    response = getattr(error, "response", None)
    if not isinstance(response, dict):
        return False
    error_data = response.get("Error", {})
    if not isinstance(error_data, dict):
        return False
    code = str(error_data.get("Code", ""))
    return code in {"NoSuchKey", "404", "NotFound"}


def read_completion_marker_with_error(table_prefix: str) -> tuple[dict | None, str | None]:
    marker_key = completion_marker_key(table_prefix)
    try:
        body = s3.get_object(Bucket=S3_BUCKET, Key=marker_key)["Body"].read().decode("utf-8")
    except Exception as error:
        if is_s3_not_found_error(error):
            return None, None
        return None, format_exception_details(error)

    try:
        payload = json.loads(body)
    except Exception as error:
        return None, f"Marker parse error: {type(error).__name__}: {error}"

    if not isinstance(payload, dict):
        return None, "Marker parse error: payload is not an object"
    return payload, None


def read_completion_marker(table_prefix: str) -> dict | None:
    payload, error = read_completion_marker_with_error(table_prefix)
    if error:
        return None
    return payload


def write_completion_marker(
    table_prefix: str,
    schema: str,
    table: str,
    files: int,
    total_bytes: int,
    statement_id: str,
) -> None:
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


def is_table_confirmed_complete_from_inventory(
    table_prefix: str,
    actual_files: int,
    actual_bytes: int,
) -> tuple[bool, int, int]:
    marker_payload, marker_error = read_completion_marker_with_error(table_prefix)
    if marker_error or marker_payload is None:
        return False, actual_files, actual_bytes

    try:
        expected_files = int(marker_payload.get("files", -1))
        expected_bytes = int(marker_payload.get("bytes", -1))
    except Exception:
        return False, actual_files, actual_bytes

    if expected_files < 0 or expected_bytes < 0:
        return False, actual_files, actual_bytes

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


def build_export_inventory() -> dict:
    prefix = f"{FIXED_EXPORT_PREFIX}/"
    table_map: dict[str, dict] = {}
    marker_table_refs: set[str] = set()
    total_objects = 0
    total_bytes = 0

    for obj in list_s3_objects(prefix):
        key = str(obj.get("Key", ""))
        size = int(obj.get("Size", 0))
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
        if key.endswith(f"/{COMPLETION_MARKER_FILE}"):
            marker_table_refs.add(table_key)
            table_map.setdefault(
                table_key,
                {
                    "schema": schema,
                    "table": table,
                    "s3_files": 0,
                    "s3_bytes": 0,
                },
            )
            continue

        total_objects += 1
        total_bytes += size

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
                "s3_bytes": row["s3_bytes"],
                "s3_mb": format_mb(row["s3_bytes"]),
                "local": "YES" if local_table_dir.exists() else "NO",
                "local_files": local_table_files,
                "local_bytes": local_table_bytes,
                "local_mb": format_mb(local_table_bytes),
            }
        )

    return {
        "total_objects": total_objects,
        "total_bytes": total_bytes,
        "tables": table_rows,
        "marker_table_refs": sorted(marker_table_refs),
        "local_dir": local_run_dir,
        "local_files": local_files,
        "local_bytes": local_bytes,
    }


def classify_table_state(
    schema: str,
    table: str,
    *,
    target_listed: bool,
    s3_files: int,
    s3_bytes: int,
    marker_exists: bool,
    local: str,
    local_files: int,
    local_bytes: int,
) -> TableStateRow:
    table_ref = f"{schema}.{table}"
    last_update = "-"
    error_text: str | None = None
    state = TableBackupState.MISSING if target_listed else TableBackupState.ORPHAN

    if marker_exists:
        state = TableBackupState.COMPLETE if target_listed else TableBackupState.ORPHAN
    else:
        if s3_files > 0:
            state = TableBackupState.PARTIAL if target_listed else TableBackupState.ORPHAN
        else:
            state = TableBackupState.MISSING if target_listed else TableBackupState.ORPHAN

    if not target_listed and state != TableBackupState.ERROR:
        state = TableBackupState.ORPHAN

    return TableStateRow(
        schema=schema,
        table=table,
        table_ref=table_ref,
        target_listed=target_listed,
        state=state,
        s3_files=s3_files,
        s3_bytes=s3_bytes,
        last_update=last_update,
        local=local,
        local_files=local_files,
        local_bytes=local_bytes,
        error=error_text,
    )


def collect_backup_snapshot(
    exclude_globs: list[str],
) -> BackupSnapshot:
    collected_at = time.time()
    account = "unavailable"
    bucket_access = "unknown"
    errors: list[str] = []

    try:
        account = str(sts.get_caller_identity()["Account"])
    except Exception as error:
        errors.append(f"STS: {format_exception_details(error)}")

    inventory_data: dict | None = None
    try:
        s3.head_bucket(Bucket=S3_BUCKET)
        bucket_access = "yes"
        inventory_data = build_export_inventory()
    except Exception as error:
        bucket_access = "no"
        errors.append(f"S3 inventory: {format_exception_details(error)}")

    target_tables: list[tuple[str, str]] = []
    excluded_count = 0
    try:
        target_tables, excluded_count = load_table_targets(exclude_globs)
    except Exception as error:
        errors.append(f"Table list: {format_exception_details(error)}")

    target_set = set(target_tables)

    inventory_by_key: dict[tuple[str, str], dict] = {}
    marker_table_keys: set[tuple[str, str]] = set()
    global_inventory_summary = {
        "total_objects": 0,
        "total_bytes": 0,
        "table_count": 0,
        "local_files": 0,
        "local_bytes": 0,
        "excluded_count": excluded_count,
    }

    if inventory_data is not None:
        global_inventory_summary = {
            "total_objects": int(inventory_data.get("total_objects", 0)),
            "total_bytes": int(inventory_data.get("total_bytes", 0)),
            "table_count": len(inventory_data.get("tables", [])),
            "local_files": int(inventory_data.get("local_files", 0)),
            "local_bytes": int(inventory_data.get("local_bytes", 0)),
            "excluded_count": excluded_count,
        }

        marker_refs = inventory_data.get("marker_table_refs", [])
        if isinstance(marker_refs, list):
            for ref in marker_refs:
                if not isinstance(ref, str) or "." not in ref:
                    continue
                schema, table = ref.split(".", 1)
                marker_table_keys.add((schema, table))

        for row in inventory_data.get("tables", []):
            schema = str(row.get("schema", ""))
            table = str(row.get("table", ""))
            if not schema or not table:
                continue
            inventory_by_key[(schema, table)] = row

    all_table_keys = sorted(target_set | set(inventory_by_key.keys()) | marker_table_keys)
    table_rows: list[TableStateRow] = []
    for schema, table in all_table_keys:
        inventory_row = inventory_by_key.get((schema, table), {})
        table_rows.append(
            classify_table_state(
                schema=schema,
                table=table,
                target_listed=(schema, table) in target_set,
                s3_files=int(inventory_row.get("s3_files", 0)),
                s3_bytes=int(inventory_row.get("s3_bytes", 0)),
                marker_exists=(schema, table) in marker_table_keys,
                local=str(inventory_row.get("local", "NO")),
                local_files=int(inventory_row.get("local_files", 0)),
                local_bytes=int(inventory_row.get("local_bytes", 0)),
            )
        )

    complete_target = sum(
        1
        for row in table_rows
        if row.target_listed and row.state == TableBackupState.COMPLETE
    )
    partial_target = sum(
        1 for row in table_rows if row.target_listed and row.state == TableBackupState.PARTIAL
    )
    missing_target = sum(
        1 for row in table_rows if row.target_listed and row.state == TableBackupState.MISSING
    )
    error_target = sum(
        1 for row in table_rows if row.target_listed and row.state == TableBackupState.ERROR
    )
    orphan_total = sum(1 for row in table_rows if row.state == TableBackupState.ORPHAN)
    total_target = len(target_set)
    completion_percent = int((complete_target / total_target) * 100) if total_target > 0 else 0

    totals = {
        "target_tables": total_target,
        "complete_target": complete_target,
        "partial_target": partial_target,
        "missing_target": missing_target,
        "error_target": error_target,
        "orphan_total": orphan_total,
        "completion_percent": completion_percent,
    }

    context_error = " | ".join(errors) if errors else "-"
    return BackupSnapshot(
        collected_at=collected_at,
        account=account,
        bucket_access=bucket_access,
        context_error=context_error,
        table_rows=table_rows,
        target_tables=target_set,
        totals=totals,
        global_inventory_summary=global_inventory_summary,
    )


def export_database(
    exclude_globs: list[str],
    *,
    log: LogCallback | None = None,
    progress: ProgressCallback | None = None,
    on_table_event: TableEventCallback | None = None,
    include_schemas: set[str] | None = None,
    include_tables: set[tuple[str, str]] | None = None,
    strict_skip_checks: bool = False,
) -> dict:
    emit = log or (lambda _: None)
    on_progress = progress or (lambda _done, _total: None)
    strict_skip_checks = False

    run_prefix = FIXED_EXPORT_PREFIX
    local_run_dir = LOCAL_EXPORTS_ROOT / FIXED_LOCAL_EXPORT_DIR_NAME
    local_run_dir.mkdir(parents=True, exist_ok=True)

    tables, excluded_count = load_table_targets(exclude_globs)
    if include_schemas is not None:
        tables = [table_key for table_key in tables if table_key[0] in include_schemas]
    if include_tables is not None:
        tables = [table_key for table_key in tables if table_key in include_tables]
    if SORT_TABLES_BY_ESTIMATED_ROWS_ASC and len(tables) > 1:
        try:
            emit("Loading estimated row counts from svv_table_info")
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
            emit(
                "Table ordering: estimated rows ascending "
                f"known={known_count} unknown={unknown_count}"
            )
        except Exception as error:
            emit(f"Failed loading estimated row counts; continuing with schema order: {error}")
    else:
        emit("Table ordering: schema order (row-count prequery disabled)")

    total = len(tables)
    emit(f"Export namespace: {FIXED_EXPORT_ID}")
    emit(f"S3 prefix: s3://{S3_BUCKET}/{run_prefix}/")
    emit("Resume mode: deep skip verification disabled")
    emit(f"Max concurrent UNLOADs: {MAX_CONCURRENT_UNLOADS}")
    if exclude_globs:
        emit(f"Exclude globs: {', '.join(exclude_globs)}")
    else:
        emit("Exclude globs: none")
    emit(f"Tables excluded by glob: {excluded_count}")
    emit(f"Tables to process: {total}")
    emit("Strict skip verification: disabled")

    inventory_skip_enabled = strict_skip_checks and (include_tables is None or total > 25)
    inventory_counts_by_ref: dict[str, tuple[int, int]] = {}
    inventory_marker_refs: set[str] = set()
    if inventory_skip_enabled:
        try:
            emit("Building shared S3 inventory for strict skip checks")
            inventory_data = build_export_inventory()
            marker_refs = inventory_data.get("marker_table_refs", [])
            if isinstance(marker_refs, list):
                inventory_marker_refs = {str(ref) for ref in marker_refs if isinstance(ref, str)}
            for row in inventory_data.get("tables", []):
                schema = str(row.get("schema", ""))
                table = str(row.get("table", ""))
                if not schema or not table:
                    continue
                table_ref = f"{schema}.{table}"
                inventory_counts_by_ref[table_ref] = (
                    int(row.get("s3_files", 0)),
                    int(row.get("s3_bytes", 0)),
                )
            emit(
                "Shared inventory ready "
                f"tables={len(inventory_counts_by_ref)} markers={len(inventory_marker_refs)}"
            )
        except Exception as error:
            emit(f"Shared inventory failed; falling back to per-table checks: {format_exception_details(error)}")
            inventory_skip_enabled = False

    success = 0
    skipped = 0
    failures: list[dict] = []
    finished_bytes = 0
    done = 0
    on_progress(done, total)

    def process_table_job(job: tuple[int, str, str]) -> dict:
        index, schema, table = job
        table_ref = f"{schema}.{table}"
        table_prefix = f"{run_prefix}/{schema}/{table}/"

        try:
            precheck_status = "VERIFY" if strict_skip_checks else "PREP"
            if on_table_event:
                on_table_event(schema, table, "TABLE", precheck_status)
            emit(f"[{index}/{total}] {precheck_status} {schema}.{table}")
            if strict_skip_checks:
                if inventory_skip_enabled:
                    existing_files, existing_bytes = inventory_counts_by_ref.get(table_ref, (0, 0))
                    if table_ref in inventory_marker_refs:
                        confirmed, existing_files, existing_bytes = is_table_confirmed_complete_from_inventory(
                            table_prefix,
                            existing_files,
                            existing_bytes,
                        )
                    else:
                        confirmed = False
                else:
                    confirmed, existing_files, existing_bytes = is_table_confirmed_complete(table_prefix)
            else:
                confirmed = False
                existing_files = 0
                existing_bytes = 0
            if confirmed:
                if on_table_event:
                    on_table_event(schema, table, "TABLE", "SKIP")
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

            progress_label = f"[{index}/{total}] {schema}.{table}"
            emit(f"[{index}/{total}] UNLOAD {schema}.{table}")
            if on_table_event:
                on_table_event(schema, table, "TABLE", "RUNNING")
            result = unload_table(schema, table, run_prefix, progress_label, emit)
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
                if on_table_event:
                    on_table_event(schema, table, "TABLE", "FINISHED")
                return {
                    "kind": "SUCCESS",
                    "index": index,
                    "schema": schema,
                    "table": table,
                    "table_prefix": table_prefix,
                    "table_files": table_files,
                    "table_bytes": table_bytes,
                }

            if on_table_event:
                on_table_event(schema, table, "TABLE", status)
            return {
                "kind": "FAILED",
                "index": index,
                "schema": schema,
                "table": table,
                "status": status,
                "error": str(result.get("error", "")),
            }
        except Exception as error:
            if on_table_event:
                on_table_event(schema, table, "TABLE", "ERROR")
            return {
                "kind": "FAILED",
                "index": index,
                "schema": schema,
                "table": table,
                "status": "ERROR",
                "error": format_exception_details(error),
            }

    jobs = [(index, schema, table) for index, (schema, table) in enumerate(tables, start=1)]
    with ThreadPoolExecutor(max_workers=MAX_CONCURRENT_UNLOADS) as executor:
        futures = [executor.submit(process_table_job, job) for job in jobs]
        for future in as_completed(futures):
            done += 1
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
                emit(
                    f"[{index}/{total}] SKIP {schema}.{table} "
                    f"confirmed complete in s3://{S3_BUCKET}/{table_prefix} "
                    f"files={table_files} size_mb={format_mb(table_bytes)}"
                )
            elif kind == "SUCCESS":
                success += 1
                table_files = int(result.get("table_files", 0))
                table_bytes = int(result.get("table_bytes", 0))
                finished_bytes += table_bytes
                emit(
                    f"[{index}/{total}] STATUS {schema}.{table} => FINISHED "
                    f"files={table_files} size_mb={format_mb(table_bytes)}"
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
                emit(
                    f"[{index}/{total}] STATUS {schema}.{table} => {result.get('status', 'UNKNOWN')}"
                )

            on_progress(done, total)

    emit(
        f"Export complete. Success: {success} | Skipped: {skipped} | "
        f"Failed: {len(failures)} | Total: {total}"
    )
    emit(f"Finished tables written size GB: {format_gb(finished_bytes)}")

    if failures:
        emit("Failures:")
        for item in failures:
            emit(f"- {item['schema']}.{item['table']} => {item['status']}")

    return {
        "success": success,
        "skipped": skipped,
        "failed": len(failures),
        "total": total,
        "failures": failures,
        "finished_bytes": finished_bytes,
        "excluded_count": excluded_count,
    }


class TableDetailsScreen(ModalScreen[str | None]):
    CSS = """
    TableDetailsScreen {
        background: #0b0f12 75%;
    }

    #table_details_dialog {
        width: 120;
        height: 36;
    }

    #table_details_title {
        text-style: bold;
        width: 100%;
        margin-bottom: 1;
        content-align: center middle;
    }

    #table_details_meta {
        height: 1fr;
        margin-bottom: 1;
    }

    #table_details_hint {
        color: #9ca3af;
        margin-bottom: 1;
        content-align: center middle;
    }

    #table_details_actions {
        width: 100%;
        height: auto;
        align: center middle;
    }

    #table_details_actions > Button {
        min-width: 18;
        margin: 0 1;
    }
    """

    BINDINGS = [
        Binding("right", "export", "next"),
        Binding("enter", "export", "next"),
        Binding("n", "export", "next"),
        Binding("escape", "close", "back"),
        Binding("left", "close", "back"),
        Binding("backspace", "close", "back"),
        Binding("delete", "close", "back"),
    ]

    def __init__(self, row: TableStateRow, account: str, bucket_access: str, context_error: str) -> None:
        super().__init__()
        self._row = row
        self._account = account
        self._bucket_access = bucket_access
        self._context_error = context_error

    def compose(self) -> ComposeResult:
        with Middle():
            with Center():
                with Container(id="table_details_dialog", classes="modal-card"):
                    yield Label(f"Table Details: {self._row.table_ref}", id="table_details_title")
                    yield DataTable(id="table_details_meta", classes="surface-widget")
                    yield Static(
                        "Enter Right N export table   Esc Left Backspace Delete back",
                        id="table_details_hint",
                    )
                    with Horizontal(id="table_details_actions"):
                        yield Button("Export Table", id="export", variant="primary")
                        yield Button("Back to List", id="close")

    def on_mount(self) -> None:
        table = self.query_one("#table_details_meta", DataTable)
        table.add_column("Field", width=24)
        table.add_column("Value", width=82)
        table.cursor_type = "row"
        table.zebra_stripes = True
        rows = [
            ("Table", self._row.table_ref),
            ("Schema", self._row.schema),
            ("Name", self._row.table),
            ("Backup Status", table_state_label(self._row.state)),
            ("Target Listed", "YES" if self._row.target_listed else "NO"),
            ("S3 Files", display_count(self._row.s3_files, loaded=True, blank_if_zero=True)),
            ("S3 MB", display_size_mb(self._row.s3_bytes, loaded=True, blank_if_zero=True)),
            ("Last Update", self._row.last_update),
            ("Local", self._row.local),
            ("Local Files", display_count(self._row.local_files, loaded=True, blank_if_zero=True)),
            ("Local MB", display_size_mb(self._row.local_bytes, loaded=True, blank_if_zero=True)),
            ("AWS Account", self._account),
            ("Bucket Access", self._bucket_access),
            ("Context Error", self._context_error),
            ("S3 Prefix", f"s3://{S3_BUCKET}/{FIXED_EXPORT_PREFIX}/{self._row.schema}/{self._row.table}/"),
            (
                "Local Path",
                str(LOCAL_EXPORTS_ROOT / FIXED_LOCAL_EXPORT_DIR_NAME / self._row.schema / self._row.table),
            ),
        ]
        for field, value in rows:
            table.add_row(field, value)
        self.query_one("#export", Button).focus()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "export":
            self.dismiss("export")
            return
        self.dismiss(None)

    def action_export(self) -> None:
        self.dismiss("export")

    def action_close(self) -> None:
        self.dismiss(None)


class ExportReportScreen(ModalScreen[None]):
    CSS = """
    ExportReportScreen {
        background: #0b0f12 75%;
    }

    #export_report_dialog {
        width: 120;
        height: 36;
    }

    #export_report_title {
        text-style: bold;
        width: 100%;
        margin-bottom: 1;
        content-align: center middle;
    }

    #export_report_summary {
        height: 8;
        margin-bottom: 1;
    }

    #export_report_failures {
        height: 8;
        margin-bottom: 1;
    }

    #export_report_log {
        height: 1fr;
        margin-bottom: 1;
    }
    """

    BINDINGS = [
        Binding("enter", "close", "next"),
        Binding("right", "close", "next"),
        Binding("n", "close", "next"),
        Binding("escape", "close", "back"),
        Binding("left", "close", "back"),
        Binding("backspace", "close", "back"),
        Binding("delete", "close", "back"),
    ]

    def __init__(
        self,
        title: str,
        summary_rows: list[tuple[str, str]],
        failure_rows: list[tuple[str, str, str, str]],
        detail_lines: list[str],
    ) -> None:
        super().__init__()
        self._title = title
        self._summary_rows = summary_rows
        self._failure_rows = failure_rows
        self._detail_lines = detail_lines

    def compose(self) -> ComposeResult:
        with Middle():
            with Center():
                with Container(id="export_report_dialog", classes="modal-card"):
                    yield Label(self._title, id="export_report_title")
                    yield DataTable(id="export_report_summary", classes="surface-widget")
                    yield DataTable(id="export_report_failures", classes="surface-widget")
                    yield RichLog(id="export_report_log", wrap=True, highlight=False, markup=False, classes="surface-widget")
                    with Horizontal(classes="actions"):
                        yield Button("Close", id="close", variant="primary")

    def on_mount(self) -> None:
        summary = self.query_one("#export_report_summary", DataTable)
        summary.add_column("Field", width=24)
        summary.add_column("Value", width=82)
        summary.cursor_type = "row"
        summary.zebra_stripes = True
        for field, value in self._summary_rows:
            summary.add_row(field, value)

        failures = self.query_one("#export_report_failures", DataTable)
        failures.add_column("Status", width=12)
        failures.add_column("Error", width=48)
        failures.add_column("Schema", width=18)
        failures.add_column("Table", width=24)
        failures.cursor_type = "row"
        failures.zebra_stripes = True
        if self._failure_rows:
            for row in self._failure_rows:
                failures.add_row(*row)
        else:
            failures.add_row("-", "-", "-", "-")

        log = self.query_one("#export_report_log", RichLog)
        if self._detail_lines:
            for line in self._detail_lines[-200:]:
                log.write(line)
        else:
            log.write("No details")
        self.query_one("#close", Button).focus()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "close":
            self.dismiss(None)

    def action_close(self) -> None:
        self.dismiss(None)


class ConfigCopyMenuScreen(ModalScreen[str | None]):
    CSS = """
    ConfigCopyMenuScreen {
        background: #0b0f12 75%;
    }

    #config_copy_dialog {
        width: 86;
        height: 14;
    }

    #config_copy_title {
        text-style: bold;
        margin-bottom: 1;
    }

    #config_copy_preview {
        color: #9ca3af;
        margin-bottom: 1;
        height: 3;
    }

    #config_copy_actions {
        width: 100%;
        height: auto;
        align: center middle;
    }

    #config_copy_actions > Button {
        margin: 0 1;
        min-width: 18;
    }
    """

    BINDINGS = [
        Binding("escape", "close", "back"),
        Binding("left", "close", "back"),
        Binding("backspace", "close", "back"),
        Binding("delete", "close", "back"),
    ]

    def __init__(self, field: str, value: str) -> None:
        super().__init__()
        self._field = field
        self._value = value

    def compose(self) -> ComposeResult:
        with Middle():
            with Center():
                with Container(id="config_copy_dialog", classes="modal-card"):
                    yield Label("Configuration Copy", id="config_copy_title")
                    yield Static(
                        f"Field: {compact_text(self._field, 66)}\n"
                        f"Value: {compact_text(self._value, 66)}",
                        id="config_copy_preview",
                    )
                    with Horizontal(id="config_copy_actions"):
                        yield Button("Copy Field", id="copy_field", variant="primary")
                        yield Button("Copy Value", id="copy_value")
                        yield Button("Copy Field=Value", id="copy_pair")
                        yield Button("Cancel", id="close")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        button_id = event.button.id
        if button_id == "copy_field":
            self.dismiss("field")
            return
        if button_id == "copy_value":
            self.dismiss("value")
            return
        if button_id == "copy_pair":
            self.dismiss("pair")
            return
        self.dismiss(None)

    def action_close(self) -> None:
        self.dismiss(None)


class ConfirmQuitScreen(ModalScreen[bool]):
    CSS = """
    ConfirmQuitScreen {
        background: #0b0f12 75%;
    }

    #confirm_quit_dialog {
        width: 86;
        height: auto;
    }

    #confirm_quit_title {
        text-style: bold;
        width: 100%;
        content-align: center middle;
        margin-bottom: 1;
    }

    #confirm_quit_message {
        color: #d1d5db;
        margin-bottom: 1;
    }

    #confirm_quit_hint {
        color: #9ca3af;
        margin-bottom: 1;
        content-align: center middle;
    }

    #confirm_quit_actions {
        width: 100%;
        height: auto;
        align: center middle;
    }

    #confirm_quit_actions > Button {
        min-width: 18;
        margin: 0 1;
    }
    """

    BINDINGS = [
        Binding("enter", "confirm", "next"),
        Binding("right", "confirm", "next"),
        Binding("n", "confirm", "next"),
        Binding("escape", "close", "back"),
        Binding("left", "close", "back"),
        Binding("backspace", "close", "back"),
        Binding("delete", "close", "back"),
    ]

    def __init__(self, active_job: ExportJobState | None) -> None:
        super().__init__()
        self._active_job = active_job

    def compose(self) -> ComposeResult:
        if self._active_job is None:
            message = "Quit redshift_export.backup now?"
        else:
            message = (
                f"Quit now and stop export job #{self._active_job.job_id} "
                f"{self._active_job.scope_label}?"
            )
        with Middle():
            with Center():
                with Container(id="confirm_quit_dialog", classes="modal-card-danger"):
                    yield Label("Confirm Quit", id="confirm_quit_title")
                    yield Static(message, id="confirm_quit_message")
                    yield Static(
                        "Enter Right N quit   Esc Left Backspace Delete cancel",
                        id="confirm_quit_hint",
                    )
                    with Horizontal(id="confirm_quit_actions"):
                        yield Button("Quit", id="confirm", variant="error")
                        yield Button("Cancel", id="close", variant="primary")

    def on_mount(self) -> None:
        self.query_one("#close", Button).focus()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "confirm":
            self.dismiss(True)
            return
        self.dismiss(False)

    def action_confirm(self) -> None:
        self.dismiss(True)

    def action_close(self) -> None:
        self.dismiss(False)


class BackupUI(App[None]):
    TITLE = "redshift_export.backup"
    CSS = (
        BASE_APP_CSS
        + """
    #global_status_bar {
        margin-bottom: 1;
        width: 100%;
        height: auto;
        align: left middle;
    }

    #global_status_left {
        width: auto;
        color: #d1d5db;
    }

    #global_status_center {
        width: 1fr;
    }

    #global_status_right {
        width: auto;
        color: #d1d5db;
        content-align: right middle;
    }

    #main_switcher {
        height: 1fr;
    }

    #preflight_view {
        width: 100%;
        height: 1fr;
        padding: 0 1;
        align: center middle;
        content-align: center middle;
        overflow-y: auto;
    }

    #loading {
        width: 100%;
        height: 1fr;
        align: center middle;
        content-align: center middle;
        overflow-y: auto;
    }

    #loading_panel {
        width: 62;
        height: auto;
        border: round #dc2626;
        background: #121a24;
        padding: 1 2;
        align: center middle;
        content-align: center middle;
        overflow-y: auto;
    }

    #loading_text {
        width: 56;
        color: #d1d5db;
        margin-bottom: 1;
        content-align: center middle;
    }

    #loading_note {
        width: 56;
        color: #9ca3af;
        margin-bottom: 1;
        content-align: center middle;
    }

    #loading_spinner {
        width: 56;
        height: 1;
        margin-bottom: 1;
        color: #dc2626;
        content-align: center middle;
    }

    #loading_art {
        width: 56;
        margin-top: 1;
        margin-bottom: 1;
        color: #dc2626;
        content-align: center middle;
    }

    #backup_tabs {
        height: 1fr;
    }

    #overview_top_row {
        width: 100%;
        height: 11;
        margin-bottom: 1;
    }

    #overview_top_row > .overview-section {
        width: 1fr;
        height: 100%;
        margin-right: 1;
    }

    #overview_top_row > .overview-section:last-child {
        margin-right: 0;
    }

    #overview_state_table {
        height: 1fr;
    }

    #overview_actions {
        width: 100%;
        height: 1fr;
        align: left top;
        padding-top: 1;
    }

    #overview_actions > * {
        width: auto;
        margin-bottom: 1;
    }

    #overview_progress_section {
        width: 100%;
        margin-bottom: 1;
    }

    #overview_progress_row {
        width: 100%;
        height: auto;
        align: left middle;
        margin-top: 1;
        margin-bottom: 1;
    }

    #overview_completion {
        width: 1fr;
        margin-right: 1;
    }

    #overview_completion_percent {
        width: 8;
        color: #f8fafc;
        margin-right: 1;
        content-align: right middle;
    }

    #overview_last_message {
        width: 2fr;
        color: #d1d5db;
        margin-right: 1;
        content-align: left middle;
    }

    #overview_results_section {
        width: 100%;
        min-height: 7;
    }

    #overview_results_table {
        height: auto;
        min-height: 6;
    }

    #tables_hint {
        width: 1fr;
        color: #9ca3af;
        content-align: left middle;
    }

    #tables_completion {
        width: 100%;
        margin-bottom: 1;
    }

    #tables_summary {
        color: #d1d5db;
        margin-bottom: 1;
    }

    #tables_table {
        height: 1fr;
        margin-bottom: 1;
    }

    #tables_footer {
        color: #9ca3af;
    }

    #export_batch_section {
        width: 100%;
        height: auto;
        margin-bottom: 1;
    }

    .export_action_row {
        width: 100%;
        height: auto;
        align: left middle;
        margin-bottom: 1;
    }

    .export_action_row > Button {
        min-width: 28;
        margin-right: 1;
    }

    .export_action_meta {
        width: 1fr;
        height: auto;
        layout: vertical;
        content-align: left top;
    }

    .export_action_count {
        color: #d1d5db;
        margin-bottom: 0;
    }

    .export_action_hint {
        color: #9ca3af;
        width: 1fr;
        content-align: left middle;
    }

    #export_partial_start {
        background: #2563eb;
        color: #ffffff;
    }

    #export_retry_failed_start {
        background: #dc2626;
        color: #ffffff;
    }

    #export_sep_actions {
        margin-bottom: 1;
    }

    #export_search {
        width: 42;
    }

    #export_table_list {
        height: 10;
        margin-bottom: 1;
    }

    #export_sep_status {
        margin-bottom: 1;
    }

    #export_progress {
        width: 100%;
        margin-bottom: 1;
    }

    #export_current {
        color: #9ca3af;
        margin-bottom: 1;
    }

    #export_submission_status {
        color: #9ca3af;
        margin-bottom: 1;
    }

    #export_log {
        height: 1fr;
    }

    #jobs_table {
        height: 10;
        margin-bottom: 1;
    }

    #jobs_summary {
        height: 8;
        margin-bottom: 1;
    }

    #jobs_failures {
        height: 8;
        margin-bottom: 1;
    }

    #jobs_log {
        height: 1fr;
    }

    #config_state {
        color: #9ca3af;
        margin-bottom: 1;
    }

    #config_filter {
        width: 42;
    }

    #config_table {
        height: 1fr;
        margin-bottom: 1;
    }

    #config_error {
        color: #9ca3af;
    }
    """
    )

    BINDINGS = [
        Binding("enter", "activate_selected", "next"),
        Binding("right", "activate_selected", "next"),
        Binding("n", "activate_selected", "next"),
        Binding("escape", "back", "back"),
        Binding("left", "back", "back"),
        Binding("backspace", "back", "back"),
        Binding("delete", "back", "back"),
        Binding("/", "focus_primary_search", "search"),
        Binding("r", "refresh_context", "refresh"),
        Binding("q", "exit", "quit"),
        Binding("ctrl+q", "exit", "quit"),
        Binding("ctrl+c", "exit", "quit"),
    ]

    def __init__(self, runtime_exclude_globs: list[str]) -> None:
        super().__init__()
        self.runtime_exclude_globs = runtime_exclude_globs
        self.active_excludes = list(dict.fromkeys(EXCLUDE_TABLE_GLOBS + runtime_exclude_globs))
        self.state_lock = Lock()

        self.snapshot = BackupSnapshot(
            collected_at=0.0,
            account="loading...",
            bucket_access="unknown",
            context_error="-",
            table_rows=[],
            target_tables=set(),
            totals={
                "target_tables": 0,
                "complete_target": 0,
                "partial_target": 0,
                "missing_target": 0,
                "error_target": 0,
                "orphan_total": 0,
                "completion_percent": 0,
            },
            global_inventory_summary={
                "total_objects": 0,
                "total_bytes": 0,
                "table_count": 0,
                "local_files": 0,
                "local_bytes": 0,
                "excluded_count": 0,
            },
        )
        self.last_context_error = "-"
        self.last_export_error = "-"
        self.last_error_source = "-"
        self.last_execution_message = "Waiting for command"

        self.refresh_in_progress = False
        self.refresh_pending = False
        self.refresh_reason = "manual"
        self.preflight_done = False
        self.preflight_message_count = 0
        self.preflight_note_timer = None
        self.preflight_note_current = ""

        self.job_counter = 0
        self.active_job_id: int | None = None
        self.selected_job_id: int | None = None
        self.jobs: list[ExportJobState] = []
        self.jobs_visible_ids: list[int] = []

        self.visible_table_refs: list[str] = []
        self.table_row_by_ref: dict[str, TableStateRow] = {}
        self.export_visible_refs: list[str] = []
        self.config_visible_rows: list[tuple[str, str]] = []
        self.quit_prompt_open = False

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Container(id="body"):
            with ContentSwitcher(initial="preflight_view", id="main_switcher"):
                with Container(id="preflight_view"):
                    with Container(id="loading"):
                        with Container(id="loading_panel"):
                            yield Label("Preparing backup context", id="loading_text")
                            yield Label("Loading backup context", id="loading_note")
                            yield LoadingIndicator(id="loading_spinner")
                            yield Static(LOADING_ASCII_ART, id="loading_art")
                with Container(id="main_view"):
                    with Horizontal(id="global_status_bar", classes="surface-section"):
                        yield Static("Backup status loading...", id="global_status_left")
                        yield Static("", id="global_status_center")
                        yield Static("Waiting for command", id="global_status_right")
                    with TabbedContent(initial="tab_overview", id="backup_tabs"):
                        with TabPane("Overview", id="tab_overview"):
                            with Container(classes="pane-card"):
                                yield Label("Overview", classes="pane-title")
                                with Horizontal(id="overview_top_row"):
                                    with Container(id="overview_state_section", classes="overview-section surface-section"):
                                        yield DataTable(id="overview_state_table")
                                    with Container(id="overview_actions_section", classes="overview-section surface-section"):
                                        with Container(id="overview_actions"):
                                            yield Button(
                                                "Check Export Progress",
                                                id="overview_open_export",
                                                variant="primary",
                                            )
                                            yield Button(
                                                "Check Job Reports",
                                                id="overview_open_jobs",
                                            )
                                with Container(id="overview_progress_section", classes="surface-section"):
                                    with Horizontal(id="overview_progress_row"):
                                        yield Static("Waiting for command", id="overview_last_message")
                                        yield ProgressBar(total=100, show_eta=False, show_percentage=False, id="overview_completion")
                                        yield Static("-", id="overview_completion_percent")
                                with Container(id="overview_results_section", classes="surface-section"):
                                    yield DataTable(id="overview_results_table")

                        with TabPane("Tables", id="tab_tables"):
                            with Container(classes="pane-card"):
                                yield Label("Tables", classes="pane-title")
                                yield ProgressBar(total=100, show_eta=False, show_percentage=False, id="tables_completion")
                                yield Static("Backup summary loading...", id="tables_summary")
                                with Horizontal(id="tables_actions", classes="actions-row"):
                                    yield Button("Refresh Snapshot", id="tables_refresh", variant="primary")
                                    yield Button("Open Selected Table", id="tables_open")
                                    yield Label("Arrow keys move  Enter opens table details", id="tables_hint")
                                yield DataTable(id="tables_table", classes="surface-widget")
                                yield Static("Rows: -", id="tables_footer")

                        with TabPane("Export", id="tab_export"):
                            with Container(classes="pane-card"):
                                yield Label("Export", classes="pane-title")
                                with Container(id="export_batch_section"):
                                    with Horizontal(classes="export_action_row"):
                                        yield Button("Export All Tables", id="export_all_start", variant="primary")
                                        with Container(classes="export_action_meta"):
                                            yield Label(
                                                "- Tables Available",
                                                id="export_all_count",
                                                classes="export_action_count",
                                            )
                                            yield Label(
                                                "Run export for full target table set without strict skip verification",
                                                classes="export_action_hint",
                                            )
                                    with Horizontal(classes="export_action_row"):
                                        yield Button("Continue Partial Tables", id="export_partial_start")
                                        with Container(classes="export_action_meta"):
                                            yield Label(
                                                "- Tables Available",
                                                id="export_partial_count",
                                                classes="export_action_count",
                                            )
                                            yield Label(
                                                "Run export only for tables currently classified as partial",
                                                classes="export_action_hint",
                                            )
                                    with Horizontal(classes="export_action_row"):
                                        yield Button("Retry Failed Tables", id="export_retry_failed_start")
                                        with Container(classes="export_action_meta"):
                                            yield Label(
                                                "- Tables Available",
                                                id="export_retry_failed_count",
                                                classes="export_action_count",
                                            )
                                            yield Label(
                                                "Retry failures from the most recent job report with failed tables",
                                                classes="export_action_hint",
                                            )
                                yield Rule(id="export_sep_actions")
                                with Horizontal(id="export_single_actions", classes="actions-row"):
                                    yield Input(placeholder="Search table for single export", id="export_search")
                                    yield Button("Export Selected Table", id="export_table_start")
                                yield OptionList(id="export_table_list", classes="surface-widget")
                                yield Rule(id="export_sep_status")
                                yield Static("Ready", id="export_submission_status")
                                yield ProgressBar(total=1, show_eta=False, show_percentage=False, id="export_progress")
                                yield Static("Current: -", id="export_current")
                                yield RichLog(id="export_log", wrap=True, highlight=False, markup=False, classes="surface-widget")

                        with TabPane("Jobs", id="tab_jobs"):
                            with Container(classes="pane-card"):
                                yield Label("Jobs", classes="pane-title")
                                with Horizontal(id="jobs_actions", classes="actions-row"):
                                    yield Button("Open Report", id="jobs_open_report", variant="primary")
                                    yield Button("Refresh", id="jobs_refresh")
                                yield DataTable(id="jobs_table", classes="surface-widget")
                                yield DataTable(id="jobs_summary", classes="surface-widget")
                                yield DataTable(id="jobs_failures", classes="surface-widget")
                                yield RichLog(id="jobs_log", wrap=True, highlight=False, markup=False, classes="surface-widget")

                        with TabPane("Configuration", id="tab_configuration"):
                            with Container(classes="pane-card"):
                                yield Label("Configuration", classes="pane-title")
                                yield Static("Configuration state loading...", id="config_state")
                                with Horizontal(id="config_actions", classes="actions-row"):
                                    yield Button("Refresh Snapshot", id="config_refresh", variant="primary")
                                    yield Input(placeholder="Filter configuration fields", id="config_filter")
                                yield DataTable(id="config_table", classes="surface-widget")
                                yield Static("Last errors: -", id="config_error")
        yield Footer(show_command_palette=False)

    def on_mount(self) -> None:
        loading_panel = self.query_one("#loading_panel", Container)
        loading_panel.border_title = "Loading"
        loading_panel.styles.border_title_color = "#dc2626"
        loading_panel.styles.border_title_align = "center"
        self._set_overview_titles()
        self._init_tables()
        self._refresh_all_widgets()
        self._set_preflight_state(5, "Starting preflight snapshot")
        self._rotate_preflight_note()
        self.preflight_note_timer = self.set_interval(3.5, self._rotate_preflight_note)
        self.action_refresh_context()
        if AUTO_REFRESH_SECONDS > 0:
            self.set_interval(AUTO_REFRESH_SECONDS, self._auto_refresh_tick)

    def _set_overview_titles(self) -> None:
        titled_sections = [
            ("#overview_state_section", "Current State"),
            ("#overview_actions_section", "Actions"),
            ("#overview_progress_section", "Progress"),
            ("#overview_results_section", "Results"),
        ]
        for selector, title in titled_sections:
            section = self.query_one(selector, Container)
            section.border_title = title
            section.styles.border_title_color = "#d4a017"
            section.styles.border_title_align = "left"

    def _init_tables(self) -> None:
        overview_state_table = self.query_one("#overview_state_table", DataTable)
        overview_state_table.add_column("Metric", width=22)
        overview_state_table.add_column("Value", width=24)
        overview_state_table.cursor_type = "none"
        overview_state_table.zebra_stripes = True

        overview_results_table = self.query_one("#overview_results_table", DataTable)
        overview_results_table.add_column("Result", width=22)
        overview_results_table.add_column("Details", width=96)
        overview_results_table.cursor_type = "none"
        overview_results_table.zebra_stripes = True

        tables_table = self.query_one("#tables_table", DataTable)
        tables_table.add_column("Status", width=10)
        tables_table.add_column("Table", width=52)
        tables_table.add_column("S3 GB", width=10)
        tables_table.add_column("S3 Files", width=10)
        tables_table.add_column("Last Update", width=20)
        tables_table.cursor_type = "row"
        tables_table.zebra_stripes = True

        jobs_table = self.query_one("#jobs_table", DataTable)
        jobs_table.add_column("Status", width=12)
        jobs_table.add_column("Scope", width=28)
        jobs_table.add_column("ID", width=6)
        jobs_table.add_column("Started", width=20)
        jobs_table.add_column("Finished", width=20)
        jobs_table.add_column("Success", width=9)
        jobs_table.add_column("Skipped", width=9)
        jobs_table.add_column("Failed", width=9)
        jobs_table.cursor_type = "row"
        jobs_table.zebra_stripes = True

        jobs_summary = self.query_one("#jobs_summary", DataTable)
        jobs_summary.add_column("Field", width=24)
        jobs_summary.add_column("Value", width=56)
        jobs_summary.cursor_type = "row"
        jobs_summary.zebra_stripes = True

        jobs_failures = self.query_one("#jobs_failures", DataTable)
        jobs_failures.add_column("Status", width=12)
        jobs_failures.add_column("Error", width=48)
        jobs_failures.add_column("Schema", width=18)
        jobs_failures.add_column("Table", width=24)
        jobs_failures.cursor_type = "row"
        jobs_failures.zebra_stripes = True

        config_table = self.query_one("#config_table", DataTable)
        config_table.add_column("Field", width=28)
        config_table.add_column("Value", width=68)
        config_table.cursor_type = "row"
        config_table.zebra_stripes = True

    def on_button_pressed(self, event: Button.Pressed) -> None:
        button_id = event.button.id
        if button_id == "overview_open_export":
            self.query_one("#backup_tabs", TabbedContent).active = "tab_export"
            return
        if button_id == "overview_open_jobs":
            self.query_one("#backup_tabs", TabbedContent).active = "tab_jobs"
            return
        if button_id == "tables_refresh":
            self.action_refresh_context()
            return
        if button_id == "tables_open":
            self.action_open_selected_table_details()
            return
        if button_id == "export_all_start":
            self.action_start_export_all()
            return
        if button_id == "export_partial_start":
            self.action_start_export_partial()
            return
        if button_id == "export_retry_failed_start":
            self.action_start_export_retry_failed()
            return
        if button_id == "export_table_start":
            self.action_start_export_table()
            return
        if button_id == "jobs_refresh":
            self.action_refresh_context()
            return
        if button_id == "jobs_open_report":
            self.action_open_selected_job_report()
            return
        if button_id == "config_refresh":
            self.action_refresh_context()
            return
        return

    def on_input_changed(self, event: Input.Changed) -> None:
        if event.input.id == "export_search":
            self._refresh_export_tab()
            return
        if event.input.id == "config_filter":
            self._refresh_configuration_tab()
            return

    def on_data_table_row_selected(self, event: DataTable.RowSelected) -> None:
        if event.data_table.id == "tables_table":
            self.action_open_selected_table_details()
            return
        if event.data_table.id == "jobs_table":
            self._sync_selected_job_from_cursor()
            self._refresh_jobs_tab()

    def on_option_list_option_selected(self, event: OptionList.OptionSelected) -> None:
        if event.option_list.id == "export_table_list":
            self.action_start_export_table()

    def on_mouse_down(self, event: events.MouseDown) -> None:
        if event.button != 3:
            return

        config_table = self.query_one("#config_table", DataTable)
        if event.widget is not config_table:
            return

        row_index = config_table.hover_row
        if row_index is None or row_index < 0 or row_index >= len(self.config_visible_rows):
            row_index = config_table.cursor_row
        if row_index < 0 or row_index >= len(self.config_visible_rows):
            return

        field, value = self.config_visible_rows[row_index]
        event.stop()
        self.push_screen(
            ConfigCopyMenuScreen(field, value),
            lambda action: self._after_config_copy_action(field, value, action),
        )

    def _after_config_copy_action(self, field: str, value: str, action: str | None) -> None:
        if action is None:
            return

        copied_label = ""
        payload = ""
        if action == "field":
            copied_label = "field"
            payload = field
        elif action == "value":
            copied_label = "value"
            payload = value
        elif action == "pair":
            copied_label = "field=value"
            payload = f"{field}={value}"
        else:
            return

        try:
            self.copy_to_clipboard(payload)
            self._set_last_execution_message(f"Copied configuration {copied_label}")
        except Exception as error:
            self._set_last_execution_message(f"Clipboard copy failed: {format_exception_details(error)}")

    def _auto_refresh_tick(self) -> None:
        self._request_refresh(manual=False)

    def action_refresh_context(self) -> None:
        self._request_refresh(manual=True)

    def _set_last_execution_message(self, message: str) -> None:
        self.last_execution_message = compact_text(message, 160)
        self._refresh_global_status()
        self._refresh_overview_tab()
        if not self.preflight_done:
            self._set_preflight_state(35, self.last_execution_message)

    def _rotate_preflight_note(self) -> None:
        if self.preflight_done:
            return
        candidates = [note for note in PRELOADER_NOTES if note != self.preflight_note_current]
        if not candidates:
            candidates = PRELOADER_NOTES
        note = random.choice(candidates)
        self.preflight_note_current = note
        self.query_one("#loading_note", Label).update(note)

    def _set_preflight_state(self, percent: int, message: str) -> None:
        if self.preflight_done:
            return
        self.query_one("#loading_text", Label).update(compact_text(message, 120))
        self.preflight_message_count += 1

    def _complete_preflight(self) -> None:
        if self.preflight_done:
            return
        self._set_preflight_state(100, "Preflight complete")
        self.preflight_done = True
        if self.preflight_note_timer is not None:
            try:
                self.preflight_note_timer.stop()
            except Exception:
                pass
            self.preflight_note_timer = None
        self.query_one("#main_switcher", ContentSwitcher).current = "main_view"
        self.query_one("#backup_tabs", TabbedContent).focus()

    def _request_refresh(self, manual: bool) -> None:
        self.refresh_reason = "manual" if manual else "internal"
        if self.refresh_in_progress:
            self.refresh_pending = True
            if manual:
                self._set_last_execution_message("Refresh already running")
                self._set_preflight_state(35, "Preflight still running")
            self._refresh_configuration_tab()
            return
        self.refresh_in_progress = True
        if manual:
            self._set_last_execution_message("Refreshing backup snapshot")
            self._set_preflight_state(20, "Collecting snapshot data")
        elif not self.preflight_done:
            self._set_preflight_state(20, "Collecting snapshot data")
        self._refresh_global_status()
        self._refresh_configuration_tab()
        self.run_worker(self._refresh_snapshot_worker, thread=True, exclusive=False)

    def _refresh_snapshot_worker(self) -> None:
        try:
            snapshot = collect_backup_snapshot(self.active_excludes)
            self.call_from_thread(self._finish_snapshot_refresh, snapshot, None)
        except Exception as error:
            self.call_from_thread(self._finish_snapshot_refresh, None, format_exception_details(error))

    def _finish_snapshot_refresh(self, snapshot: BackupSnapshot | None, error: str | None) -> None:
        self.refresh_in_progress = False
        if error:
            self.last_context_error = error
            self.last_error_source = "context"
            self._set_last_execution_message(f"Snapshot refresh failed: {error}")
            if not self.preflight_done:
                self._set_preflight_state(95, f"Preflight failed: {compact_text(error, 120)}")
        elif snapshot is not None:
            self.snapshot = snapshot
            self.last_context_error = snapshot.context_error
            if snapshot.context_error != "-":
                self.last_error_source = "context"
            if self.refresh_reason == "manual":
                refreshed_at = format_unix_timestamp(snapshot.collected_at)
                self._set_last_execution_message(f"Snapshot refreshed {refreshed_at}")
            if not self.preflight_done and snapshot.collected_at > 0:
                self._complete_preflight()
        self._refresh_all_widgets()
        if self.refresh_pending:
            self.refresh_pending = False
            self._request_refresh(manual=False)

    def _refresh_all_widgets(self) -> None:
        self.table_row_by_ref = {row.table_ref: row for row in self.snapshot.table_rows}
        self._refresh_global_status()
        self._refresh_overview_tab()
        self._refresh_tables_tab()
        self._refresh_export_tab()
        self._refresh_jobs_tab()
        self._refresh_configuration_tab()

    def _refresh_global_status(self) -> None:
        loaded = self.snapshot.collected_at > 0
        totals = self.snapshot.totals
        target_tables = totals.get("target_tables", 0) if loaded else None
        complete_tables = totals.get("complete_target", 0) if loaded else None
        completion_percent = totals.get("completion_percent", 0) if loaded else None
        left = Text()
        left.append("Completion ", style="dim")
        if (
            loaded
            and complete_tables is not None
            and target_tables is not None
            and completion_percent is not None
            and target_tables > 0
        ):
            percent_value = int(completion_percent)
            if percent_value >= 100:
                percent_style = "bold #22c55e"
            elif percent_value >= 75:
                percent_style = "#22c55e"
            elif percent_value >= 40:
                percent_style = "#f59e0b"
            elif percent_value > 0:
                percent_style = "dim #f59e0b"
            else:
                percent_style = "dim #ef4444"
            left.append(f"{complete_tables}/{target_tables} ", style="dim")
            left.append(f"{percent_value}%", style=percent_style)
        else:
            left.append("-", style="dim")

        right = self.last_execution_message if self.last_execution_message else "-"

        self.query_one("#global_status_left", Static).update(left)
        self.query_one("#global_status_right", Static).update(right)

    def _refresh_configuration_tab(self) -> None:
        refresh_state = (
            f"Refresh running={self.refresh_in_progress} "
            f"pending={self.refresh_pending} "
            f"last_snapshot={format_unix_timestamp(self.snapshot.collected_at)}"
        )
        self.query_one("#config_state", Static).update(refresh_state)

        table = self.query_one("#config_table", DataTable)
        table.clear(columns=False)

        config_rows = [
            ("Region", REGION),
            ("Cluster Identifier", CLUSTER_IDENTIFIER),
            ("Database", DATABASE),
            ("DB User", DB_USER),
            ("IAM Role ARN", IAM_ROLE_ARN),
            ("Bucket", S3_BUCKET),
            ("Export Prefix Root", EXPORT_PREFIX_ROOT),
            ("Fixed Export ID", FIXED_EXPORT_ID),
            ("Fixed Export Prefix", FIXED_EXPORT_PREFIX),
            ("Local Exports Root", str(LOCAL_EXPORTS_ROOT)),
            ("Completion Marker File", COMPLETION_MARKER_FILE),
            ("Poll Seconds", str(POLL_SECONDS)),
            ("Max Concurrent Unloads", str(MAX_CONCURRENT_UNLOADS)),
            ("Auto Refresh Seconds", str(AUTO_REFRESH_SECONDS) if AUTO_REFRESH_SECONDS > 0 else "-"),
            ("Runtime Excludes", ", ".join(self.runtime_exclude_globs) or "none"),
            ("Active Excludes", ", ".join(self.active_excludes) or "none"),
            ("AWS Account", self.snapshot.account),
            ("Bucket Access", self.snapshot.bucket_access),
            ("Last Context Error", self.last_context_error),
            ("Last Export Error", self.last_export_error),
            ("Last Error Source", self.last_error_source),
            ("Total Jobs", display_count(len(self.jobs), loaded=True, blank_if_zero=True)),
            ("Active Job ID", str(self.active_job_id or "-")),
        ]
        filter_text = self.query_one("#config_filter", Input).value.strip().lower()
        filtered_rows: list[tuple[str, str]] = []
        for field, value in config_rows:
            value_text = str(value)
            if filter_text and filter_text not in field.lower() and filter_text not in value_text.lower():
                continue
            filtered_rows.append((field, value_text))

        self.config_visible_rows = filtered_rows
        if not filtered_rows:
            table.add_row("-", "-")
        for field, value in filtered_rows:
            table.add_row(field, value)

        self.query_one("#config_error", Static).update(
            f"Last context error: {self.last_context_error} | Last export error: {self.last_export_error}"
        )

    def _refresh_overview_tab(self) -> None:
        loaded = self.snapshot.collected_at > 0
        totals = self.snapshot.totals
        summary = self.snapshot.global_inventory_summary
        target_tables = int(totals.get("target_tables", 0))
        has_targets = target_tables > 0
        completion_percent = int(totals.get("completion_percent", 0)) if loaded and has_targets else 0
        self.query_one("#overview_completion", ProgressBar).update(
            total=100 if loaded else 1,
            progress=completion_percent,
        )

        completion_text = f"{completion_percent}%" if loaded and has_targets else "-"
        target_text = display_count(target_tables, loaded=loaded, blank_if_zero=True)
        complete_text = display_count(
            int(totals.get("complete_target", 0)),
            loaded=loaded,
            blank_if_zero=not has_targets,
        )
        partial_text = display_count(
            int(totals.get("partial_target", 0)),
            loaded=loaded,
            blank_if_zero=not has_targets,
        )
        missing_text = display_count(int(totals.get("missing_target", 0)), loaded=loaded, blank_if_zero=not has_targets)
        error_text = display_count(int(totals.get("error_target", 0)), loaded=loaded, blank_if_zero=not has_targets)
        orphan_text = display_count(int(totals.get("orphan_total", 0)), loaded=loaded, blank_if_zero=True)

        active = self._active_job()
        if active is None:
            job_text = "none"
            job_progress = "-"
        else:
            job_text = f"#{active.job_id} {active.scope_label} {active.current_status}"
            job_progress = display_progress(active.progress_done, active.progress_total)

        remaining_text = display_count(
            int(totals.get("partial_target", 0))
            + int(totals.get("missing_target", 0))
            + int(totals.get("error_target", 0)),
            loaded=loaded,
            blank_if_zero=False,
        )
        state_rows = [
            ("Targets", target_text),
            ("Complete", complete_text),
            ("Remaining", remaining_text),
            ("Completion", completion_text),
            ("Partial", partial_text),
            ("Not Started", missing_text),
            ("Error", error_text),
            ("Extra in S3", orphan_text),
            (
                "S3 Objects",
                display_count(int(summary.get("total_objects", 0)), loaded=loaded, blank_if_zero=True),
            ),
            (
                "S3 GB",
                display_size_gb(int(summary.get("total_bytes", 0)), loaded=loaded, blank_if_zero=True),
            ),
            (
                "Local Files",
                display_count(int(summary.get("local_files", 0)), loaded=loaded, blank_if_zero=True),
            ),
            (
                "Local GB",
                display_size_gb(int(summary.get("local_bytes", 0)), loaded=loaded, blank_if_zero=True),
            ),
            ("Active Job", job_text),
            ("Job Progress", job_progress),
        ]
        overview_state = self.query_one("#overview_state_table", DataTable)
        overview_state.clear(columns=False)
        for metric, value in state_rows:
            overview_state.add_row(metric, value)

        self.query_one("#overview_completion_percent", Static).update(completion_text)
        self.query_one("#overview_last_message", Static).update(
            f"Last status: {compact_text(self.last_execution_message or '-', 180)}"
        )

        overview_results = self.query_one("#overview_results_table", DataTable)
        overview_results.clear(columns=False)
        latest = self._latest_finished_job()
        if latest is None:
            result_rows = [
                ("Latest Job", "-"),
                ("Outcome", "-"),
                ("Started", "-"),
                ("Finished", "-"),
                ("Progress", "-"),
            ]
        else:
            summary = latest.summary or {}
            outcome = "FAILED" if latest.error else latest.status
            result_rows = [
                ("Latest Job", f"#{latest.job_id} {latest.scope_label}"),
                ("Outcome", outcome),
                ("Started", latest.started_text),
                ("Finished", latest.finished_text),
                ("Progress", display_progress(latest.progress_done, latest.progress_total)),
                ("Success", str(summary.get("success", "-"))),
                ("Skipped", str(summary.get("skipped", "-"))),
                ("Failed", str(summary.get("failed", "-"))),
            ]
        for result, details in result_rows:
            overview_results.add_row(result, details)

    def _table_rows_for_display(self) -> list[TableStateRow]:
        state_priority = {
            TableBackupState.ERROR: 0,
            TableBackupState.PARTIAL: 1,
            TableBackupState.MISSING: 2,
            TableBackupState.COMPLETE: 3,
            TableBackupState.ORPHAN: 4,
        }
        return sorted(
            self.snapshot.table_rows,
            key=lambda row: (
                0 if row.target_listed else 1,
                state_priority.get(row.state, 99),
                row.schema,
                row.table,
            ),
        )

    def _refresh_tables_tab(self) -> None:
        selected = self._selected_table_ref()
        rows = self._table_rows_for_display()
        self.visible_table_refs = [row.table_ref for row in rows]

        table = self.query_one("#tables_table", DataTable)
        table.clear(columns=False)
        if not rows:
            table.add_row("-", "-", "-", "-", "-", key="__none__")
            self.query_one("#tables_completion", ProgressBar).update(total=1, progress=0)
            self.query_one("#tables_summary", Static).update("Backup summary unavailable")
            self.query_one("#tables_footer", Static).update("Rows: -")
            return

        for row in rows:
            table.add_row(
                table_state_label(row.state),
                row.table_ref,
                display_size_gb(row.s3_bytes, loaded=True, blank_if_zero=True),
                display_count(row.s3_files, loaded=True, blank_if_zero=True),
                row.last_update,
                key=row.table_ref,
            )

        cursor_ref = selected if selected in self.visible_table_refs else self.visible_table_refs[0]
        cursor_index = self.visible_table_refs.index(cursor_ref)
        table.move_cursor(row=cursor_index, column=0, animate=False, scroll=True)
        loaded = self.snapshot.collected_at > 0
        totals = self.snapshot.totals
        target_tables = int(totals.get("target_tables", 0))
        complete_tables = int(totals.get("complete_target", 0))
        partial_tables = int(totals.get("partial_target", 0))
        missing_tables = int(totals.get("missing_target", 0))
        error_tables = int(totals.get("error_target", 0))
        orphan_tables = int(totals.get("orphan_total", 0))
        remaining_tables = partial_tables + missing_tables + error_tables
        completion_percent = int(totals.get("completion_percent", 0)) if loaded and target_tables > 0 else 0
        self.query_one("#tables_completion", ProgressBar).update(
            total=100 if loaded else 1,
            progress=completion_percent,
        )
        self.query_one("#tables_summary", Static).update(
            "Targets "
            f"{display_count(target_tables, loaded=loaded)} | "
            f"Complete {display_count(complete_tables, loaded=loaded)} | "
            f"Remaining {display_count(remaining_tables, loaded=loaded)} | "
            f"Partial {display_count(partial_tables, loaded=loaded)} | "
            f"Missing {display_count(missing_tables, loaded=loaded)} | "
            f"Error {display_count(error_tables, loaded=loaded)} | "
            f"Orphan {display_count(orphan_tables, loaded=loaded, blank_if_zero=True)}"
        )
        self.query_one("#tables_footer", Static).update(
            "Rows "
            f"{len(rows)} | "
            f"completion {display_count(completion_percent, loaded=loaded)}%"
        )

    def _selected_table_ref(self) -> str | None:
        table = self.query_one("#tables_table", DataTable)
        if table.row_count <= 0:
            return None
        row_index = table.cursor_row
        if row_index < 0 or row_index >= len(self.visible_table_refs):
            if self.visible_table_refs:
                return self.visible_table_refs[0]
            return None
        return self.visible_table_refs[row_index]

    def action_open_selected_table_details(self) -> None:
        table_ref = self._selected_table_ref()
        if not table_ref:
            return
        row = self.table_row_by_ref.get(table_ref)
        if row is None:
            return
        self.push_screen(
            TableDetailsScreen(
                row=row,
                account=self.snapshot.account,
                bucket_access=self.snapshot.bucket_access,
                context_error=self.snapshot.context_error,
            ),
            lambda action: self._after_table_details_action(row, action),
        )

    def _after_table_details_action(self, row: TableStateRow, action: str | None) -> None:
        if action != "export":
            return
        self.start_export_job("table", (row.schema, row.table))

    def _retry_failed_tables(self) -> set[tuple[str, str]]:
        failed_tables: set[tuple[str, str]] = set()
        for job in self.jobs:
            if not job.summary or not isinstance(job.summary.get("failures"), list):
                continue
            for item in job.summary["failures"]:
                if not isinstance(item, dict):
                    continue
                schema = str(item.get("schema", ""))
                table = str(item.get("table", ""))
                if not schema or not table:
                    continue
                failed_tables.add((schema, table))
            if failed_tables:
                break
        return failed_tables

    def _continue_partial_tables(self) -> set[tuple[str, str]]:
        return {
            (row.schema, row.table)
            for row in self.snapshot.table_rows
            if row.target_listed
            and row.state == TableBackupState.PARTIAL
        }

    def _tables_available_label(self, value: str) -> Text:
        text = Text()
        text.append(value, style="white")
        text.append(" Tables Available")
        return text

    def _refresh_export_tab(self) -> None:
        active = self._active_job()
        running = active is not None and active.status == "RUNNING"
        loaded = self.snapshot.collected_at > 0

        total_tables = len(self.snapshot.target_tables) if loaded else None
        partial_tables = len(self._continue_partial_tables()) if loaded else None
        retry_known = any(
            job.summary is not None and isinstance(job.summary.get("failures"), list)
            for job in self.jobs
        )
        retry_tables = self._retry_failed_tables() if retry_known else set()

        self.query_one("#export_all_count", Label).update(
            self._tables_available_label(
                display_count(total_tables, loaded=loaded, blank_if_zero=False)
            )
        )
        self.query_one("#export_partial_count", Label).update(
            self._tables_available_label(
                display_count(partial_tables, loaded=loaded, blank_if_zero=False)
            )
        )
        self.query_one("#export_retry_failed_count", Label).update(
            self._tables_available_label(
                display_count(len(retry_tables), loaded=retry_known, blank_if_zero=False)
            )
        )

        search = self.query_one("#export_search", Input).value.strip().lower()
        target_refs = sorted(f"{schema}.{table}" for schema, table in self.snapshot.target_tables)
        if search:
            self.export_visible_refs = [ref for ref in target_refs if search in ref.lower()]
        else:
            self.export_visible_refs = target_refs

        option_list = self.query_one("#export_table_list", OptionList)
        if self.export_visible_refs:
            option_list.set_options([Option(ref, id=ref) for ref in self.export_visible_refs])
            if option_list.highlighted is None or option_list.highlighted >= len(self.export_visible_refs):
                option_list.highlighted = 0
        else:
            option_list.set_options([Option("No matching table", id="__none__")])
            option_list.highlighted = 0

        export_all = self.query_one("#export_all_start", Button)
        export_partial = self.query_one("#export_partial_start", Button)
        export_retry_failed = self.query_one("#export_retry_failed_start", Button)
        export_table = self.query_one("#export_table_start", Button)
        export_all.disabled = running
        export_partial.disabled = running
        export_retry_failed.disabled = running
        export_table.disabled = running

        status = self.query_one("#export_submission_status", Static)
        if running and active is not None:
            status.update(
                f"Active job #{active.job_id} {active.scope_label} "
                f"{display_progress(active.progress_done, active.progress_total)}"
            )
        else:
            status.update("Ready for export")

        progress = self.query_one("#export_progress", ProgressBar)
        if active is not None:
            progress.update(total=max(active.progress_total, 1), progress=active.progress_done)
            self.query_one("#export_current", Static).update(
                f"Current: {active.current_table} | {active.current_phase} {active.current_status}"
            )
            log = self.query_one("#export_log", RichLog)
            log.clear()
            for line in active.logs[-250:]:
                log.write(line)
        else:
            progress.update(total=1, progress=0)
            self.query_one("#export_current", Static).update("Current: -")
            self.query_one("#export_log", RichLog).clear()

    def _refresh_jobs_tab(self) -> None:
        selected_before = self.selected_job_id
        table = self.query_one("#jobs_table", DataTable)
        table.clear(columns=False)
        self.jobs_visible_ids = []

        if not self.jobs:
            table.add_row("-", "no jobs", "-", "-", "-", "-", "-", "-", key="__none__")
            self.query_one("#jobs_summary", DataTable).clear(columns=False)
            self.query_one("#jobs_failures", DataTable).clear(columns=False)
            self.query_one("#jobs_log", RichLog).clear()
            return

        for job in self.jobs:
            summary = job.summary or {}
            table.add_row(
                job.status,
                job.scope_label,
                str(job.job_id),
                job.started_text,
                job.finished_text,
                str(summary.get("success", "-")),
                str(summary.get("skipped", "-")),
                str(summary.get("failed", "-")),
                key=str(job.job_id),
            )
            self.jobs_visible_ids.append(job.job_id)

        if selected_before in self.jobs_visible_ids:
            self.selected_job_id = selected_before
        else:
            self.selected_job_id = self.jobs_visible_ids[0]

        cursor_index = self.jobs_visible_ids.index(self.selected_job_id)
        table.move_cursor(row=cursor_index, column=0, animate=False, scroll=True)
        self._refresh_selected_job_details()

    def _refresh_selected_job_details(self) -> None:
        job = self._selected_job()
        summary_table = self.query_one("#jobs_summary", DataTable)
        failures_table = self.query_one("#jobs_failures", DataTable)
        log_widget = self.query_one("#jobs_log", RichLog)

        summary_table.clear(columns=False)
        failures_table.clear(columns=False)
        log_widget.clear()

        if job is None:
            summary_table.add_row("Job", "none")
            failures_table.add_row("-", "-", "-", "-")
            return

        summary_rows = self._job_summary_rows(job)
        for field, value in summary_rows:
            summary_table.add_row(field, value)

        failures = []
        if job.summary and isinstance(job.summary.get("failures"), list):
            failures = [item for item in job.summary["failures"] if isinstance(item, dict)]
        if failures:
            for item in failures:
                failures_table.add_row(
                    str(item.get("status", "")),
                    compact_text(str(item.get("error", "")), 70),
                    str(item.get("schema", "")),
                    str(item.get("table", "")),
                )
        else:
            failures_table.add_row("-", "-", "-", "-")

        for line in job.logs[-250:]:
            log_widget.write(line)

    def _sync_selected_job_from_cursor(self) -> None:
        table = self.query_one("#jobs_table", DataTable)
        row_index = table.cursor_row
        if row_index < 0 or row_index >= len(self.jobs_visible_ids):
            return
        self.selected_job_id = self.jobs_visible_ids[row_index]

    def _selected_job(self) -> ExportJobState | None:
        if self.selected_job_id is None:
            return None
        for job in self.jobs:
            if job.job_id == self.selected_job_id:
                return job
        return None

    def _active_job(self) -> ExportJobState | None:
        if self.active_job_id is None:
            return None
        for job in self.jobs:
            if job.job_id == self.active_job_id:
                return job
        return None

    def _latest_finished_job(self) -> ExportJobState | None:
        for job in reversed(self.jobs):
            if job.status != "RUNNING":
                return job
        return None

    def _job_summary_rows(self, job: ExportJobState) -> list[tuple[str, str]]:
        status = "failed" if job.error else job.status.lower()
        rows = [
            ("Job ID", str(job.job_id)),
            ("Scope", job.scope_label),
            ("Status", status),
            ("Started", job.started_text),
            ("Finished", job.finished_text),
            ("Progress", display_progress(job.progress_done, job.progress_total)),
            ("Current Table", job.current_table),
            ("Current Status", job.current_status),
        ]
        if job.summary is not None:
            rows.extend(
                [
                    ("Success", str(job.summary.get("success", "-"))),
                    ("Skipped", str(job.summary.get("skipped", "-"))),
                    ("Failed", str(job.summary.get("failed", "-"))),
                    ("Total", str(job.summary.get("total", "-"))),
                    (
                        "Finished Size GB",
                        format_gb(int(job.summary["finished_bytes"]))
                        if "finished_bytes" in job.summary
                        else "-",
                    ),
                ]
            )
        if job.error:
            rows.append(("Error", job.error))
        return rows

    def start_export_job(
        self,
        scope_type: str,
        table_key: tuple[str, str] | None,
        include_tables: set[tuple[str, str]] | None = None,
        strict_skip_checks: bool = False,
    ) -> tuple[int | None, str | None]:
        strict_skip_checks = False
        with self.state_lock:
            active = self._active_job()
            if active is not None and active.status == "RUNNING":
                return None, f"Export already running job #{active.job_id}"

            self.job_counter += 1
            job_id = self.job_counter
            if scope_type == "all":
                scope_label = "all tables"
            elif scope_type == "table":
                assert table_key is not None
                scope_label = f"{table_key[0]}.{table_key[1]}"
            elif scope_type == "partial":
                scope_label = f"partial tables {len(include_tables or set())}"
            elif scope_type == "retry_failed":
                scope_label = f"retry failed tables {len(include_tables or set())}"
            else:
                scope_label = scope_type

            job = ExportJobState(
                job_id=job_id,
                scope_type=scope_type,
                scope_label=scope_label,
                table_key=table_key,
                strict_skip_checks=strict_skip_checks,
            )
            self.jobs.insert(0, job)
            self.active_job_id = job_id
            self.selected_job_id = job_id

        self._append_job_log(job_id, f"Starting export for {scope_label}")
        self._refresh_all_widgets()

        effective_include_tables = include_tables
        if effective_include_tables is None and table_key is not None:
            effective_include_tables = {table_key}
        self.run_worker(
            lambda: self._export_job_worker(job_id, effective_include_tables, strict_skip_checks),
            thread=True,
            exclusive=False,
        )
        return job_id, None

    def _export_job_worker(
        self,
        job_id: int,
        include_tables: set[tuple[str, str]] | None,
        strict_skip_checks: bool,
    ) -> None:
        def worker_log(message: str) -> None:
            self.call_from_thread(self._append_job_log, job_id, message)

        def worker_progress(done: int, total: int) -> None:
            self.call_from_thread(self._set_job_progress, job_id, done, total)

        def worker_table_event(schema: str, table: str, phase: str, status: str) -> None:
            self.call_from_thread(self._set_job_table_event, job_id, schema, table, phase, status)

        try:
            summary = export_database(
                self.active_excludes,
                include_tables=include_tables,
                include_schemas=None,
                strict_skip_checks=strict_skip_checks,
                log=worker_log,
                progress=worker_progress,
                on_table_event=worker_table_event,
            )
            self.call_from_thread(self._finish_job, job_id, summary, None)
        except Exception as error:
            self.call_from_thread(self._finish_job, job_id, None, format_exception_details(error))

    def _append_job_log(self, job_id: int, message: str) -> None:
        job = self._job_by_id(job_id)
        if job is None:
            return
        job.logs.append(message)
        if len(job.logs) > MAX_JOB_LOG_LINES:
            job.logs = job.logs[-MAX_JOB_LOG_LINES:]
        self._set_last_execution_message(message)
        self._refresh_export_tab()
        self._refresh_jobs_tab()

    def _set_job_progress(self, job_id: int, done: int, total: int) -> None:
        job = self._job_by_id(job_id)
        if job is None:
            return
        job.progress_done = done
        job.progress_total = total
        self._refresh_global_status()
        self._refresh_export_tab()
        self._refresh_jobs_tab()
        self._refresh_configuration_tab()

    def _set_job_table_event(
        self,
        job_id: int,
        schema: str,
        table: str,
        phase: str,
        status: str,
    ) -> None:
        job = self._job_by_id(job_id)
        if job is None:
            return
        job.current_table = f"{schema}.{table}"
        job.current_phase = phase
        job.current_status = status
        self._set_last_execution_message(f"{job.current_table} {phase} {status}")
        self._refresh_global_status()
        self._refresh_export_tab()
        self._refresh_jobs_tab()
        self._refresh_configuration_tab()

    def _finish_job(self, job_id: int, summary: dict | None, error: str | None) -> None:
        with self.state_lock:
            job = self._job_by_id(job_id)
            if job is None:
                return
            job.finished_at = time.time()
            if error:
                job.status = "FAILED"
                job.error = error
                self.last_export_error = error
                self.last_error_source = "export"
                self._append_job_log(job_id, f"Export failed: {error}")
                self._set_last_execution_message(f"Export failed for {job.scope_label}")
            else:
                job.status = "COMPLETED"
                job.summary = summary
                self._append_job_log(job_id, f"Export completed for {job.scope_label}")
                self._set_last_execution_message(f"Export completed for {job.scope_label}")
            if self.active_job_id == job_id:
                self.active_job_id = None

        self._refresh_all_widgets()
        self._request_refresh(manual=False)

    def _job_by_id(self, job_id: int) -> ExportJobState | None:
        for job in self.jobs:
            if job.job_id == job_id:
                return job
        return None

    def action_start_export_all(self) -> None:
        _job_id, error = self.start_export_job("all", None, strict_skip_checks=False)
        if error:
            self.query_one("#export_submission_status", Static).update(error)
            self._set_last_execution_message(error)

    def action_start_export_partial(self) -> None:
        partial_tables = self._continue_partial_tables()
        if not partial_tables:
            message = "No partial tables available"
            self.query_one("#export_submission_status", Static).update(message)
            self._set_last_execution_message(message)
            return
        _job_id, error = self.start_export_job(
            "partial",
            None,
            include_tables=partial_tables,
            strict_skip_checks=False,
        )
        if error:
            self.query_one("#export_submission_status", Static).update(error)
            self._set_last_execution_message(error)

    def action_start_export_retry_failed(self) -> None:
        failed_tables = self._retry_failed_tables()

        if not failed_tables:
            message = "No failed tables found in recent job reports"
            self.query_one("#export_submission_status", Static).update(message)
            self._set_last_execution_message(message)
            return

        _job_id, error = self.start_export_job(
            "retry_failed",
            None,
            include_tables=failed_tables,
            strict_skip_checks=False,
        )
        if error:
            self.query_one("#export_submission_status", Static).update(error)
            self._set_last_execution_message(error)

    def action_start_export_table(self) -> None:
        option_list = self.query_one("#export_table_list", OptionList)
        highlighted = option_list.highlighted
        if highlighted is None or highlighted < 0 or highlighted >= len(self.export_visible_refs):
            self.query_one("#export_submission_status", Static).update("Select a target table first")
            self._set_last_execution_message("Select a target table first")
            return
        table_ref = self.export_visible_refs[highlighted]
        if "." not in table_ref:
            self.query_one("#export_submission_status", Static).update("Invalid table selection")
            self._set_last_execution_message("Invalid table selection")
            return
        schema, table = table_ref.split(".", 1)
        _job_id, error = self.start_export_job("table", (schema, table), strict_skip_checks=False)
        if error:
            self.query_one("#export_submission_status", Static).update(error)
            self._set_last_execution_message(error)

    def action_open_selected_job_report(self) -> None:
        job = self._selected_job()
        if job is None:
            return
        summary_rows = self._job_summary_rows(job)
        failure_rows: list[tuple[str, str, str, str]] = []
        if job.summary and isinstance(job.summary.get("failures"), list):
            for item in job.summary["failures"]:
                if not isinstance(item, dict):
                    continue
                failure_rows.append(
                    (
                        str(item.get("status", "")),
                        compact_text(str(item.get("error", "")), 70),
                        str(item.get("schema", "")),
                        str(item.get("table", "")),
                    )
                )
        detail_lines = list(job.logs)
        if job.error:
            detail_lines.append(job.error)
        self.push_screen(
            ExportReportScreen(
                title=f"Export Report: job #{job.job_id} {job.scope_label}",
                summary_rows=summary_rows,
                failure_rows=failure_rows,
                detail_lines=detail_lines,
            )
        )

    def action_activate_selected(self) -> None:
        focused = self.focused
        if isinstance(focused, Input):
            return

        tabs = self.query_one("#backup_tabs", TabbedContent)
        active = tabs.active
        if active == "tab_tables":
            self.action_open_selected_table_details()
            return
        if active == "tab_export":
            self.action_start_export_table()
            return
        if active == "tab_jobs":
            self.action_open_selected_job_report()

    def action_focus_primary_search(self) -> None:
        active = self.query_one("#backup_tabs", TabbedContent).active
        if active == "tab_export":
            self.query_one("#export_search", Input).focus()
            return
        if active == "tab_configuration":
            self.query_one("#config_filter", Input).focus()
            return
        self.query_one("#tables_table", DataTable).focus()

    def action_back(self) -> None:
        focused = self.focused
        if isinstance(focused, Input):
            self.query_one("#backup_tabs", TabbedContent).focus()
            return
        tabs = self.query_one("#backup_tabs", TabbedContent)
        if tabs.active != "tab_overview":
            tabs.active = "tab_overview"
            return
        self._request_exit()

    def action_exit(self) -> None:
        self._request_exit()

    def action_quit(self) -> None:
        self._request_exit()

    def _request_exit(self) -> None:
        if self.quit_prompt_open:
            return
        self.quit_prompt_open = True
        self.push_screen(ConfirmQuitScreen(self._active_job()), self._after_quit_confirmation)

    def _after_quit_confirmation(self, confirmed: bool | None) -> None:
        self.quit_prompt_open = False
        if confirmed:
            self.exit()


def main() -> None:
    runtime_exclude_globs = parse_runtime_exclude_globs()
    LOCAL_EXPORTS_ROOT.mkdir(parents=True, exist_ok=True)
    BackupUI(runtime_exclude_globs=runtime_exclude_globs).run()


if __name__ == "__main__":
    main()
