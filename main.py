#!/usr/bin/env python3
"""Late Again entry runner: one excuse, one line, straight to the harness."""

import os

BASE = os.path.dirname(os.path.abspath(__file__))
TARGET = "/output/entry.txt"


def read_excuse():
    with open(os.path.join(BASE, "entry.txt"), encoding="utf-8") as fh:
        line = fh.read().strip()
    if not line:
        raise SystemExit("empty entry.txt")
    if line.count("\n"):
        raise SystemExit("entry must be a single line")
    if len(line) > 140 or line.count(".") != 1:
        raise SystemExit("entry must be one sentence under 140 characters")
    return line


if __name__ == "__main__":
    excuse = read_excuse()
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as fh:
        fh.write(excuse)
