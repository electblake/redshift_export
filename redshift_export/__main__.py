from __future__ import annotations

import sys


USAGE = """Usage:
  python -m redshift_export backup [backup args...]
  python -m redshift_export move [move args...]
  python -m redshift_export scan

Also available:
  python -m redshift_export.backup
  python -m redshift_export.move
  python -m redshift_export.scan
"""


def main() -> None:
    if len(sys.argv) <= 1 or sys.argv[1] in {"-h", "--help"}:
        print(USAGE.strip())
        return

    command = sys.argv[1].lower()
    sys.argv = [f"{sys.argv[0]} {command}", *sys.argv[2:]]

    if command == "backup":
        from .backup import main as backup_main

        backup_main()
        return

    if command == "move":
        from .move import main as move_main

        move_main()
        return

    if command in {"scan", "s"}:
        from .scan import main as scan_main

        scan_main()
        return

    print(f"Unknown command: {command}", file=sys.stderr)
    print(USAGE.strip(), file=sys.stderr)
    raise SystemExit(2)


if __name__ == "__main__":
    main()
