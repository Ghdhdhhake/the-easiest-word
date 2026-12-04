#!/usr/bin/env python3
"""The Easiest Bounty in the World — make.fun entry.

The contest asks for exactly one word: the most beautiful, funniest,
strangest or most powerful single word. The entry is one word, at
most 280 characters; the assert below enforces that before any file
is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: one word — petrichor, the smell of rain on dry earth.
ENTRY = "petrichor"


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
