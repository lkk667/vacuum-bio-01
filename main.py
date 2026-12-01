#!/usr/bin/env python3
"""Write the one-line robot vacuum dating bio to /output/entry.txt.

The bio is a single line of at most 160 characters, written as the vacuum
itself would write it: a professional floor-licker who eats socks, gets stuck
under the couch, and always comes home to its dock.
"""

import os

BIO = "Professional floor-licker seeks human who won't judge me for eating socks, getting stuck under the couch, and always coming home to my dock."

# The gate allows 1 to 160 characters; refuse to write an entry that breaks it.
assert 1 <= len(BIO) <= 160, f"bio is {len(BIO)} chars, gate allows 1-160"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BIO)


if __name__ == "__main__":
    main()
