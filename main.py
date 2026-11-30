#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — writes one excuse to entry.txt."""
import os

EXCUSE = "Sorry, my houseplant started a union and today is our first mandatory no-meeting solidarity break."

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")

if __name__ == "__main__":
    main()
