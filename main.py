#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes exactly one line -- at most 140 characters, with no trailing
newline -- to ``/output/entry.txt``.

The entry names the advice that was followed ("Fake it till you make
it") and its concrete consequence: a DIY plumbing fix, attempted after
nodding through a plumber's estimate, that left the shower dependent
on flushing the toilet.  Naming both the advice and the outcome keeps
the line self-contained, which matters when the whole entry has to fit
in a single short line.

Validation is split into small, individually testable checks so a
failure says precisely which rule was broken (empty entry, over the
character limit, or not a single line) instead of surfacing as a bare
assertion.  Python standard library only; no network, no input.
"""

import os
import sys

MAX_LENGTH = 140
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = "'Fake it till you make it' — I nodded through the plumber's estimate, fixed it myself, and now my shower only works if the toilet flushes."


class EntryError(ValueError):
    """Raised when the entry breaks one of the contest rules."""


def check_not_empty(entry: str) -> None:
    """Reject an empty or whitespace-only entry."""
    if not entry.strip():
        raise EntryError("entry must not be empty")


def check_length(entry: str, limit: int = MAX_LENGTH) -> None:
    """Reject an entry longer than the character limit.

    Length is measured in characters, not bytes, so a multi-byte
    character such as the em dash counts once.
    """
    if len(entry) > limit:
        raise EntryError(
            f"entry is {len(entry)} characters, over the {limit}-character limit"
        )


def check_single_line(entry: str) -> None:
    """Reject an entry containing a line break of any flavour."""
    if "\n" in entry or "\r" in entry:
        raise EntryError("entry must be a single line (no newline characters)")


def validate(entry: str) -> str:
    """Run every rule check and return the entry unchanged if it passes."""
    check_not_empty(entry)
    check_length(entry)
    check_single_line(entry)
    return entry


def write_entry(entry: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated entry to ``path``, creating its directory.

    The file contains the line exactly as written here -- no trailing
    newline is added, so byte-for-byte comparisons stay stable.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)


def main() -> int:
    """Validate the entry, write it out, and report success or failure."""
    try:
        entry = validate(ENTRY)
    except EntryError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    write_entry(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
