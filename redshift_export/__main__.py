from __future__ import annotations

import sys


USAGE = """Usage:
  python -m redshift_export
  python -m redshift_export.backup
"""


def run_selection(selection: str) -> None:
    if selection == "backup":
        from .backup import main as backup_main

        backup_main()
        return

    print(f"Unknown workflow selection: {selection}", file=sys.stderr)
    print(USAGE.strip(), file=sys.stderr)
    raise SystemExit(2)


def main() -> None:
    if len(sys.argv) <= 1:
        from launcher import main as launcher_main

        launcher_main()
        return

    if sys.argv[1] in {"-h", "--help"}:
        print(USAGE.strip())
        return

    print("Subcommand form is not supported.", file=sys.stderr)
    print(
        "Use module form, for example: python -m redshift_export.backup",
        file=sys.stderr,
    )
    print(USAGE.strip(), file=sys.stderr)
    raise SystemExit(2)


if __name__ == "__main__":
    main()
