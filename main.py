#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting — make.fun entry.

Writes one single English sentence (at most 20 words) to
/output/entry.txt: the funniest excuse an employee could actually
say to their boss after completely forgetting an important meeting.
"""

import os

EXCUSE = (
    "I was ten minutes early for the wrong meeting "
    "and exactly on time for missing this one."
)


def main() -> None:
    # Self-check the line against the competition gate before writing it:
    # one sentence, at most 20 words, 1-150 characters of UTF-8 text.
    words = EXCUSE.split()
    assert EXCUSE.count(".") == 1, "entry must be a single sentence"
    assert len(words) <= 20, "entry must be at most 20 words"
    assert 1 <= len(EXCUSE.encode("utf-8")) <= 150, "entry must be 1-150 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
