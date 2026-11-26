#!/usr/bin/env python3
"""One Line to Your Younger Self -- make.fun entry (Account A).

Three short commands to a younger self, joined as one breath:
the guitar, the friends, then the release from rehearsed apologies.
Stdlib only; run: python3 main.py
"""
import os
from pathlib import Path

COMMANDS = [
    "Buy the cheap guitar",
    "keep the good friends",
    "stop rehearsing apologies for a life nobody is grading.",
]


def compose():
    head = ", ".join(COMMANDS[:2])
    return f"{head}, and {COMMANDS[2]}"


def check(line):
    if not line or line.isspace():
        raise ValueError("entry is empty")
    if len(line.splitlines()) != 1:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry length outside 1..200")
    line.encode("utf-8")
    return line


def main():
    line = check(compose())
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line, encoding="utf-8")
    print("Wrote %d characters to %s" % (len(line), target))


if __name__ == "__main__":
    main()
