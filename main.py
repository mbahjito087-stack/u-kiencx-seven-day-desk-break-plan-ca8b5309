#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — one short text, one routine a day.

The plan: seven 5-minute-or-less, no-equipment desk-break routines
for office workers — neck release, eye rest, posture reset, wrist
and hand care, a breathing reset, hip openers, then a full reset
that chains the week together. The program writes that single plan
line to /output/entry.txt. The gate: the entry must be UTF-8 text
of 1 to 1000 characters, not only white space, with no leading or
trailing whitespace, no consecutive double spaces, and no trailing
newline, so the file is byte for byte the plan itself.
"""

import argparse
import os
import sys

LINE = (
    "Seven Days, Seven Desk Resets. Mon: neck release \u2014 slow chin "
    "tucks x10, ear-to-shoulder holds 20s each side, shoulder rolls "
    "x10. Tue: eye rest \u2014 20-20-20 rule, palm your eyes 30s, slow "
    "blinks x10. Wed: posture reset \u2014 sit tall, squeeze shoulder "
    "blades 5s x10, seated spinal twist 30s each side. Thu: wrist and "
    "hand care \u2014 wrist circles x10 each way, finger spreads x10, "
    "prayer stretch 20s. Fri: breathing reset \u2014 box breathing "
    "4-4-4-4 x4 rounds, shoulders down on every exhale. Sat: hip "
    "opener \u2014 seated figure-four 30s each leg, ankle circles x10. "
    "Sun: full reset \u2014 chain Mon, Wed and Fri, 5 minutes, slow "
    "and pain-free. Each day 5 minutes or less, no equipment, stop "
    "if anything hurts."
)

DEFAULT_OUTPUT = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 1000

DAYS = ("Mon:", "Tue:", "Wed:", "Thu:", "Fri:", "Sat:", "Sun:")


def validate(text):
    """The gate only accepts 1-1000 characters of real text, one line.

    It also rejects leading or trailing whitespace and consecutive
    double spaces, so the entry is exactly one clean plan line. A
    complete plan must carry one routine for each of the seven days,
    a time limit, and a safety note.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "line must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("line must not be only white space")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "  " in text:
        raise ValueError("line must not contain consecutive double spaces")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    for day in DAYS:
        if day not in text:
            raise ValueError("plan must carry a routine for each day")
    if "5 minutes or less" not in text:
        raise ValueError("plan must state the 5-minute limit")
    if "stop if anything hurts" not in text:
        raise ValueError("plan must carry a safety note")
    if "no equipment" not in text:
        raise ValueError("plan must state that no equipment is needed")
    if not text.endswith("."):
        raise ValueError("plan line must end with a full stop")
    text.encode("utf-8")


def write_entry(text, path):
    """Write the plan byte for byte, no trailing newline added."""
    validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read back and prove the file is byte for byte the plan itself:
    # no trailing newline, no encoding surprise, deterministic every run.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry file does not match the line byte for byte")


def main(argv):
    parser = argparse.ArgumentParser(
        description="Write the desk-break plan to entry.txt."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=DEFAULT_OUTPUT,
        help="where to write the line (default: %(default)s)",
    )
    args = parser.parse_args(argv[1:])
    write_entry(LINE, args.path)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
