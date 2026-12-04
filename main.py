"""Fridge Raid Breakfast entry: write the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only, deterministic, no network. The recipe is held in this file so
both runs write exactly the same bytes.
"""

import os

RECIPE = """THE FRIDGE-RAID POWER SCRAMBLE
10 minutes · 1 pan · ~28 g protein · about $1.50

You need:
- 2 eggs
- 1 slice of bread
- A handful of frozen spinach
- 30 g grated cheese
- 3 tbsp Greek yogurt
- Butter or oil, salt, pepper

1. Put the bread in the toaster. Melt a knob of butter in a pan on medium heat.
2. Tip in the spinach and cook 1 minute until wilted, then push it to one side.
3. Beat the eggs with a pinch of salt and pour them in. Stir slowly until just set and creamy, about 2 minutes.
4. Scatter the cheese over the eggs and let it melt, about 30 seconds.
5. Pile the eggs on the toast, spoon the yogurt on the side, and season with pepper.

Why it works: salty melted cheese, creamy eggs, bright spinach, and cool yogurt to cut the richness — a full breakfast from whatever the fridge had left.
"""


def main() -> None:
    text = RECIPE
    # The house gate wants UTF-8 text of 1 to 1000 characters, not blank.
    if not (1 <= len(text) <= 1000):
        raise SystemExit("recipe must be 1 to 1000 characters")
    if not text.strip():
        raise SystemExit("recipe must not be only white space")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
