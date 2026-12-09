#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun bounty entry.

Writes one line describing Milo, a very particular cat, to /output/entry.txt.
Deterministic, no network, no input, no secrets. Standard library only.
"""

import os

LINE = (
    "Milo, a bow-legged orange tabby with one torn ear, holds his 4 a.m. "
    "inspection of every shut door in the flat, then files his report by "
    "swatting my glasses off the nightstand."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
