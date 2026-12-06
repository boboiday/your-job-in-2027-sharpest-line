#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one prediction about AI and proofreading to /output/entry.txt
and prints the same line to stdout. Standard library only.
"""

import os

ENTRY = "By 2027 the proofreader's job is deleting the em-dashes the AI added to prove a human wrote it."


def main():
    line = ENTRY.strip()
    if not 1 <= len(line) <= 140 or "\n" in line:
        raise ValueError("entry must be one line of 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
