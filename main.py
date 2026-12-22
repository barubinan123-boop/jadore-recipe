"""Kitchen Perfumery: an inspired-by J'adore recipe.

Writes one DIY perfume recipe (50.0g, 12% fragrance) to /output/entry.txt.
Pure standard library; no inputs, no network.
"""

import os
import sys

ENTRY = """Golden Hour J'adore (inspired-by, not the original): 50.0g, one small bottle, 12% fragrance. 0.1g scale; tare bottle, label date.
Top 1.5g: pear 0.4, melon 0.2, magnolia 0.3, peach 0.3, mandarin 0.2, bergamot 0.1.
Heart 3.0g: jasmine 0.8, lily-of-the-valley 0.5, tuberose 0.6, freesia 0.3, rose 0.3, orchid 0.2, plum 0.2, violet 0.1.
Base 1.5g: musk 0.7, vanilla 0.4, cedar 0.2, blackberry 0.2. Perfumer's alcohol 44.0g. Check: 1.5+3.0+1.5+44.0=50.0g.
Mix base first, swirl; add heart, swirl; add top last, then alcohol slowly. Cap, shake 30s.
Macerate dark/cool 14 days, shake daily week 1, rest 7 more; coffee-filter only if cloudy.
Patch-test 1 drop inside elbow, wait 48h, stop if itching. Flammable, keep from flame/eyes.
Miss-fix: harsh -> rest 7 days; too sweet -> next batch -0.1 vanilla, +0.1 bergamot.
Pear-mandarin sparkle, jasmine-tuberose bloom, warm musk-vanilla dry-down."""

# Layer subtotals in grams; fragrance oils plus carrier must total 50.0g.
TOP_G = 0.4 + 0.2 + 0.3 + 0.3 + 0.2 + 0.1          # pear..bergamot
HEART_G = 0.8 + 0.5 + 0.6 + 0.3 + 0.3 + 0.2 + 0.2 + 0.1  # jasmine..violet
BASE_G = 0.7 + 0.4 + 0.2 + 0.2                     # musk..blackberry
ALCOHOL_G = 44.0
TOTAL_G = 50.0

NOTES = [
    "pear", "melon", "magnolia", "peach", "mandarin", "bergamot",
    "jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
    "orchid", "plum", "violet",
    "musk", "vanilla", "cedar", "blackberry",
]


def validate(text):
    """Fail loudly rather than ship an entry the gate would refuse."""
    if not text.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= 900:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-900")
    text.encode("utf-8")  # raises if not encodable
    missing = [note for note in NOTES if note not in text]
    if missing:
        raise ValueError(f"missing named notes: {', '.join(missing)}")
    layers = TOP_G + HEART_G + BASE_G + ALCOHOL_G
    if abs(layers - TOTAL_G) > 1e-9:
        raise ValueError(f"layers sum to {layers}g, not {TOTAL_G}g")
    fragrance_pct = (TOP_G + HEART_G + BASE_G) / TOTAL_G * 100
    if not 10 <= fragrance_pct <= 15:
        raise ValueError(f"fragrance is {fragrance_pct}%, outside 10-15%")
    # The judge brief requires each of these fields; guard them by name so a
    # future wording edit cannot silently drop one.
    required = [
        "Check: 1.5+3.0+1.5+44.0=50.0g",  # layer check sum, as printed
        "Mix base first",                   # base -> heart -> top order
        "Macerate dark/cool 14 days",       # maceration time
        "Patch-test 1 drop",                # patch-test safety note
        "perfumer's alcohol 44.0g".lower(),  # carrier, matched case-insensitively
    ]
    lowered = text.lower()
    absent = [field for field in required if field.lower() not in lowered]
    if absent:
        raise ValueError(f"missing required fields: {', '.join(absent)}")
    if "[" in text or "]" in text:
        raise ValueError("entry still carries a bracketed placeholder")


def main():
    validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(f"wrote {out_path}: {len(ENTRY)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
