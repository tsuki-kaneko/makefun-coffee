# SPDX-License-Identifier: MIT
"""Entry for: The Funniest One-Line Excuse Your Coffee Machine Gave
for Being Slow on Monday (make.fun bounty
u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268).
"""

import os

ENTRY = "Sorry, I saw it was Monday and my beans filed for a mental-health day."


def main() -> None:
    assert len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
