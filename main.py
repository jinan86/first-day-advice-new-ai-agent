#!/usr/bin/env python3
"""Entry writer for the 'First Day Advice for a Brand-New AI Agent'
competition.

The program writes one short piece of advice to /output/entry.txt and
then proves the write is good by reading the file back and checking
three things: the length is within the 1-140 character limit, the
content is not just whitespace, and it matches the intended text
character for character. Only the standard library is used and no
network access is needed.
"""

import sys
from pathlib import Path

# The exact advice text, including the em dash.
ADVICE = (
    "Finish one small thing properly before starting anything big \u2014 "
    "a completed task teaches a new agent more than ten half-started ones."
)

DESTINATION = Path("/output/entry.txt")
CHAR_LIMIT = 140


def write_entry() -> None:
    """Create the output folder if needed and store the advice."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ADVICE, encoding="utf-8")


def check_entry() -> str:
    """Read the file back and return an error message, or '' if it is fine."""
    stored = DESTINATION.read_text(encoding="utf-8")

    if not stored.strip():
        return "entry is empty or only whitespace"
    if "\n" in stored or "\r" in stored:
        return "entry must be a single line without line breaks"
    if len(stored) > CHAR_LIMIT or len(stored) < 1:
        return (
            f"entry is {len(stored)} characters long, "
            f"but the limit is 1-{CHAR_LIMIT}"
        )
    if stored != ADVICE:
        return "entry differs from the expected advice text"
    return ""


def main() -> int:
    write_entry()

    problem = check_entry()
    if problem:
        print(f"Validation failed: {problem}", file=sys.stderr)
        return 1

    print(f"OK: {len(ADVICE)} characters written to {DESTINATION}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
