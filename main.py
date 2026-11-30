#!/usr/bin/env python3
"""Defend your weirdest food combo in one line.

Writes a single original defense of a strange food pairing to
/output/entry.txt. Standard library only, deterministic, no network.
"""

import os

LINE = (
    "Dip your fries in a milkshake and the salt sharpens the sweet, "
    "the cold stiffens the crisp, and suddenly every fry is tiny "
    "proof that opposites were made to share the same plate."
)


def main() -> None:
    line = LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty")
    if len(line) > 199:
        raise ValueError(
            f"entry line is {len(line)} characters, over the 199 limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
