#!/usr/bin/env python3
"""Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe.

Writes the perfume recipe entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output), then reads it back and verifies that it
fits the 1-800 character gate.
"""

import os
from pathlib import Path

ENTRY = """Blue, weighed in the kitchen — 50g at 15%
Essential oils: lemon 1.0g, grapefruit 0.9g, mint 0.3g, ginger 0.7g, cedarwood 1.7g, sandalwood 1.9g, incense 1.0g = 7.5g. Perfumer's alcohol 42.5g. Total 50.0g.
1. Pour the alcohol into a clean dark glass bottle. Add base oils first (cedarwood, sandalwood, incense), then heart (ginger, grapefruit), then top (lemon, mint), swirling after each group.
2. Cap, shake 30 seconds, and label with the date. Macerate 3 weeks in a cool dark cupboard; shake daily in week 1, then twice a week.
3. Filter through a coffee filter into a spray bottle; store capped away from heat and sunlight.
Safety: use FCF or steam-distilled lemon and grapefruit; patch-test one drop on the inner elbow, wait 24 hours, and stop if it itches."""


# Recipe arithmetic, in grams: the oils must total 7.5 g and, with the
# 42.5 g of perfumer's alcohol, make a 50.0 g batch at 15% concentration.
OIL_GRAMS = {
    "lemon": 1.0,
    "grapefruit": 0.9,
    "mint": 0.3,
    "ginger": 0.7,
    "cedarwood": 1.7,
    "sandalwood": 1.9,
    "incense": 1.0,
}
ALCOHOL_GRAMS = 42.5


def check_recipe_math() -> None:
    oil_total = round(sum(OIL_GRAMS.values()), 1)
    batch_total = round(oil_total + ALCOHOL_GRAMS, 1)
    assert oil_total == 7.5, f"oils total {oil_total}g, expected 7.5g"
    assert batch_total == 50.0, f"batch total {batch_total}g, expected 50.0g"
    assert round(oil_total / batch_total * 100) == 15, "concentration is not 15%"


def main() -> None:
    check_recipe_math()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the recipe text"
    assert 1 <= len(written) <= 800, f"entry length {len(written)} outside 1-800"
    print(f"Wrote {entry_path} ({len(written)} characters)")


if __name__ == "__main__":
    main()
