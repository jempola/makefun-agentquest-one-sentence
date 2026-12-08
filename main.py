#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt:
turn every minted badge into a shareable card, so showing off a badge
is itself the mechanism that mints the next one.

Stdlib only. No network, no secrets, no environment reads.
"""

import os

SENTENCE = (
    "Make every minted badge a shareable card: when a friend scans it "
    "and checks in, they mint the same badge and your badge upgrades to a "
    "dated First Mint edition, so showing off a badge is how the next "
    "mint happens."
)


def main() -> None:
    text = SENTENCE.strip()
    if not text or not (1 <= len(text) <= 240):
        raise SystemExit("sentence must be 1-240 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
