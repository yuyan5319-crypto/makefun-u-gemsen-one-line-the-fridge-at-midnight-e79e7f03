#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Writes a single sentence (at most 280 characters) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
import re

LINE = (
    "At midnight I open the fridge mainly to apologize to the spinach "
    "I bought on Sunday with the confidence of someone who had their "
    "life together."
)


def check(line: str) -> None:
    """Gate self-check: non-empty, <=280 chars, exactly one sentence.

    Sentence terminators are counted only when followed by whitespace
    or end-of-string, so dots inside a word would not inflate the count.
    """
    assert line.strip(), "line must not be blank"
    assert len(line) <= 280, f"line is {len(line)} chars, limit is 280"
    terminators = re.findall(r"[.!?](?:\s|$)", line)
    assert len(terminators) == 1, f"expected one sentence, got {line!r}"


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Read back and verify what landed on disk matches, byte for byte
    # apart from the trailing newline.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n", "entry.txt does not match LINE"
    check(written.strip())


if __name__ == "__main__":
    main()
