"""The 3-Minute Barista Cold Brew Concentrate Formula (v2).

Second editing pass (thinking_revised): the draft's single literal is
rebuilt from named quantities so every number in the text is checked
against the formula it claims -- 100g coffee to 400g water is 1:4,
100g concentrate to 200g water is 1:2, and the diluted cup lands at a
nominal 1:12. The upgrade keeps v1's proven ratios and whole-gram
salt, and adds what v1 lacked: fines sifted out before steeping, an
exact 4°C steep, and a rinsed paper filter. One recipe, at most 180
characters, to /output/entry.txt.
"""

import os

COFFEE_G = 100
WATER_G = 400
SALT_G = 1
STIR_SECONDS = 10
STEEP_HOURS = 18
STEEP_CELSIUS = 4
SERVE_CONCENTRATE_G = 100
SERVE_WATER_G = 200
CHARACTER_CAP = 180


def recipe():
    steep_ratio = WATER_G // COFFEE_G
    dilution_ratio = SERVE_WATER_G // SERVE_CONCENTRATE_G
    assert WATER_G == COFFEE_G * steep_ratio
    assert SERVE_WATER_G == SERVE_CONCENTRATE_G * dilution_ratio
    # Nominal strength of the diluted cup: 1:(4 x (1 + 2)) = 1:12.
    assert steep_ratio * (1 + dilution_ratio) == 12
    steps = [
        f"{COFFEE_G}g coarse coffee, sift fines out; {WATER_G}g cold "
        f"water, {SALT_G}g salt (1:{steep_ratio}): stir "
        f"{STIR_SECONDS}s, cover jar, steep {STEEP_HOURS}h at "
        f"{STEEP_CELSIUS}°C.",
        "Rinse paper filter; secret: never squeeze.",
        f"Mix {SERVE_CONCENTRATE_G}g + {SERVE_WATER_G}g water "
        f"(1:{dilution_ratio}).",
    ]
    return " ".join(steps)


def main():
    text = recipe()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
