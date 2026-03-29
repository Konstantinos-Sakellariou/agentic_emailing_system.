#!/usr/bin/env python3
from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="Send the Friday planning reminder email.")
    parser.add_argument("--date", dest="reminder_date", default=date.today().isoformat(), help="Reminder date in YYYY-MM-DD format.")
    parser.add_argument("--recipient-key", default="konstantinos_sakellariou", help="Recipient key for the reminder email.")
    args = parser.parse_args()

    project_root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(project_root / "src"))

    from ai_emailing.workflows import send_planning_reminder

    report = send_planning_reminder(
        reminder_date=args.reminder_date,
        recipient_key=args.recipient_key,
        project_root=project_root,
    )
    print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
