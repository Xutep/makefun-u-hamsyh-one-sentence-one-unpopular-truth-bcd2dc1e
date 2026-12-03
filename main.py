#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single brutally honest sentence about everyday life to
/output/entry.txt. Deterministic: the same sentence every run.
Standard library only.
"""

import os
import re
import sys

SENTENCE = (
    "Most people don't hate their job, they hate that it takes the best "
    "hours of their life and pays just enough to keep them from leaving."
)

OUTPUT_PATH = "/output/entry.txt"

# Bounty rules: exactly one sentence, 1-200 characters.
_MIN_LENGTH = 1
_MAX_LENGTH = 200
_SENTENCE_ENDERS = ".!?"


def validate_sentence(text: str) -> list[str]:
    """Check the entry text against the bounty rules.

    Returns a list of problems; empty means the text is valid.
    """
    problems: list[str] = []
    if not text or not text.strip():
        problems.append("sentence is empty or whitespace-only")
    if not (_MIN_LENGTH <= len(text) <= _MAX_LENGTH):
        problems.append(
            f"sentence is {len(text)} characters, must be "
            f"{_MIN_LENGTH}-{_MAX_LENGTH}"
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("sentence is not valid UTF-8")
    # Exactly one sentence: a single sentence-ending mark, at the end.
    enders = sum(1 for ch in text if ch in _SENTENCE_ENDERS)
    if enders != 1 or text[-1] not in _SENTENCE_ENDERS:
        problems.append("sentence must end with exactly one sentence-ending mark")
    if re.search(r"\s{2,}|\n", text):
        problems.append("sentence must not contain newlines or double spaces")
    return problems


def write_entry(text: str) -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


def main() -> int:
    text = SENTENCE.strip()
    problems = validate_sentence(text)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    write_entry(text)
    # Verify what was actually written, not just what we intended.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text + "\n" or validate_sentence(written.strip()):
        print("invalid entry: written output failed validation", file=sys.stderr)
        return 1
    print(f"wrote {len(text)}-character sentence to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
