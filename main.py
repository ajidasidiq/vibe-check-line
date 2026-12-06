#!/usr/bin/env python3
"""Vibe Check entry (make.fun bounty u-pucuys-vibe-check-d15fe71b).

One funny, specific line naming the vibe this codebase gives off.
The program writes exactly that line to /output/entry.txt: no network,
no input, no secrets, just the line.
"""

import os
import re
import sys

# Revised line: the first draft only held its breath, but this codebase
# really did get a second draft — the revision pass is the joke, and the
# joke is that a one-file program needed one at all.
LINE = (
    "My codebase is one main.py that writes a single sentence into "
    "/output/entry.txt, then asks for a second draft because it "
    "wasn't sure the joke landed."
)


def validate_entry(text):
    """The gate wants 1-199 chars, UTF-8, a single sentence, one line."""
    entry = text.strip()
    if not entry:
        raise ValueError("Entry must not be empty.")
    if len(entry) > 199:
        raise ValueError("Entry must be at most 199 characters, got %d." % len(entry))
    if re.search(r"[\n\r\x00-\x1f\x7f]", entry):
        raise ValueError("Entry must be a single line with no control characters.")
    if ". " in entry or not entry.endswith("."):
        # A period inside a path like /output/entry.txt is fine; only a
        # period followed by a space would split the line into sentences.
        raise ValueError("Entry must be exactly one sentence.")
    return entry


def main():
    entry = validate_entry(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
