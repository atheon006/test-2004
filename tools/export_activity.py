#!/usr/bin/env python3
"""Export an activity journal as JSON or CSV."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import TextIO

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from activity_log import ActivityLogError, load_activity_log  # noqa: E402


def write_csv(stream: TextIO, title: str, entries: list[str]) -> None:
    writer = csv.writer(stream)
    writer.writerow(["title", "timestamp"])
    writer.writerows([title, entry] for entry in entries)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, default=ROOT / "activity.txt")
    parser.add_argument("--format", choices=("json", "csv"), default="json")
    parser.add_argument("--output", type=Path, help="output path; defaults to stdout")
    args = parser.parse_args()

    try:
        log = load_activity_log(args.file)
    except ActivityLogError as exc:
        print(f"Cannot export journal: {exc}", file=sys.stderr)
        return 1

    timestamps = [entry.isoformat(timespec="seconds") for entry in log.entries]
    stream: TextIO
    if args.output:
        try:
            stream = args.output.open("w", encoding="utf-8", newline="")
        except OSError as exc:
            print(f"Cannot write {args.output}: {exc}", file=sys.stderr)
            return 1
    else:
        stream = sys.stdout

    try:
        if args.format == "json":
            json.dump(
                {"title": log.title, "entries": timestamps},
                stream,
                ensure_ascii=False,
                indent=2,
            )
            stream.write("\n")
        else:
            write_csv(stream, log.title, timestamps)
    finally:
        if args.output:
            stream.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
