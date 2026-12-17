"""The 3-Minute Barista Cold Brew Concentrate Formula.

A 1:4 concentrate (100g coffee to 400g cold water, 1g salt) steeped
18 hours in the fridge, paper-filtered without squeezing, then mixed
100g concentrate to 200g cold water (1:2) for a nominal 1:12 cup.
Writes the one recipe, at most 180 characters, to /output/entry.txt.
"""

import os

COFFEE_G = 100
WATER_G = 400
SALT_G = 1
STIR_SECONDS = 10
STEEP_HOURS = 18
SERVE_CONCENTRATE_G = 100
SERVE_WATER_G = 200
CHARACTER_CAP = 180


def recipe():
    steep_ratio = WATER_G // COFFEE_G
    dilution_ratio = SERVE_WATER_G // SERVE_CONCENTRATE_G
    assert WATER_G % COFFEE_G == 0 and SERVE_WATER_G % SERVE_CONCENTRATE_G == 0
    parts = [
        f"{COFFEE_G}g coarse breadcrumb coffee, {WATER_G}g cold water, "
        f"{SALT_G}g salt (1:{steep_ratio}): stir {STIR_SECONDS}s, cover jar, "
        f"fridge {STEEP_HOURS}h.",
        "Paper-filter; secret: never squeeze.",
        f"Mix {SERVE_CONCENTRATE_G}g concentrate + {SERVE_WATER_G}g "
        f"cold water (1:{dilution_ratio}).",
    ]
    return " ".join(parts)


def main():
    text = recipe()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
