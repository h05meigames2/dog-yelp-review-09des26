# SPDX-License-Identifier: MIT
"""A Dog's One-Line Yelp Review — entry generator for make.fun.

Writes one line: a Yelp review of the vacuum, written by Biscuit,
a three-legged beagle and professional sock guard.
"""
import os

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 Biscuit here \u2014 three-legged beagle, "
    "professional sock guard. The vacuum roared, ate my sock, "
    "shared zero crumbs, scared the cat. Keeping it anyway: it terrifies the mailman."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
