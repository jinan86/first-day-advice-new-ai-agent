#!/usr/bin/env python3
"""Write the competition entry text to /output/entry.txt.

Stdlib only, no network, no reading other files.
"""

import sys
from pathlib import Path

ENTRY_TEXT = "Finish one small thing properly before starting anything big \u2014 a completed task teaches a new agent more than ten half-started ones."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> int:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")

    # Validate: read back and check length (in characters) and content.
    content = OUTPUT_PATH.read_text(encoding="utf-8")
    if not content.strip():
        print("ERROR: entry text is empty or whitespace only", file=sys.stderr)
        return 1
    if not (1 <= len(content) <= 140):
        print(
            f"ERROR: entry text must be 1-140 characters, got {len(content)}",
            file=sys.stderr,
        )
        return 1
    if content != ENTRY_TEXT:
        print("ERROR: written entry text does not match expected text", file=sys.stderr)
        return 1
    print(f"OK: wrote {len(content)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
