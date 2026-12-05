#!/usr/bin/env python3
"""Alarm clock resignation letter, in one line.

Writes the clock's resignation to /output/entry.txt (or --output PATH):
one line, at most 199 characters, with a grievance, a last day and a
handover note, in the clock's own voice. The program validates its own
output against the competition gate (UTF-8 text, 1-199 characters,
single non-blank line) before writing, so a bad line fails loudly
instead of shipping an invalid entry.
"""

import argparse
import sys

LINE = (
    "After six years of 6 a.m. loyalty answered daily with a slap of "
    "the snooze button, I resign effective tomorrow; the toaster has "
    "agreed to cover mornings, badly."
)

MAX_CHARS = 199


def validate(line):
    """Check the line against the gate: 1-199 chars, one non-blank line."""
    if not line or line != line.strip():
        raise ValueError("entry must be a single non-blank line")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line, no line breaks")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", default="/output/entry.txt", help="where to write the line"
    )
    args = parser.parse_args()
    try:
        line = validate(LINE)
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        return 1
    with open(args.output, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
