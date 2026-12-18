"""Write the cold brew concentrate formula to /output/entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: every required element present (coffee and
# water grams, grind cue, steep time, dilution ratio, anti-bitter
# secret), exact ratios in the sane concentrate zone, repeatable by a
# beginner with a scale and a jar, balanced flavour with a plausible
# secret, plain ordered steps. So: 100g into 800g is a 1:8 concentrate,
# sea-salt coarse grind, 16h in the fridge, paper-filter without
# squeezing the bitter fines out, dilute 1 part plus 2 parts water.
# 177 characters: every number earns its place, no adjectives spare.
ENTRY = (
    "Stir 100g coarse (sea-salt) medium-roast coffee into 800g cold "
    "water in jar; cover, steep 16h in fridge. Paper-filter, never "
    "squeeze bitter fines. Dilute 1 part + 2 parts water."
)


def main():
    # Gate: UTF-8 text of 1 to 180 characters, not only white space.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
