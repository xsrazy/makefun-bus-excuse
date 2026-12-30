#!/usr/bin/env python3
"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse entry.

Writes the winning one-sentence bus excuse to /output/entry.txt as UTF-8,
exactly 135 characters, one line, no trailing newline.
"""

import os

ENTRY = (
    "I saw you waving, but the woman in seat four had just pulled "
    "the cord for the next stop and I was already emotionally committed to her."
)


def checked_entry() -> str:
    """Return the entry after confirming it fits the 1-280 character gate."""
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-280")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    return ENTRY


def main() -> None:
    entry = checked_entry()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
