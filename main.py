#!/usr/bin/env python3
"""Gift tag from a thermostat that has been keeping receipts since 2015.

Dependency-free and offline: assembles one fictional Christmas gift tag
from named fragments, checks it against the contest gate (UTF-8 text,
1-120 characters, one line, not only white space), and writes it to
/output/entry.txt (or $ENTRY_OUTPUT when set, for local runs).
"""

import os
import sys

ADDRESSEE = "Dad"
SENDER = "the thermostat"
SETTING = "68 since 2015"
EVIDENCE = "I logged every tap, every lie"
GIFT = "Socks are hush money"
ULTIMATUM = "Freeze or confess"

# The sealed gate's character budget; the tag is built to sit inside it.
CHAR_LIMIT = 120


def build_tag() -> str:
    """Join the fragments into the single-line tag, punchline last."""
    opening = f"To {ADDRESSEE}, from {SENDER}: {SETTING}."
    middle = f"{EVIDENCE}. {GIFT}."
    closing = f"{ULTIMATUM}."
    return " ".join((opening, middle, closing))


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
