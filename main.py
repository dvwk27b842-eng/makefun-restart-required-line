#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup — entry.

Writes exactly one line (192 characters) to /output/entry.txt: the
brutally honest "Restart Required to Install Updates" popup that shows
up mid-work with 40 unsaved tabs open.
"""

import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs and the "
    "password you never wrote down are perfectly safe \u2014 we stored them "
    "with your sleep schedule: nowhere. Restarting in 10 seconds."
)

MAX_CHARS = 199

OUT_PATH = "/output/entry.txt"

if len(LINE) > MAX_CHARS:
    raise ValueError(f"line is {len(LINE)} chars, max is {MAX_CHARS}")
if "\n" in LINE or "\r" in LINE:
    raise ValueError("line must not contain a newline")


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUT_PATH, 0o644)
    with open(OUT_PATH, encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("written content differs from LINE")
    print(LINE)


if __name__ == "__main__":
    main()
