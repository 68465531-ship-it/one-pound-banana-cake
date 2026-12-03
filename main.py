"""One-Pound Banana Cake entry for make.fun.

Writes the recipe text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os
from pathlib import Path

ENTRY = """One-Pound Banana Cake — 454g each
Flour 454g, butter 454g at room temperature, sugar 454g, eggs 454g (about 9), very ripe bananas 454g mashed with a fork, 2 tsp baking powder, 1 tsp vanilla, pinch of salt.
Cream butter and sugar 4 minutes until pale and fluffy. Beat in eggs one at a time, then bananas and vanilla. Fold in flour, baking powder and salt with a spatula, just until no dry flour shows — lumps are fine.
Pour into a lined 9-inch tin. Bake at 175C / 350F for 55-60 minutes, until golden, domed, and a skewer comes out with moist crumbs. Cool 15 minutes in the tin.
Variations: fold in 100g dark chocolate chips; or swirl 2 tbsp peanut butter through the batter.
Tips: 1) Bananas must be black-spotted — yellow ones taste flat. 2) Stop folding as soon as flour disappears, or it turns tough. 3) Slice only when fully cool, or it crumbles."""


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
