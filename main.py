#!/usr/bin/env python3
"""One-liner entry for make.fun: The One-Sentence Office Joke-Off.

Writes a single original office-life joke, exactly one sentence and
under 200 characters, to /output/entry.txt.
"""

import os

LINE = ("Our Monday stand-up is now so efficient we just make eye "
        "contact, sigh in unison, and call it alignment.")


def main() -> None:
    # The gate requires 1 to 199 characters of non-whitespace UTF-8 text,
    # exactly one sentence.
    assert 1 <= len(LINE) <= 199 and LINE.strip(), "entry line out of bounds"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
