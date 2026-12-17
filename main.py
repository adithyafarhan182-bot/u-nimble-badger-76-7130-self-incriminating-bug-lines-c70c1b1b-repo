#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to /output/entry.txt.

The reporter blames the photo editor for a ruined wedding photo, while
the second half of the line quietly admits he cropped his own wife out
of the picture to give the cake more room.
"""

from pathlib import Path

ENTRY = (
    "Bug: Photo editor ruined my wedding photo \u2014 "
    "I only cropped out my wife to make room for the cake"
)


def main() -> None:
    """Write the single entry line (UTF-8, one line) to /output/entry.txt."""
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
