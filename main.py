#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The joke is fixed and deterministic: the same line is produced on
every run, so the output never changes between runs.
"""

import os
import sys

# One original line: the robot vacuum has taken over the household
# pecking order and now acts as the dog's landlord.
JOKE = (
    "My robot vacuum charges the dog rent for the hallway "
    "and leaves eviction notices under the sofa."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the joke, no trailing newline, so the file holds
    # one line of 1-240 characters.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
