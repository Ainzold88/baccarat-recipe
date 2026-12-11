#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe entry.

Writes one original inspired-by DIY recipe recreating the Baccarat Rouge 540
scent at home from its public notes, to /output/entry.txt — exactly the text
below, byte for byte.
"""

import os

ENTRY = (
    # The recipe is one continuous text: ingredients and proportions first,
    # then the mixing order, maceration, dilution, and wearing notes.
    "Baccarat Rouge 540 at home — inspired-by blend, 30 ml. You need: "
    "perfumer's alcohol 25 ml, saffron infusion 4 drops, jasmine absolute "
    "6 drops, amberwood 8 drops, ambergris tincture 6 drops, fir balsam "
    "5 drops, cedarwood 5 drops, ambroxan 4 drops, oakmoss absolute "
    "2 drops, sugar-cane accord 3 drops. Buy aroma chemicals from a "
    "perfumery supplier, not food oils. Mix in a dark glass bottle in this "
    "order: saffron and jasmine, then amberwood and ambergris, then balsam, "
    "cedar, ambroxan and oakmoss, finishing with the sugar-cane accord. "
    "Top up with alcohol, cap and shake gently. Macerate 4 weeks in a cool "
    "dark place, shaking once a week — the saffron-amber spine needs time "
    "to round out. Already eau de parfum strength (about 20%); for a "
    "lighter scent, mix 1 part blend with 1 part alcohol. Apply 2 sprays "
    "to warm skin, never rub. Store upright away from light and heat; "
    "keeps 12 months."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
