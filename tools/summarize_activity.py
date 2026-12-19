#!/usr/bin/env python3
"""Print entry counts by year and month for an activity journal."""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from activity_log import ActivityLogError, load_activity_log  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, default=ROOT / "activity.txt")
    args = parser.parse_args()

    try:
        log = load_activity_log(args.file)
    except ActivityLogError as exc:
        print(f"Cannot summarize journal: {exc}", file=sys.stderr)
        return 1

    by_year = Counter(entry.strftime("%Y") for entry in log.entries)
    by_month = Counter(entry.strftime("%Y-%m") for entry in log.entries)
    print(f"{log.title}: {len(log.entries)} entries")
    print("\nBy year:")
    for period, count in sorted(by_year.items()):
        print(f"  {period}: {count}")
    print("\nBy month:")
    for period, count in sorted(by_month.items()):
        print(f"  {period}: {count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
