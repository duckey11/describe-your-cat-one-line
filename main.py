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
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
