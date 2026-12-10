#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes a DIY Dior Sauvage-style EDP recipe (20 ml, 15%) to /output/entry.txt.
Formula: Calabrian bergamot top; Sichuan pepper, lavender, star anise heart;
ambroxan + vanilla base. Every material is given in drops and ml, with a
14-day maceration, dilution to 15% EDP, a pepper-rounding tip, and safety notes.
"""

import os

ENTRY = """DIY Sauvage-style EDP \u2014 20 ml at 15%

PROFILE: Calabrian bergamot opening, a spicy lavender heart, and a warm ambroxan-vanilla drydown.

CONCENTRATE (3.0 ml, 60 drops; 20 drops = 1 ml):
Top: Calabrian bergamot EO (bergapten-free) \u2014 18 drops (0.90 ml).
Heart: lavender EO \u2014 12 drops (0.60 ml); Sichuan pepper CO2 \u2014 6 drops (0.30 ml); star anise EO \u2014 4 drops (0.20 ml).
Base: ambroxan 10% in alcohol \u2014 12 drops (0.60 ml); vanilla absolute 10% \u2014 8 drops (0.40 ml).

METHOD: In a 30 ml amber glass bottle, add base notes first \u2014 vanilla, ambroxan \u2014 then star anise, lavender, pepper, and bergamot last so the citrus sits on top. Swirl 30 s. Macerate 14 days in a cool dark place, swirling daily. Add 17.0 ml perfumer's alcohol (95%), shake 1 min, rest 48 h. Pepper still sharp? Rest one more week. Label it; best after one more week.

SAFETY: Patch-test on the inner arm, wait 24 h. Alcohol is flammable: no flames, mix with ventilation. Store upright, cool and dark; use within 12 months."""

assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
