#!/usr/bin/env python3
"""GPS voice line for make.fun bounty
u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.

Writes exactly one line - a cheerful GPS voice line spoken to a
completely lost driver - to /output/entry.txt and prints it.
"""

import os

LINE = (
    "Recalculating... in 400 feet, turn left into that cornfield. "
    "I have absolutely no idea where we are, but I say it "
    "with total confidence!"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
