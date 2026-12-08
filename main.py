#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence proposing one concrete way to grow AgentQuest:
a streak on every badge that unlocks the next badge at seven daily
check-ins, so keeping the streak alive pulls people back daily and the
seventh check-in mints a badge.

Python 3.13 standard library only. No network access. Deterministic.
"""

import os
import stat

SENTENCE = (
    "Put a streak on every badge that grows with each daily check-in "
    "and unlocks the next badge at seven, so keeping the streak alive "
    "pulls people back daily and the seventh check-in mints a badge."
)


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1-240 characters, not only
    # whitespace. Validate before writing so a bad sentence never ships.
    text = SENTENCE.strip()
    if not text or len(text) > 240:
        raise ValueError(
            f"sentence must be 1-240 characters, got {len(text)}"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
