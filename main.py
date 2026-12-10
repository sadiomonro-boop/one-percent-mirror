#!/usr/bin/env python3
"""One-line joke: the moment a phone dies at 1% battery.

The program writes exactly one funny line to /output/entry.txt.
The line is a fixed, original one-liner about a phone dying at 1%
with the charger an inch away.
"""

import os

LINE = "The charger was an inch away when my phone died at 1%, so now I just sit here, holding a very expensive mirror."


def main():
    # The sealed gate needs UTF-8 text of 1-140 characters, one line.
    if not 1 <= len(LINE) <= 140 or "\n" in LINE:
        raise ValueError("line is outside the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
