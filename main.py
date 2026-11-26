#!/usr/bin/env python3
"""Writes the winning job title to /output/entry.txt.

Entry: one job title, 60 characters or fewer, for the
"Weirdest Job Title: Blind Judge Showdown" bounty.
"""
import os

ENTRY = "Professional Mourner for Retired Office Printers"


def main():
    # The gate requires 1-60 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 60, "entry must be 1-60 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
