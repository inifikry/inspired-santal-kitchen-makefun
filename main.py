"""Kitchen perfumery entry: write the inspired-by formula to /output/entry.txt."""

import os

# Fixed output text; keep verbatim so the generated file stays identical.
TEXT = """Inspired-by Santal 33 - 10 g concentrate (not a replica)
Top: cardamom EO 0.30 g; alpha-ionone (violet-iris) 0.60 g; Hedione 0.50 g.
Heart: Javanol 1.80 g; sandalwood EO 1.20 g; Virginia cedarwood EO 0.90 g; Ambroxan 10% in DPG 1.50 g.
Base: Iso E Super 2.00 g; ethylene brassylate 0.60 g; cypriol (papyrus-like) EO 0.40 g; birch tar 1% in DPG 0.20 g.
Total 10.00 g. Dilute with 40.00 g perfumer's alcohol = 50 g at 20% concentrate.
Method: weigh base, then heart, then top into glass on a 0.01 g scale; warm the sealed bottle in lukewarm water if the musk is solid, stir until clear. Rest concentrate 7 days in the dark, add alcohol, macerate 3-4 weeks cool and dark, shaking gently daily in week 1. Filter if cloudy; bottle.
Patch test: spray once on inner forearm, wait 24 h before wearing; stop if redness or itching. Avoid eyes and broken/irritated skin; flammable, keep from children and heat. Check each supplier SDS/IFRA limit before scaling.
"""


def main():
    """Create the output directory and write TEXT unchanged."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
