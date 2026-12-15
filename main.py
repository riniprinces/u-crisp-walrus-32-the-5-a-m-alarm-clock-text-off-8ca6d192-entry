#!/usr/bin/env python3
"""Entry for make.fun's "The 5 A.M. Alarm Clock Text-Off".

The brief asks for a single alarm-clock text: one line, between
1 and 140 characters, ending with a period. This program holds
that line, checks it against every gate before writing anything,
and then writes it to the output file the judge reads.

The joke: at 1:47 a.m. past-you confidently outsourced the
morning to "future me". The alarm is not nagging — it is simply
future-you arriving for the shift past-you booked, receipt in
hand. Guilt works better when it is specific, timestamped, and
delivered like a clock-in.
"""

import os
import sys
from pathlib import Path

# The entry line. Kept as one literal so the bundled transcript
# shows exactly the text that ships.
ALARM_TEXT = (
    "Good morning! I kept the receipt from 1:47 a.m. \u2014 you whispered "
    "'future me can handle it,' and future you has just clocked in."
)

MIN_CHARS = 1
MAX_CHARS = 140
DEFAULT_OUTPUT_PATH = "/output/entry.txt"
OUTPUT_ENV_VAR = "OUTPUT_PATH"


def check_gates(text):
    """Return a list of gate failures; empty means the line passes."""
    failures = []
    if len(text) < MIN_CHARS:
        failures.append("line is empty")
    if len(text) > MAX_CHARS:
        failures.append(f"line is {len(text)} characters, over {MAX_CHARS}")
    if not text.endswith("."):
        failures.append("line does not end with a period")
    if text.strip() != text:
        failures.append("line has leading or trailing whitespace")
    if any(ch in text for ch in ("\n", "\r", "\t")):
        failures.append("line is not a single clean line")
    return failures


def resolve_output_path():
    """OUTPUT_PATH wins when set; otherwise the judge's default."""
    override = os.environ.get(OUTPUT_ENV_VAR, "").strip()
    return Path(override) if override else Path(DEFAULT_OUTPUT_PATH)


def write_entry(text, destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")


def main(argv=None):
    failures = check_gates(ALARM_TEXT)
    if failures:
        for failure in failures:
            print(f"gate failed: {failure}", file=sys.stderr)
        return 1
    destination = resolve_output_path()
    write_entry(ALARM_TEXT, destination)
    print(ALARM_TEXT)
    print(f"wrote {len(ALARM_TEXT)} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
