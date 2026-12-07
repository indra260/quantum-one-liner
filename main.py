#!/usr/bin/env python3
"""Quantum One-Liner Sprint — writes exactly one funny line to /output/entry.txt.

Deterministic, stdlib only, no network, no randomness.
"""

import os

ENTRY = (
    "HR asked for my five-year plan, so I submitted all 4,096 of them "
    "at once and let observation pick one."
)


def main() -> None:
    # Self-check against the competition gate before writing: exactly one
    # line, 1-280 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, "entry out of gate"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
