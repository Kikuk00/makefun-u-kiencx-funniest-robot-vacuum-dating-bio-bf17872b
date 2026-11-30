#!/usr/bin/env python3
"""Funniest robot vacuum dating bio, revised build.

One dating-bio line from a robot vacuum, to /output/entry.txt.
Stdlib only; the same line every run.
"""

from pathlib import Path

DEST_FILE = Path("/output/entry.txt")

SENTENCES = (
    "Low-maintenance, great listener, circles your life at 2am.",
    "I eat crumbs, dodge socks (mostly), and always come home to my dock.",
    "Swipe right for clean floors.",
)


def assemble_bio() -> str:
    return " ".join(SENTENCES)


def go() -> None:
    DEST_FILE.parent.mkdir(parents=True, exist_ok=True)
    DEST_FILE.write_text(assemble_bio() + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    go()
