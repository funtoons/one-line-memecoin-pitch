#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry (make.fun).

Writes one invented memecoin pitch -- a single funny sentence, pitched
with a completely straight face -- to /output/entry.txt (or to the path
given as the first argument).

Python 3.13 stdlib only. Deterministic, offline, no randomness, no clock.
"""

import sys
from pathlib import Path

# One original line, written for this bounty. The joke: the coin is named
# Autocorrect, and the pitch itself is autocorrected -- the holders meant
# to buy DuckCoin, mistyped the ticker, and the typo now runs the coin:
# the duck owns the treasury. Name and pitch need each other (the name IS
# the mechanism), the last beat reverses who is in charge, and the line
# reads like a real pitch: 9,000 holders, a ticker, a treasury.
ENTRY = (
    "Autocorrect ($DUCK): the coin that was supposed to be called DuckCoin "
    "\u2014 9,000 holders typed the ticker wrong, and now the duck owns "
    "the treasury."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")


def main(argv):
    # Gate self-check: the sealed scorer accepts UTF-8 text of 1-160
    # characters, not only white space. Fail loudly here rather than
    # shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is only white space"
    output = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
