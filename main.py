#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry: a Bleu-inspired DIY perfume recipe.

The recipe is a fixed, hand-balanced text. The only job of this program is
to emit it verbatim to ``entry.txt`` inside ``$OUTPUT_DIR`` (default
``/output``), after checking the two things the bounty gate cares about:
the text fits the 1-800 character limit, and the gram weights in it
really add up to the stated 30.0g bottle at 18% parfum strength.
"""

import os
import sys
from pathlib import Path

# Gram weights exactly as printed in the recipe below, grouped by the
# pyramid layer each note sits in. Keeping them here lets the program
# prove the arithmetic instead of merely asserting it in prose.
TOP_G = {"lemon": 1.0, "mint": 0.3}
HEART_G = {"grapefruit": 1.0, "ginger": 0.5}
BASE_G = {"cedarwood": 1.1, "sandalwood": 1.0, "incense": 0.5}
ALCOHOL_G = 24.6

ENTRY = """Bleu-inspired, from my kitchen (30g, 18% parfum)
Top: lemon 1.0g, mint 0.3g
Heart: grapefruit 1.0g, ginger 0.5g
Base: cedarwood 1.1g, sandalwood 1.0g, incense 0.5g
Plus 96% perfumer's alcohol 24.6g (essential oils 5.4g; total 30.0g).
1. On a 0.1g scale, weigh the base oils into a small glass and swirl. Add heart, then top last so the bright notes stay bright.
2. Away from the stove, pour in the alcohol slowly, stir once, and funnel into a dark spray bottle. Label with the date.
3. Cap, shake, and macerate 2 weeks in a cool dark cupboard, shaking daily the first week. Rest 2 days before spraying; it smooths further over a month.
Patch test first: dab a little on your inner elbow, wait 24 hours, and don't use it if it stings, itches or reddens; keep sprayed skin out of strong sun.
"""


def check_recipe() -> None:
    """Fail loudly rather than emit a recipe whose numbers drifted."""
    oils_g = sum(TOP_G.values()) + sum(HEART_G.values()) + sum(BASE_G.values())
    total_g = oils_g + ALCOHOL_G
    # Every weight must be measurable on a common 0.1g kitchen scale.
    for layer in (TOP_G, HEART_G, BASE_G):
        for note, grams in layer.items():
            if round(grams * 10) != grams * 10:
                raise SystemExit(f"{note} weight {grams}g is not a 0.1g step")
    if abs(oils_g - 5.4) > 1e-9 or abs(total_g - 30.0) > 1e-9:
        raise SystemExit(f"weights sum to {oils_g}g oils / {total_g}g total")
    if abs(oils_g / total_g - 0.18) > 1e-9:
        raise SystemExit("oil concentration is not the stated 18%")
    # The base must anchor the blend: heavier than either upper layer.
    if sum(BASE_G.values()) <= max(sum(TOP_G.values()), sum(HEART_G.values())):
        raise SystemExit("base layer is too light to anchor the blend")
    if not 1 <= len(ENTRY) <= 800 or not ENTRY.strip():
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-800")


def main() -> int:
    check_recipe()
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
