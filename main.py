#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text to $OUTPUT_DIR/entry.txt."""
import os
from pathlib import Path

ENTRY = """Blue Hour — Bleu-inspired kitchen perfume (50 g, 18% fragrance)

Top: lemon 1.8 g, grapefruit 1.2 g, mint 0.3 g
Heart: ginger 0.9 g
Base: cedarwood 2.2 g, sandalwood 1.8 g, incense 0.8 g
Carrier: perfumer's alcohol 41.0 g

On a 0.01 g scale, weigh base oils into a clean glass bottle; add ginger, then citrus and mint last to keep them bright. Add alcohol, cap, swirl until clear. Macerate sealed, cool and dark, 14 days — shake daily the first week, then rest 2 days. If cloudy, chill overnight and coffee-filter before bottling. Sparkling citrus and cool mint open it, ginger warms the heart, and the woods and incense dry down smooth and woody.

Safety: patch-test a drop on the inner elbow for 24 hours; skip use if it irritates, and avoid eyes and broken skin.
"""


def main() -> None:
    if not 1 <= len(ENTRY) <= 800:
        raise SystemExit(f"entry length {len(ENTRY)} outside 1-800 chars")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
