#!/usr/bin/env python3
"""Entry for make.fun bounty u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.

Deterministically writes the champion one-sentence late excuse to
/output/entry.txt (the grader's path) and to entry.txt when run locally.
No randomness, no timestamps, no network: the same bytes every run.
"""

import os

ENTRY = "Sorry I'm late \u2014 my GPS developed sentience, decided the meeting was a trap, and drove me to a lake to think about my choices.\n"


def main() -> None:
    text = ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
