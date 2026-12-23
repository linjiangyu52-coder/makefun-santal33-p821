#!/usr/bin/env python3
"""Write a concise DIY Santal 33-inspired fragrance formula.

The text is capped at 1000 characters by the competition gate, so the
recipe is kept tight while still giving exact grams, a dilution ratio,
maceration steps and a patch-test safety note.
"""

import os

FORMULA = """Sandalwood at the Kitchen Table (inspired by Santal 33)

Weigh 10.00 g of concentrate on a 0.01 g scale, base first.
TOP: cardamom oil 0.35 g; violet leaf absolute (10% in DPG) 0.30 g.
HEART: methyl ionone gamma 0.85 g; orris butter (10% in DPG) 0.40 g; Hedione 1.10 g.
BASE: Sandalore 2.20 g; Ebanol 0.70 g; Iso E Super 1.90 g; Cedramber 0.55 g; ambroxan 0.45 g; ethylene brassylate 0.90 g; Suederal LT 0.20 g; isobutyl quinoline (1% in DPG) 0.10 g.

Dilute: stir into 40.00 g perfumer's alcohol = 50 g at 20%, EDP strength. Cap, shake, macerate dark and cool 14 days (shake daily week one), chill 24 h, coffee-filter, bottle.

Cardamom and green violet over powdery iris, settling into creamy sandalwood, dry cedar, soft leather and clean musk.

Safety: patch-test one drop on the inner forearm, wait 24 h, and do not wear it if skin itches or reddens. Keep from eyes, broken skin, children and flame; check each material's IFRA fine-fragrance limit before scaling up. Personal use only.
"""


def main() -> None:
    assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FORMULA)
    print(FORMULA)
    print(f"[{len(FORMULA)} characters]")


if __name__ == "__main__":
    main()
