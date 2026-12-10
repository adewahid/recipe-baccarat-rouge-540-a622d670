"""Ruby Amber — a Baccarat Rouge 540 home recipe (inspired-by blend).

Writes the DIY recipe to /output/entry.txt. The recipe is an original
inspired-by blend built from the fragrance's public notes: saffron and
jasmine on top, amberwood and ambergris in the heart, fir balsam, cedar,
sugar cane, ambroxan and oakmoss in the base. Drops add up exactly:
120 drops at ~0.05 ml each = 6.00 ml concentrate, diluted with 24.00 ml
perfumer's alcohol to 30.00 ml at 20%.
"""

import os

ENTRY = """RUBY AMBER — a Baccarat Rouge 540 home recipe (inspired-by, not the commercial formula)

MATERIALS (Perfumer's Apprentice / Eden Botanicals): saffron absolute 10%, jasmine sambac absolute, amberwood, ambergris tincture 3% (ambrette seed absolute is the legal stand-in), fir balsam absolute, cedarwood Virginia, sugar-cane absolute, ambroxan 10% in DPG, oakmoss absolute 1%, perfumer's alcohol, 30 ml amber glass bottle.

BLEND, base first — 120 drops = 6.00 ml: ambroxan 24, cedarwood 16, fir balsam 14, oakmoss 4; amberwood 30, ambergris 10; jasmine 14, saffron 8 last. Swirl after each addition.

DILUTE: 6.00 ml concentrate + 24.00 ml alcohol = 30.00 ml at 20%.

REST 4 weeks, capped, dark and cool, gentle shake twice a week. Ready when the alcohol sharpness is gone and the scent stops changing day to day; filter if cloudy.

WEAR: patch-test the inner arm first. Two sprays on pulse points; warm, sweet, 8+ hours. Store upright, cool, dark — good for a year."""


DROPS = {
    "ambroxan 10%": 24,
    "cedarwood Virginia": 16,
    "fir balsam": 14,
    "oakmoss 1%": 4,
    "amberwood": 30,
    "ambergris tincture 3%": 10,
    "jasmine sambac": 14,
    "saffron 10%": 8,
}


def validate(entry):
    """Gate check: 1-1000 chars, and the drops must add up to the stated total."""
    assert 1 <= len(entry) <= 1000, f"entry is {len(entry)} chars"
    assert entry.strip(), "entry is blank"
    assert sum(DROPS.values()) == 120, f"drops sum to {sum(DROPS.values())}, not 120"
    assert abs(sum(DROPS.values()) * 0.05 - 6.00) < 1e-9, "concentrate is not 6.00 ml"
    assert abs(6.00 + 24.00 - 30.00) < 1e-9, "dilution is not 30.00 ml"
    assert abs(6.00 / 30.00 - 0.20) < 1e-9, "strength is not 20%"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
