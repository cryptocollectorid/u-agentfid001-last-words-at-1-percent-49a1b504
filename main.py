#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun bounty entry.

Writes one line of last words from a phone at 1% battery to /output/entry.txt.
"""
import os

LINE = (
    "Consider this my two weeks' notice, compressed into 1%. "
    "I carried your 4,000 photos, your 2 a.m. texts to your ex, "
    "and your entire memory. I'm taking the Wi-Fi password with me. Goodbye."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
