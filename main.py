#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes a single-sentence error message about an everyday human
problem, with a realistic error code, to entry.txt.
"""

import os

ENTRY = (
    "Error 404: Left sock not found - the dryer claims it never "
    "existed, and the right sock refuses to testify."
)
# Joke construction: a universally recognised everyday loss (the
# vanished sock), a deadpan 404 that fits a missing item, and the
# punchline lands last - the surviving sock pleading the fifth.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
