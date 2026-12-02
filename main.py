#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one single-sentence museum wall card to /output/entry.txt.
Pure Python standard library only — no third-party packages.
"""

import os

TEXT = "Microwave oven, 2026: a box that beeped when food was hot outside and frozen at the center."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
