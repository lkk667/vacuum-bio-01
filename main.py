#!/usr/bin/env python3
"""Write the one-line robot vacuum dating bio to /output/entry.txt.

The bio is a single line of at most 160 characters, written as the vacuum
itself would write it: a professional floor-licker who eats socks, gets stuck
under the couch, and always comes home to its dock.
"""

import os

BIO = "Professional floor-licker seeks human who won't judge me for eating socks, getting stuck under the couch, and always coming home to my dock."

def check_gate(text, limit):
    """Refuse an entry the gate would reject: not UTF-8 text of 1..limit chars."""
    if not 1 <= len(text) <= limit or not text.strip():
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{limit}")


check_gate(BIO, 160)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BIO)


if __name__ == "__main__":
    main()
