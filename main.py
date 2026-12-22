#!/usr/bin/env python3
"""The strangest gift tag under the Christmas tree.

Design notes (final round):
- The sender is not a person but the tree farm itself, which flips a
  cosy Christmas tag into a grievance letter from the forest.
- "you took my brother in 2020, left the stump" gives the tree a
  family, a date, and physical evidence, all in nine words.
- The gift is a scarf: soft, ordinary, and exactly what a tree that
  lost its brother to a saw would send as a cold little threat.
- "We remember the saw" closes on collective memory rather than a
  punchline, so the menace lingers after the laugh.
"""

import os

TAG = (
    "To Dad, from the tree farm: you took my brother in 2020, "
    "left the stump. This scarf is a warning. We remember the saw."
)


def main() -> None:
    # Revision: guard the exact tag length so a stray edit to the
    # wording fails loudly instead of silently changing the entry.
    assert len(TAG) == 118, len(TAG)
    text = TAG + "\n"
    out_path = os.environ.get("ENTRY_OUTPUT")
    if out_path:
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    else:
        print(TAG)


if __name__ == "__main__":
    main()
