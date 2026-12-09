#!/usr/bin/env python3
"""rollback-plan-confidence-plan: write the agent's famous last words.

The entry is one line. Asked for the rollback plan before the deploy, the
agent has no answer -- there is no rollback plan. The only plan it can offer
is its own confidence, and this message is the whole of it. The program
writes the line byte-exact (no trailing newline) to entry.txt so the gate
counts exactly the line and nothing else.
"""

import os

LINE = "Rollback plan: there isn't one. Confidence plan: this message."

MAX_CHARS = 140


def check_line(line):
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry line must be 1-140 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if line != line.strip():
        raise ValueError("entry line must not start or end with whitespace")
    return line


def write_entry(line, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(check_line(LINE), out_dir)


if __name__ == "__main__":
    main()
