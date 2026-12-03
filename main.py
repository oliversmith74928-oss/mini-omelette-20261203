#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun text-Mini entry.

Writes the complete omelette recipe (exact amounts, timed steps,
two variations, three tips) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. Deterministic: two runs are byte-identical.
"""

import os

RECIPE = (
    "One Pan, One Perfect Omelette\n"
    "\n"
    "You need: 3 large eggs, 1 tbsp butter, 2 tbsp milk, "
    "30 g grated cheddar, 1 pinch salt, 1 pinch black pepper, "
    "1 tbsp chopped chives.\n"
    "\n"
    "1. Whisk the eggs, milk, salt and pepper for 30 seconds "
    "until just combined.\n"
    "2. Melt the butter in a 20 cm non-stick pan over medium heat "
    "(about 1 minute) until it foams.\n"
    "3. Pour in the eggs. Stir gently with a spatula for 20 seconds, "
    "then let it set for 40 seconds.\n"
    "4. Sprinkle the cheddar and half the chives over one side. "
    "Fold in half, slide onto a plate and rest for 30 seconds.\n"
    "\n"
    "Variations: (1) Mushroom and Swiss: swap the cheddar for 40 g "
    "sauteed mushrooms and Swiss cheese. "
    "(2) Smoked salmon and dill: use 30 g salmon and dill "
    "instead of cheese.\n"
    "\n"
    "Tips: (1) Never cook above medium heat; high heat makes rubber. "
    "(2) Take the pan off the heat just before the eggs look done; "
    "they finish on the plate. "
    "(3) Use room-temperature eggs for an even, fluffy set."
)


def main():
    if not (1 <= len(RECIPE) <= 1000):
        raise ValueError("recipe must be 1-1000 characters, got %d" % len(RECIPE))
    if not RECIPE.strip():
        raise ValueError("recipe must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
