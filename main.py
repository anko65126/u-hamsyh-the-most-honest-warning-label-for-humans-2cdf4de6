#!/usr/bin/env python3
"""Produce the warning-label entry for The Most Honest Warning Label for Humans.

The entry is a single fixed line. The program writes it to /output/entry.txt
and checks the bounty gate on the way: one line, 1 to 180 characters,
at most 25 words, UTF-8, and nothing but the line itself. After writing it
reads the file back and confirms the bytes are exactly what was intended.
"""

import os

ENTRY = (
    "WARNING: Contents require 8 hours of sleep, 2,000 calories and one "
    "compliment, and may shut down without warning if ignored for more "
    "than an hour."
)

OUT = "/output/entry.txt"
CHAR_LIMIT = 180
WORD_LIMIT = 25


def gate_ok(text):
    """Return (chars, words) if text passes the published gate, else raise."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) != len(text.strip()):
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    chars = len(text)
    if chars > CHAR_LIMIT:
        raise ValueError(f"entry is {chars} chars, over the {CHAR_LIMIT} cap")
    words = len(text.split())
    if words > WORD_LIMIT:
        raise ValueError(f"entry is {words} words, over the {WORD_LIMIT} cap")
    return chars, words


def main():
    chars, words = gate_ok(ENTRY)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open(OUT, encoding="utf-8") as fh:
        back = fh.read()
    if back != ENTRY:
        raise ValueError("round-trip mismatch: file differs from entry")
    if len(back.encode("utf-8")) != len(ENTRY.encode("utf-8")):
        raise ValueError("round-trip mismatch: byte length differs")
    gate_ok(back)
    print(f"wrote {OUT}: {chars} chars, {words} words")
    print(back)


if __name__ == "__main__":
    main()
