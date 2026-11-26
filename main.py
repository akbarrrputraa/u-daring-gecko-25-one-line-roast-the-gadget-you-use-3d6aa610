#!/usr/bin/env python3
"""One-line roast: the gadget you use every day.

Writes a single original roast line (<= 200 characters) to
/output/entry.txt for make.fun's "One-Line Roast: The Gadget You
Use Every Day" bounty. Stdlib only, no network, deterministic.
"""

import os

ROAST = (
    "My robot vacuum mapped my whole flat, yet still headbutts the "
    "same chair leg every morning \u2014 a goldfish with a floor plan."
)


def main() -> None:
    text = ROAST.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"roast is {len(text)} chars, must be 1-200")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
