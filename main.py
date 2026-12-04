"""Write the Skillet Egg-Veg Power Bowl recipe to entry.txt.

Entry for make.fun's "Fridge Raid Breakfast: The $5 Student Recipe
Contest" (u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6).

Standard library only. The output is one fixed string, so every run
writes byte-identical output. No network, no timestamps, no randomness.

Contract: writes RECIPE unchanged to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). RECIPE is the entry text itself — edit it
only if the recipe itself changes, never to add timestamps or variation.
"""

import os
from pathlib import Path

RECIPE = """Skillet Egg-Veg Power Bowl
Ingredients (1 serving): 2 large eggs; 80g frozen mixed vegetables; 100g plain Greek yogurt; 1 slice whole-wheat bread; 1 tsp oil; salt, pepper, chili flakes to taste.
Steps:
1. Heat the oil in one pan over medium heat; cook the frozen veg for 3-4 min until hot and lightly browned at the edges.
2. Push the veg to one side; crack in the eggs and scramble for 2-3 min, then stir everything together.
3. Toast the bread; pile the hot eggs and veg on top, spoon over the cool yogurt and finish with salt, pepper and chili flakes.
About 27g protein per serving. Ready in ~10 minutes from a basic student fridge.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(RECIPE, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
