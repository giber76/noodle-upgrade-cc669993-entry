# One Instant Noodle Pack, One Genius Upgrade entry (Python 3.13,
# standard library only): the entry is the entry.txt beside this file,
# and this program writes it verbatim to /output/entry.txt. The gate
# takes UTF-8 text of 1 to 180 characters; this entry is exactly one
# line, one sentence, 172 characters.
#
# Why this line: the upgrade is a technique, not another topping.
# Blooming the seasoning sachet in smoking-hot oil before the water
# goes in wakes up every spice in the packet itself -- the oil turns
# glossy and fragrant, and the broth that follows eats smoky and deep
# instead of flat and salty. It needs nothing a home cook doesn't
# already own (a pan, a spoonful of oil, the packet), it takes thirty
# seconds, and it goes past the obvious egg, cheese or chilli-oil
# additions the judge has already seen a thousand times. The sentence
# is written to be cooked from: smoking-hot oil, sizzling and smelling
# like a street stall, a broth that's glossy, smoky and fierce.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
# /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    entry = ENTRY.read_text(encoding="utf-8")
    # The gate takes UTF-8 text of 1 to 180 characters: fail loudly
    # here rather than shipping an entry the gate would refuse.
    if not 1 <= len(entry) <= 180:
        raise SystemExit(
            f"entry is {len(entry)} characters, outside the 1-180 gate"
        )
    # The brief asks for exactly one line, one sentence, no trailing
    # newline: refuse anything else rather than shipping a malformed
    # entry.
    if entry.endswith("\n") or entry.count("\n") != 0:
        raise SystemExit("entry must be exactly one line with no trailing newline")
    if entry.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence (one period)")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    # Read the entry back and validate it: a silent write failure or
    # a future edit that breaks the gate must fail loudly here instead
    # of submitting an invalid entry.
    back = target.read_text(encoding="utf-8")
    if back != entry:
        raise SystemExit("entry.txt does not match the entry just written")
    print(f"wrote {target} ({len(entry)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
