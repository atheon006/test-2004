"""Read and write the timestamp journal used by this repository."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

ENTRY_PREFIX = "Commit : "
TIMESTAMP_FORMAT = "%Y-%m-%dT%H:%M:%S"


class ActivityLogError(ValueError):
    """Raised when an activity journal does not follow the documented format."""


@dataclass
class ActivityLog:
    title: str
    entries: list[datetime]


def load_activity_log(path: str | Path) -> ActivityLog:
    """Load a journal with a title line and timestamp entries."""
    source = Path(path)
    try:
        lines = source.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        raise ActivityLogError(f"cannot read {source}: {exc}") from exc

    if not lines or not lines[0].strip():
        raise ActivityLogError(f"{source}:1: missing journal title")

    entries: list[datetime] = []
    for line_number, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue
        if not line.startswith(ENTRY_PREFIX):
            raise ActivityLogError(
                f"{source}:{line_number}: expected an entry beginning with {ENTRY_PREFIX!r}"
            )

        value = line[len(ENTRY_PREFIX):]
        try:
            entries.append(datetime.strptime(value, TIMESTAMP_FORMAT))
        except ValueError as exc:
            raise ActivityLogError(
                f"{source}:{line_number}: invalid timestamp {value!r}; "
                f"expected YYYY-MM-DDTHH:MM:SS"
            ) from exc

    return ActivityLog(title=lines[0], entries=entries)


def save_activity_log(path: str | Path, log: ActivityLog) -> None:
    """Write a journal using the repository's plain-text format."""
    destination = Path(path)
    lines = [log.title]
    lines.extend(
        f"{ENTRY_PREFIX}{entry.strftime(TIMESTAMP_FORMAT)}" for entry in log.entries
    )
    destination.write_text("\n".join(lines) + "\n", encoding="utf-8")
