"""La Vie-inspired kitchen perfume recipe entry.

Writes the final recipe text to /output/entry.txt.
"""

import os

TITLE = "La Vie-inspired kitchen perfume, 50 g"
LAYERS = "Top (5%): blackcurrant oil 1.0 g, pear oil 1.5 g. Heart (7%): iris oil 1.0 g, jasmine oil 1.5 g, orange blossom oil 1.0 g. Base (8%): praline accord 1.5 g, vanilla oil 1.0 g, patchouli oil 0.5 g, tonka bean oil 1.0 g. Carrier (80%): perfumer's alcohol 40.0 g. Total 50.0 g (100%)."
STEPS = "1) Tare a glass bottle on a 0.1 g scale. Add base oils, then heart, then top, re-taring between oils; swirl 30 seconds each time. 2) Add alcohol, cap, shake 1 minute. 3) Macerate capped in a dark cupboard 14 days, shaking 10 seconds daily; rest 2 more days, then pour into a spray bottle."
PATCH_TEST = "Patch test: dab a drop inside one elbow, wait 24 hours, and do not wear it if redness or itching appears."
LINES = (LAYERS, STEPS, PATCH_TEST)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 800


def build_recipe():
    """Assemble the four recipe lines with a trailing newline."""
    return "\n".join((TITLE, *LINES)) + "\n"


def check_recipe(text):
    """Fail loudly if the recipe would break the 1-800 char gate."""
    if not text.strip():
        raise ValueError("recipe is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"recipe is {len(text)} chars, over {MAX_CHARS}")


def main():
    text = build_recipe()
    check_recipe(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return text


if __name__ == "__main__":
    written = main()
    with open(OUTPUT_PATH, encoding="utf-8", newline="") as handle:
        read_back = handle.read()
    if read_back != written:
        raise RuntimeError("read-back does not match the recipe written")
    check_recipe(read_back)
