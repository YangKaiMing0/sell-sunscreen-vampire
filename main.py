#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes a single line (at most 199 characters) that sells sunscreen to a
vampire to /output/entry.txt. Deterministic, standard library only.
"""

import os

ENTRY = (
    "SPF 100: the only thing between you and bursting into flames at brunch "
    "\u2014 stay pale, stay pretty, stay undead, and stop sparkling like a "
    "disco ball at noon."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
