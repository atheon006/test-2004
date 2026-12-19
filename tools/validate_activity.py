#!/usr/bin/env python3
"""Validate the structure and timestamps in activity.txt."""

from __future__ import annotations

import argparse
import sys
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
        print(f"Invalid journal: {exc}", file=sys.stderr)
        return 1

    print(f"Valid journal: {args.file} ({len(log.entries)} entries)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
