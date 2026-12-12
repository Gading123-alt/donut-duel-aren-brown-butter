"""Donut Duel: Recipes Go Head to Head - make.fun entry.

Maple brown-butter potato donuts: dough and glaze each weighed in grams
with percentages closing at exactly 100%, plus functional fixes.
"""

import os
from pathlib import Path

ENTRY = """MAPLE BROWN-BUTTER POTATO DONUTS (12)
Dough 600g: bread flour 300g (50%), whole milk 120g (20%), mashed potato 36g (6%), egg 48g (8%), sugar 42g (7%), soft butter 42g (7%), instant yeast 6g (1%), fine salt 6g (1%) = 100%.
1) Whisk lukewarm milk, potato, egg, sugar and yeast; add flour, mix to shaggy, rest 20 min. 2) Knead in salt, then butter gradually, 8-10 min to windowpane. 3) Proof covered 60-75 min at 24°C until doubled. 4) Roll 12mm thick, cut twelve 7cm rings, proof 30-40 min until puffy and a fingertip dent springs back slowly. 5) Fry in neutral oil at 175°C, 60-75 sec per side to deep gold; drain 2 min on a rack.
Glaze 200g: powdered sugar 140g (70%), maple syrup 36g (18%), brown butter 16g (8%), milk 8g (4%) = 100%. Brown butter till nutty, whisk all smooth, dip warm tops, scatter 36g toasted chopped pecans (3g per donut).
Fixes: dense = oil under 170°C or short proof, wait for slow spring-back; greasy = cool oil or overproofing, fry a test ring and hold 175°C."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
