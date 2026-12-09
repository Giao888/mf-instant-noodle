#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes one sentence describing a single real-world upgrade that turns a
packet of instant noodles into a restaurant-grade bowl, to entry.txt.
The upgrade is one finishing move at the end of cooking: a cracked egg
for silkiness, butter for richness, chili crisp for heat, scallions for
freshness — all pantry staples, no extra shopping, no extra pot.

Output goes to MAKEFUN_OUTPUT_DIR when set, else /output, matching the
program/v1 harness contract (the entry program writes /output/entry.txt).
"""

import os

ENTRY_LINE = (
    "Crack an egg into the broth in the last minute, swirl in a knob of "
    "butter and a spoonful of chili crisp, then top with scallions for a "
    "silky, restaurant-grade bowl."
)


def main() -> None:
    # Gate self-check: the sealed scorer accepts 1-180 UTF-8 characters,
    # not only white space, on a single line.
    if not 1 <= len(ENTRY_LINE) <= 180:
        raise ValueError("entry line must be 1-180 characters")
    if "\n" in ENTRY_LINE or not ENTRY_LINE.strip():
        raise ValueError("entry line must be a single non-blank line")
    if not ENTRY_LINE.endswith("."):
        raise ValueError("entry line must be one sentence ending in a period")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
