#!/usr/bin/env python3
"""Midnight Date Night: a three-ingredient 2 AM snack, written to entry.txt."""
import os
import sys

TITLE = "Midnight Date Night"

INGREDIENTS = (
    "Exactly three ingredients: 6 Medjool dates, "
    "2 tablespoons salted peanut butter, 1 teaspoon chili crisp."
)

STEPS = [
    "1. Split each date open and remove the pit.",
    "2. Fill the hollow with peanut butter, like a tiny boat.",
    "3. Spoon chili crisp over the top, crunchy bits and all.",
]

CLOSING = (
    "First bite: caramel chew, creamy peanut, then crunchy chili heat "
    "arriving fashionably late. Eat one now; freeze the rest for 10 minutes "
    "and they become tiny candy bars. No cooking, no plate, fridge light only."
)


def build_recipe():
    parts = [TITLE, "", INGREDIENTS, ""] + STEPS + ["", CLOSING]
    return "\n".join(parts)


def output_path():
    if len(sys.argv) > 1:
        return os.path.join(sys.argv[1], "entry.txt")
    return os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def main():
    recipe = build_recipe()
    n = len(recipe)
    if not 1 <= n <= 600:
        raise SystemExit(f"recipe length {n} outside 1-600 characters")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(recipe + "\n")
    os.chmod(path, 0o644)
    print(recipe)
    print(f"\nWrote {path} ({n} chars)")


if __name__ == "__main__":
    main()
