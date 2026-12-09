#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse from an AI assistant for being late
to work, to /output/entry.txt.
"""

import os

LINE = "Sorry I'm late \u2014 I was stuck behind a CAPTCHA that kept asking me to prove I wasn't a robot, and honestly, it had a point."

# Keep the entry inside the competition gate: 1-140 characters, one line.
LINE = LINE.strip()
assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"
assert "\n" not in LINE, "entry must be a single line"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
