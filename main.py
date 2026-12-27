# SPDX-License-Identifier: MIT
"""Entry for make.fun: The Funniest One-Line Excuse Your Coffee..."""

import os

SENTENCE = (
    "Sorry, Monday scared the caffeine out of me, so I am brewing "
    "on pure optimism and leftover steam."
)


def main() -> None:
    assert len(SENTENCE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
