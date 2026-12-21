#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner entry.

Writes one line of comedy -- the funniest text a grandpa would send --
to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR, else /output).
The line was chosen from 20 candidates in CANDIDATES.md: accidental caps
lock he does not notice, a grumble that everyone else is shouting, then
the pivot to feeding the family, signed the way he would sign it.
"""

import os

LINE = (
    "WHY IS EVERYONE SHOUTING IN THIS CHAT. "
    "I made soup. Come get soup. \u2014 GRANDPA"
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} characters, over the 200 cap"

    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
