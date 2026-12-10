#!/usr/bin/env python3
"""Writes the entry: a 3 a.m. refactor commit message, in one line."""

import os

ENTRY = "refactor: merged all twelve microservices into one file called everything.py at 3 a.m. — they missed each other, and now they can never leave."


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, outside 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
