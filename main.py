#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one lazy one-liner to /output/entry.txt.
Python 3 standard library only.
"""

import os

LINE = (
    "I told my boss I'd work from home to focus, then spent the morning "
    "negotiating with my blanket, my couch, and my cat, and the blanket "
    "won by unanimous decision."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-200")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
