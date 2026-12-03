#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single brutally honest sentence about everyday life to
/output/entry.txt. Deterministic: the same sentence every run.
Standard library only.
"""

import os

SENTENCE = (
    "Most people don't hate their job, they hate that it takes the best "
    "hours of their life and pays just enough to keep them from leaving."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 200, "sentence must be 1-200 characters"
    assert text.count(".") == 1 and text.endswith("."), "exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
