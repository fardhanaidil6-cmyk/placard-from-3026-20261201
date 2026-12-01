#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one deadpan museum wall card — a single sentence from the year
3026 explaining an ordinary 2026 household object to future
archaeologists — to /output/entry.txt.

Pure standard library, deterministic, no network, no randomness:
the same sentence, byte for byte, on every run.
"""

import os

PLACARD = (
    "The Roomba i7, a disc that roamed each room at 2am bumping into "
    "chair legs, was catalogued by early excavators as a domestic pet, "
    "and its charging dock as the shrine to which it returned each "
    "night to die."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLACARD)


if __name__ == "__main__":
    main()
