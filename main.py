#!/usr/bin/env python3
"""Write a one-line excuse for sleeping through an alarm."""

import os

EXCUSE = (
    "I didn't sleep through it — I heard it, held a vote, and the "
    "blanket won by a landslide, so democracy kept me in bed."
)

MAX_LINE_CHARS = 138


def validate(line: str) -> str:
    """Enforce the gate: exactly one non-empty line within the limit."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single non-empty line")
    if len(line) > MAX_LINE_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, limit is {MAX_LINE_CHARS}")
    return line


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(validate(EXCUSE) + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
