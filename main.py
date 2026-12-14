#!/usr/bin/env python3
"""Alarm Clock — one-line excuse in the alarm clock's own voice."""

import os

ENTRY = (
    "Let's be honest: you set six alarms you never meant to obey, "
    "I let you snooze nine times — we were both lying, I just did it in beeps."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
