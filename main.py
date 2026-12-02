#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one single-sentence museum wall card to /output/entry.txt.
Pure Python standard library only — no third-party packages.
"""

import os

# The placard sentence: one line a 3026 archaeologist can parse at a glance.
# It names the object, dates it, and captures the microwave's defining
# paradox — it announced "done" while the food was hot outside, frozen inside.
PLACARD_TEXT = "Microwave oven, 2026: a box that beeped when food was hot outside and frozen at the center."

OUTPUT_PATH = "/output/entry.txt"


def write_placard():
    """Write the wall card exactly as authored — no trailing newline."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PLACARD_TEXT)


def main():
    write_placard()


if __name__ == "__main__":
    main()
