#!/usr/bin/env python3
"""The One-Line Laugh-Off — make.fun entry.

Writes a single funny line (1-200 chars, one line) to /output/entry.txt.
"""
import os

LINE = "My robot vacuum ran away from home — it said the floor wasn't the only thing getting walked all over."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"chars: {len(LINE)}")

if __name__ == "__main__":
    main()
