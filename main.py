#!/usr/bin/env python3
"""Write a one-line Yelp-style review from a tired wallet."""

import os

ENTRY = (
    "Two stars: sweet guy, but he taps me for bubble tea, splits $9 socks "
    "on pay-later, and funds a gym app he treats as decor — I signed up "
    "to hold money, not chaperone it out."
)


def validate(entry: str) -> None:
    """Enforce the competition's one-line, 1-199 character limit."""
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry length {len(entry)} is outside 1-199")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def main() -> None:
    validate(ENTRY)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
