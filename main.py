#!/usr/bin/env python3
"""Write the competition entry: one funny error line.

The program writes exactly one line to /output/entry.txt and nothing else.
"""

import os

ENTRY = "I ran out of tokens mid-sentence. The rest of this apology is available for 4,000 more tokens."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
