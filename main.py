#!/usr/bin/env python3
"""Gift tag from a Christmas tree farm that remembers the saw.

Dependency-free and offline: assembles one fictional Christmas gift tag
from named fragments, checks it against the contest gate (UTF-8 text,
1-120 characters, one line, not only white space), and writes it to
/output/entry.txt (or $ENTRY_OUTPUT when set, for local runs).
"""

import os
import sys

ADDRESSEE = "Dad"
SENDER = "the tree farm"
GRIEVANCE = "you took my brother in 2020, left the stump"
GIFT = "This scarf is a warning"
THREAT = "We remember the saw"

# The sealed gate's character budget; the tag is built to sit inside it.
CHAR_LIMIT = 120


def build_tag() -> str:
    """Join the fragments into the single-line tag, threat last."""
    opening = f"To {ADDRESSEE}, from {SENDER}: {GRIEVANCE}."
    closing = f"{GIFT}. {THREAT}."
    return " ".join((opening, closing))


def check_tag(tag: str) -> None:
    """Fail loudly if the tag would fail the sealed gate."""
    if not 1 <= len(tag) <= CHAR_LIMIT:
        raise ValueError(f"tag is {len(tag)} characters, gate allows 1-{CHAR_LIMIT}")
    if not tag.strip():
        raise ValueError("tag is only white space")
    if "\n" in tag or "\r" in tag:
        raise ValueError("tag must be a single line")
    tag.encode("utf-8")  # raises if not encodable as UTF-8


def output_path() -> str:
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    tag = build_tag()
    check_tag(tag)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(tag + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
