#!/usr/bin/env python3
"""Write the Solana one-liner entry to /output/entry.txt.

The line pitches the Solana network itself (sub-second settlement and
fraction-of-a-cent fees) to someone who has never used it. Deterministic:
every run writes the same bytes.
"""

import os

LINE = (
    "Solana moves money in under a second for less than a penny "
    "\u2014 one chain for payments, apps and games, fast enough "
    "for real life."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line is {len(LINE)} chars, must be 1-200")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
