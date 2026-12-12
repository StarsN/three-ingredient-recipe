#!/usr/bin/env python3
"""One line: a 3-ingredient home recipe that tastes expensive.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set, otherwise to /output/entry.txt, and
prints it to stdout. Standard library only, deterministic, no network.
"""

import os

LINE = (
    "Cabbage, butter, lemon: char wedges 4 min a side in a dry, "
    "ripping-hot pan till black-edged, baste in foaming brown butter, "
    "lemon over — a $28 steakhouse side."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
