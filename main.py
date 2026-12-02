#!/usr/bin/env python3
"""Write the warning label for The Most Honest Warning Label for Humans.

The entry is one fixed line, written deterministically to /output/entry.txt.
The program checks the published gate before and after writing:
  * 1 to 180 characters, UTF-8, not only white space
  * a single line
  * at most 25 words
It then reads the file back and verifies the bytes match exactly.
"""

import os

ENTRY = (
    "WARNING: Contents require 8 hours of sleep, 2,000 calories and one "
    "compliment, and may shut down without warning if ignored for more "
    "than an hour."
)

MAX_CHARS = 180
MAX_WORDS = 25
OUT_PATH = "/output/entry.txt"


def check_gate(text):
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing white space")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over the {MAX_WORDS} cap")
    return len(text), len(words)


def main():
    chars, words = check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(OUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("round-trip check failed: file contents differ")
    chars_after, words_after = check_gate(written)
    print(f"wrote {OUT_PATH}: {chars_after} chars, {words_after} words")
    print(written)


if __name__ == "__main__":
    main()
