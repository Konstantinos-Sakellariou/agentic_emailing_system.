#!/usr/bin/env python3
from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="Preview the scheduled digest for a specific date.")
    parser.add_argument("--date", dest="edition_date", default=date.today().isoformat(), help="Edition date in YYYY-MM-DD format.")
    parser.add_argument("--major-updates", dest="major_updates_count", type=int, default=0, help="Number of major current updates influencing the day's mode.")
    parser.add_argument("--recipient-key", default="konstantinos_sakellariou", help="Recipient key used for personalised preview output.")
    args = parser.parse_args()

    project_root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(project_root / "src"))

    from ai_emailing.workflows import preview_digest_for_date

    result = preview_digest_for_date(
        edition_date=args.edition_date,
        major_updates_count=args.major_updates_count,
        recipient_key=args.recipient_key,
        project_root=project_root,
    )
    print(result["text_path"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
