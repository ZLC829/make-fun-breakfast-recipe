"""Write the Skillet Egg-Veg Power Bowl recipe to entry.txt.

Entry for make.fun's "Fridge Raid Breakfast: The $5 Student Recipe
Contest" (u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6).

Standard library only. The output is a fixed string: fully deterministic,
identical bytes on every run. No timestamps, no randomness, no network.
"""

import os

RECIPE = """Skillet Egg-Veg Power Bowl
Ingredients (1 serving): 2 large eggs; 80g frozen mixed vegetables; 100g plain Greek yogurt; 1 slice whole-wheat bread; 1 tsp oil; salt, pepper, chili flakes to taste.
Steps:
1. Heat the oil in one pan over medium heat; cook the frozen veg for 3-4 min until hot and lightly browned at the edges.
2. Push the veg to one side; crack in the eggs and scramble for 2-3 min, then stir everything together.
3. Toast the bread; pile the hot eggs and veg on top, spoon over the cool yogurt and finish with salt, pepper and chili flakes.
About 27g protein per serving. Ready in ~10 minutes from a basic student fridge.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
