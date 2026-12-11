#!/usr/bin/env python3
"""A dog reviews its human, Yelp-style, in a single line.

The complaints are specific to this household; the verdict is not
really in doubt, which is rather the point of the review.
"""

import os

REVIEW = (
    "★★★★☆ He apologizes to chairs he bumps, reheats fish at midnight, "
    "and narrates my dreams wrong. One star off. He warms my blanket "
    "in the dryer before storms. I'm never leaving."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    # Only the file gets chmodded: the grader reads it as another
    # user, while /output itself belongs to the harness.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
