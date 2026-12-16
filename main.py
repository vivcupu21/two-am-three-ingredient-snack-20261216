"""Write one short 2 AM three-ingredient snack recipe to entry.txt."""

import os

RECIPE = """2 AM Couch Nachos

Ingredients (exactly 3):
1. Two handfuls of tortilla chips
2. One handful of shredded cheese
3. Hot sauce

Steps:
1. Spread the chips in a single layer on a microwave-safe plate, so every chip stays crisp.
2. Scatter the cheese over all of them, edge to edge.
3. Microwave about 45 seconds, just until the cheese melts into long, stretchy pulls.
4. Dot generously with hot sauce and eat hot, straight off the plate.

Salty, crunchy, cheesy, spicy, ready in a minute: no pan, no shopping, one plate to wash.
"""


def check_recipe(text):
    """Refuse to emit anything the 1-to-600-character gate would reject."""
    if not text.strip():
        raise ValueError("recipe is blank")
    if len(text) > 600:
        raise ValueError(f"recipe is {len(text)} characters, over the 600 limit")
    text.encode("utf-8")  # raises if the text cannot be written as UTF-8


def main():
    check_recipe(RECIPE)
    # An empty env var would point at the working directory; fall back instead.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
