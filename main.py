#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty
"The 3 AM Refactor Commit Message in One Line" to /output/entry.txt.

The entry must be a single non-empty line of 1 to 160 characters.
The program validates the text before writing anything and exits
non-zero on failure, so a bad entry can never produce a stale or
invalid output file.

The entry for this bounty is 142 characters long. Validation also
rejects leading or trailing whitespace, since a one-line commit
message must not start or end with a space.
"""

import os
import sys

# Bounty limits for a one-line entry.
MIN_LENGTH = 1
MAX_LENGTH = 160

ENTRY = (
    "refactor(auth): split session.js into 4 files; "
    "3 are empty, the 4th is session.js again. "
    "tests green. don't ask me why I moved getUser() twice"
)

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> str:
    """Check the entry is a single non-empty line within the length limits.

    Returns the entry unchanged on success, raises ValueError otherwise.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, "
            f"must be {MIN_LENGTH}-{MAX_LENGTH}"
        )
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated entry as one line, creating the output dir."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


def main() -> int:
    try:
        entry = validate_entry(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    write_entry(entry)
    print(f"wrote {len(entry)}-character entry to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
