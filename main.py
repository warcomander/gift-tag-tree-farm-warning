#!/usr/bin/env python3
"""Write the strangest gift tag under the Christmas tree.

The tag is assembled from fragments so every beat of the joke stays
visible in the source: a polite address line, an accusation with a
date, the stump left behind, the scarf reframed as a warning, and
the closing threat from the trees. Dependency-free and offline.
"""

import os

# --- Fragments of the tag -------------------------------------------
ADDRESSEE = "To Dad,"
SENDER = "from the tree farm:"
ACCUSATION = "you took my brother in 2020,"
EVIDENCE = "left the stump."
GIFT = "This scarf is a warning."
THREAT = "We remember the saw."

FRAGMENTS = (ADDRESSEE, SENDER, ACCUSATION, EVIDENCE, GIFT, THREAT)

MIN_CHARS = 1
MAX_CHARS = 120


def build_tag() -> str:
    """Join the fragments into one single-line gift tag.

    Order matters: address, sender, accusation, evidence, gift,
    threat -- the politeness curdles beat by beat.
    """
    tag = " ".join(part.strip() for part in FRAGMENTS)
    return " ".join(tag.split())  # collapse any stray double spaces


def validate(tag: str) -> str:
    """Enforce the competition limits: 1-120 chars, one line."""
    if not (MIN_CHARS <= len(tag) <= MAX_CHARS):
        raise ValueError(f"tag length {len(tag)} outside 1-120")
    if "\n" in tag or "\r" in tag:
        raise ValueError("tag must be a single line")
    if not tag.strip():
        raise ValueError("tag must not be blank")
    tag.encode("utf-8")  # must be valid UTF-8 text
    return tag


def main() -> None:
    tag = validate(build_tag())
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(tag + "\n")


if __name__ == "__main__":
    main()
