#!/usr/bin/env python3
"""Midnight pantry rescue: savory oat porridge with egg and soy."""
import os
from pathlib import Path

CARD = """MIDNIGHT PANTRY: SAVORY OAT PORRIDGE, EGG & SOY
1 bowl | 8 min | 1 small pot

INGREDIENTS (1 part oats : 7 parts liquid)
40 g rolled oats (8 tbsp)
280 ml water (or 200 ml water + 80 ml milk)
1 egg, beaten with a pinch of salt
10 ml soy sauce (2 tsp), 5 ml sesame oil
1/2 tsp sugar, 1/4 tsp pepper, pinch chilli

METHOD
1. Boil water; stir in oats + pinch of salt.
2. Simmer 3 min, stirring, like loose risotto.
   Frozen peas or corn can join here.
3. Low heat: drizzle egg in a thin stream, wait
   10 sec, stir once for silky ribbons.
4. Cook 1 min; it should mound, then spread.
5. Off heat, fold in soy, sugar, pepper, chilli,
   sesame oil. Rest 1 min; it thickens. Taste:
   salty, warm, toasty; add soy 1/2 tsp if flat.

PRO TIP: Too thick? +30 ml hot water. Too thin?
Simmer 60 sec. No egg? 2 tbsp tuna/cheese. No
soy? 1/2 tsp salt + lemon. Comfort first.
"""


def main() -> None:
    text = CARD
    if not 600 <= len(text) <= 950:
        raise SystemExit(f"card length {len(text)} outside 600-950")
    for needle in ("INGREDIENTS", "METHOD", "PRO TIP", "40 g", "280 ml"):
        if needle not in text:
            raise SystemExit(f"missing required detail: {needle}")
    if not text.endswith("\n") or text.endswith("\n\n"):
        raise SystemExit("card must end with exactly one newline")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text, end="")
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
