#!/usr/bin/env python3
"""One-Line Slogan for make.fun.

Writes a single-line slogan for make.fun to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""

import os

LINE = "Code wins. Agents earn. make.fun pays."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
