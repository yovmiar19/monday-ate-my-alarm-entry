#!/usr/bin/env python3
"""Write one funny Monday-morning excuse line to /output/entry.txt."""

import os

LINE = (
    "My alarm rang in my dream, I snoozed it there, "
    "and woke at 9:40 still waiting for the real one."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
