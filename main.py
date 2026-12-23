"""Kitchen Perfumery: inspired-by Santal 33 formula (<=1000 chars).

Writes the formula to /output/entry.txt; prints it when /output is absent.
Concentrate grams sum to exactly 10.00 g; diluted at 20% in ethanol.
"""
import os

TEXT = """Santal 33-inspired, 10.00 g concentrate (weigh 0.01 g scale)
BASE: Javanol 2.40 g, sandalwood oil (Santalum album) 1.20 g, Iso E Super 2.00 g, Ambroxan 0.60 g, Atlas cedarwood 0.70 g, cypriol (papyrus) 0.30 g, Galaxolide musk 0.20 g, isobutyl quinoline 10% in DPG (leather) 0.20 g.
HEART: Hedione 1.00 g, alpha-ionone (iris/violet) 0.80 g, orris butter 0.10 g, violet leaf absolute 0.05 g.
TOP: cardamom oil 0.45 g.
Mix base first in amber glass, then heart, cardamom last; swirl, cap, rest 7 days dark. Dilute 20%: 10 g concentrate + 40 g perfumer's ethanol (50 g parfum). Macerate 4 weeks cool and dark, shake daily week 1, then weekly; chill 24 h, paper-filter into spray bottle.
Patch test: 1 spray on inner elbow, wait 24-48 h; stop if red or itchy. Violet leaf and orris are potent: never exceed these weights or wear concentrate undiluted; keep away from flame, eyes and children. Warm creamy sandalwood first, dry iris, a whisper of smoke-leather last."""


def main():
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    else:
        print(TEXT)


if __name__ == "__main__":
    main()
