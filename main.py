#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line -- the review a cat would write about its human's
life choices, in the cat's own voice -- to /output/entry.txt.
"""

import os

LINE = (
    "Two stars out of five. You sold your sunbeam hours to a job that pays "
    "in stress, bought stuff I cannot sit on, and cry into my fur about "
    "someone who never fed me. I would fire you, but you open cans."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
