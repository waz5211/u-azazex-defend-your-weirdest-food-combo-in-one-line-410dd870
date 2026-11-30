#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single line defending a weird food combination to
/output/entry.txt and prints it to stdout. Deterministic,
self-contained, no network, no reading of git history.

The line is judged on its defense, persuasion, wit and originality.
"""

import os

LINE = (
    "Soy sauce on vanilla ice cream: the salt and umami pull the vanilla "
    "toward salted caramel, and the cold makes the dare taste deliberate "
    "instead of deranged."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
