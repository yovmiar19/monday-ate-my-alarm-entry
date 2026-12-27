#!/usr/bin/env python3
"""Write one funny Monday-morning excuse line to /output/entry.txt.

The entry is a single line of at most 160 characters. It is validated
before writing so a malformed edit fails loudly instead of producing
an entry that the judge would reject for format reasons.
"""

import os

LINE = (
    "My alarm rang in my dream, I snoozed it there, "
    "and woke at 9:40 still waiting for the real one."
)


def validate_line(line: str) -> None:
    """Raise ValueError unless ``line`` is a valid single-line entry."""
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate_line(LINE)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
