#!/usr/bin/env python3
"""A museum placard written in 3026 about a household object from 2026.

The program composes one deadpan sentence — the wall card a future
museum would pin beside a Roomba i7 — and stores it as UTF-8 text in
/output/entry.txt.  It relies only on the Python standard library and
contains no clocks, randomness or I/O beyond that single file, so the
bytes produced never change between runs.
"""

from pathlib import Path

# The card is kept as sentence fragments so each clause of the joke can
# be read on its own; they are joined with single spaces at write time.
FRAGMENTS = (
    "The Roomba i7, a disc that roamed each room at 2am",
    "bumping into chair legs, was catalogued by early excavators",
    "as a domestic pet, and its charging dock as the shrine",
    "to which it returned each night to die.",
)

DESTINATION = Path("/output/entry.txt")


def placard_sentence() -> str:
    """Return the full placard text as one sentence."""
    return " ".join(FRAGMENTS)


def write_placard() -> Path:
    """Write the placard to its destination, creating the folder.

    The text is encoded and written as raw bytes so the file holds
    exactly the sentence — no trailing newline, no translation.
    """
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_bytes(placard_sentence().encode("utf-8"))
    return DESTINATION


if __name__ == "__main__":
    write_placard()
