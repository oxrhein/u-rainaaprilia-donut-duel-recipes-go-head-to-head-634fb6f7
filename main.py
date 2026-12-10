#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head — make.fun entry.

One-liner entry: the slow, twice-fried glazed brioche beats the
15-minute air-fryer shortcut 3-0, and the judges are still tasting
raw flour at 9 a.m. (171 characters, inside the 1-1000 gate.)

Stdlib only. Writes the line to /output/entry.txt and prints it.
"""

import os

LINE = (
    "Glazed brioche, fried twice in brown butter and drowned in "
    "burnt-honey glaze, beat the 15-minute air-fryer shortcut 3-0 "
    "\u2014 the judges were still tasting raw flour at 9 a.m."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
