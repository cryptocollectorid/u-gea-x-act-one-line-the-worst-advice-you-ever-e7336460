#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes a single line (max 140 characters) to /output/entry.txt.
Python standard library only.
"""

import os

ENTRY = "'Fake it till you make it' — I nodded through the plumber's estimate, fixed it myself, and now my shower only works if the toilet flushes."


def main() -> None:
    assert ENTRY, "entry must not be empty"
    assert len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters, over the 140 limit"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
