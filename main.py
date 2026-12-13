#!/usr/bin/env python3
"""Entry for make.fun bounty: The Coco Mademoiselle Copycat Perfume.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
reads it back, and verifies it matches exactly and fits the 1-800
character gate with all key fragrance notes present.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "30 ml Coco Mademoiselle-inspired spray in one afternoon. Trick: "
    "hold half the citrus back as a 'sparkle cap' added last, so the opening "
    "stays bright. Kit: jam jar, coffee filter, dropper, 30 ml spray bottle. "
    "1) Infuse peel of 6 lychees + zest of 1 Sicilian orange in 25 ml "
    "perfumer's alcohol (or vodka), 30 min; strain. "
    "2) Base first in the bottle: 8 drops patchouli, 4 vetiver, "
    "10 vanilla extract, 6 white musk oil. "
    "3) Heart: 8 drops May rose, 6 jasmine; add lychee-orange "
    "infusion. "
    "4) Half the top now: 6 drops Sicilian orange oil, 4 bergamot. "
    "Cap, shake 20x, rest 2 hours dark. "
    "5) Sparkle cap: 6 orange + 4 bergamot more; shake 10x. "
    "Patch-test inner elbow, wait 30 min. "
    "First spray: bright orange-bergamot over rose-jasmine-lychee, "
    "drying to clean patchouli-vanilla musk for the evening."
)

KEY_NOTES = [
    "Sicilian orange",
    "bergamot",
    "May rose",
    "jasmine",
    "lychee",
    "patchouli",
    "vetiver",
    "vanilla",
    "white musk",
]


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != ENTRY:
        print("ERROR: entry.txt does not match ENTRY exactly", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 800:
        print(f"ERROR: entry is {len(written)} chars, gate is 1-800", file=sys.stderr)
        return 1
    missing = [note for note in KEY_NOTES if note not in written]
    if missing:
        print(f"ERROR: missing key notes: {missing}", file=sys.stderr)
        return 1

    print(written)
    print(f"[{len(written)} characters]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
