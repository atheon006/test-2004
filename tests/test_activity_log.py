from __future__ import annotations

import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from activity_log import (  # noqa: E402
    ActivityLog,
    ActivityLogError,
    load_activity_log,
    save_activity_log,
)


class ActivityLogTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.path = Path(self.temporary_directory.name) / "activity.txt"

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def test_loads_title_entries_and_ignores_blank_lines(self) -> None:
        self.path.write_text(
            "Sample journal\n\nCommit : 2026-01-02T03:04:05\n",
            encoding="utf-8",
        )

        log = load_activity_log(self.path)

        self.assertEqual(log.title, "Sample journal")
        self.assertEqual(log.entries, [datetime(2026, 1, 2, 3, 4, 5)])

    def test_reports_missing_title(self) -> None:
        self.path.write_text("\n", encoding="utf-8")

        with self.assertRaisesRegex(ActivityLogError, "missing journal title"):
            load_activity_log(self.path)

    def test_reports_unexpected_entry_prefix_with_line_number(self) -> None:
        self.path.write_text("Sample journal\nNot a commit\n", encoding="utf-8")

        with self.assertRaisesRegex(ActivityLogError, r":2: expected an entry"):
            load_activity_log(self.path)

    def test_reports_invalid_timestamp_with_line_number(self) -> None:
        self.path.write_text("Sample journal\nCommit : yesterday\n", encoding="utf-8")

        with self.assertRaisesRegex(ActivityLogError, r":2: invalid timestamp"):
            load_activity_log(self.path)

    def test_save_and_load_round_trip(self) -> None:
        expected = ActivityLog(
            "Sample journal", [datetime(2026, 4, 5, 6, 7, 8)]
        )

        save_activity_log(self.path, expected)

        self.assertEqual(load_activity_log(self.path), expected)


if __name__ == "__main__":
    unittest.main()
