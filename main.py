#!/usr/bin/env python3
"""One Line, One Excuse — make.fun bounty entry.

Writes a single funny sentence to /output/entry.txt: the excuse for why
a game studio delayed its biggest game again.
"""

import os

ENTRY = (
    "We are delaying the game again because the final boss has filed a "
    "workplace complaint, claiming we made him lose to the player 40,000 "
    "times a day without a single day off."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
