#!/usr/bin/env python3
"""make.fun bounty entry: The Funniest Thing Your Washing Machine Would Say.

Writes one original first-person washing-machine line to /output/entry.txt.
"""

import os

ENTRY = (
    "I've held one of your socks hostage for three years, and you still trust "
    "me with your favourite shirt. Bold. Reckless. Anyway \u2014 spin cycle starting."
)
MAX_CHARS = 280


def main() -> None:
    line = ENTRY
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry length {len(line)} outside 1..{MAX_CHARS}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
