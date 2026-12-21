#!/usr/bin/env python3
"""Good Girl, Inspired: A Kitchen Perfumery Recipe.

An original inspired-by blend (not Carolina Herrera's formula) built
only from Good Girl's public notes: almond, coffee, tuberose,
jasmine sambac, tonka bean, cacao and vanilla. Grams for every
ingredient, beginner mixing/maceration steps, curing time and
patch-test safety, within the 1000-character gate.

program/v1: writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic, stdlib only.
"""
import os
from pathlib import Path

TITLE = "GOOD GIRL, INSPIRED — original kitchen blend, ~10 g (20% EdP)."
FORMULA = (
    "Weigh into a small amber bottle (fragrance-grade): almond "
    "0.25 g, coffee 0.20 g, tuberose 0.40 g, jasmine sambac 0.35 g, "
    "tonka bean 0.35 g, cacao 0.15 g, vanilla 0.30 g (2.00 g total)."
)
MIX = (
    "Mix: tonka, cacao, vanilla first; then tuberose and jasmine "
    "sambac; almond and coffee last. Swirl gently 1 minute, cap tight."
)
MACERATE = (
    "Macerate 7 days cool and dark, swirling daily. Add 8.00 g "
    "perfumer's alcohol (95%), cure 3 weeks dark (swirl daily week "
    "one), chill overnight, filter into a spray bottle."
)
RESULT = (
    "Result: almond-coffee sparkle over creamy tuberose and jasmine "
    "sambac, drying to tonka, cacao and vanilla — sweet, dark, "
    "floral; in Good Girl's spirit, not a copy."
)
SAFETY = (
    "Safety: patch-test on the inner elbow and wait 24 hours; stop "
    "if irritated. Almond and coffee are potent — do not exceed the "
    "grams above. Keep away from eyes, flames and children; alcohol "
    "is flammable. Never ingest; store cool and dark."
)
# Revision note: grams sum to exactly 2.00 g concentrate + 8.00 g
# alcohol = 10.00 g at 20% strength, a sensible beginner EdP ratio;
# florals lead the heart, tonka/cacao/vanilla anchor the dry-down.

RECIPE = "\n".join([TITLE, FORMULA, MIX, MACERATE, RESULT, SAFETY])
MAX_CHARS = 1000


def main() -> None:
    assert 1 <= len(RECIPE) <= MAX_CHARS, len(RECIPE)
    for note in ("almond", "coffee", "tuberose", "jasmine sambac",
                 "tonka", "cacao", "vanilla"):
        assert note in RECIPE.lower(), note
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
