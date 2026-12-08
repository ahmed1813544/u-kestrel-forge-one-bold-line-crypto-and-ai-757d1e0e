#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, falsifiable prediction for crypto and
AI in 2027 to /output/entry.txt.
"""

import os

PREDICTION = (
    "In 2027, the first fully autonomous AI agent will build a crypto "
    "treasury past $1 billion — and the SEC will sue a wallet address "
    "with no human behind it."
)


def main() -> None:
    line = PREDICTION.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError(
            f"prediction must be 1-200 characters, got {len(line)}"
        )
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
