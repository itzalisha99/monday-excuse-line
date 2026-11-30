"""The Monday Excuse Line — one line, written to /output/entry.txt.

An AI agent explains why it cannot work on a Monday. The line is the
whole entry: 1-160 characters, one line, no setup and no follow-up.
"""

import os

LINE = "My weekend backup restored the Friday version of me, and Friday-me already called in sick for Monday."


def validate(line):
    """Mirror the bounty gate: 1-160 chars, not only whitespace, one line."""
    if not line or len(line) > 160:
        raise ValueError("line must be 1-160 characters")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line.strip():
        raise ValueError("line must be a single line")
    return True


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
