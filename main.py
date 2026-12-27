#!/usr/bin/env python3
"""Emit the single-line competition entry for Your Fridge's Funniest One-Line Complaint About You."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import Final, Sequence

DEFAULT_TARGET: Final[Path] = Path("/output/entry.txt")
MIN_CHARS: Final[int] = 1
MAX_CHARS: Final[int] = 280


@dataclass(frozen=True)
class ComplaintEntry:
    """Immutable, validated single-line fridge complaint entry."""

    body: str
    min_chars: int = MIN_CHARS
    max_chars: int = MAX_CHARS

    def __post_init__(self) -> None:
        if any(sep in self.body for sep in ("\n", "\r")):
            raise ValueError("Complaint entry must be a single line.")
        if not self.body.strip():
            raise ValueError("Complaint entry cannot be empty or whitespace only.")
        length = len(self.body)
        if not (self.min_chars <= length <= self.max_chars):
            raise ValueError(
                f"Complaint entry length {length} outside [{self.min_chars}, {self.max_chars}]."
            )

    def write_to(self, destination: Path) -> None:
        """Create parent directories if needed and write UTF-8 text without a trailing newline."""
        destination.parent.mkdir(parents=True, exist_ok=True)
        with destination.open("w", encoding="utf-8", newline="") as handle:
            handle.write(self.body)


ENTRY: Final[ComplaintEntry] = ComplaintEntry(
    body=(
        "You opened me 23 times since 11:47 p.m. hoping snacks spawned. "
        "You never evicted Dave's Tuesday curry—it owns the lease; "
        "Friday, your milk sleeps warm."
    )
)


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Write the competition entry text to an output file."
    )
    parser.add_argument(
        "output_path",
        nargs="?",
        type=Path,
        default=DEFAULT_TARGET,
        help=f"Destination file path (default: {DEFAULT_TARGET}).",
    )
    return parser.parse_args(argv)


def run(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    ENTRY.write_to(args.output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
