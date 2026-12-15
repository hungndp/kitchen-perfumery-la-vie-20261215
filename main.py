"""Kitchen Perfumery: an inspired-by La Vie Est Belle DIY recipe.

Writes one short recipe text to /output/entry.txt. The blend is an
original inspired-by formula built only from the perfume's public
notes, scaled to a 50 g batch a beginner can weigh on a 0.1 g scale:
10.0 g of fragrance oils (20%) in 40.0 g of perfumer's alcohol.
"""

import os

ENTRY = """La Vie-inspired kitchen perfume, 50 g
Top (5%): blackcurrant oil 1.0 g, pear oil 1.5 g. Heart (7%): iris oil 1.0 g, jasmine oil 1.5 g, orange blossom oil 1.0 g. Base (8%): praline accord 1.5 g, vanilla oil 1.0 g, patchouli oil 0.5 g, tonka bean oil 1.0 g. Carrier (80%): perfumer's alcohol 40.0 g. Total 50.0 g (100%).
1) Tare a glass bottle on a 0.1 g scale. Add base oils, then heart, then top, re-taring between oils; swirl 30 seconds each time. 2) Add alcohol, cap, shake 1 minute. 3) Macerate capped in a dark cupboard 14 days, shaking 10 seconds daily; rest 2 more days, then pour into a spray bottle.
Patch test: dab a drop inside one elbow, wait 24 hours, and do not wear it if redness or itching appears.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
