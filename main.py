#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock.

Writes one line to /output/entry.txt, in the washing machine's own
first-person voice. Gate: one line of English, 160 characters or fewer,
no title, no quotation marks around the whole line, no explanation.
The joke: the machine treats the missing blue-striped sock as rent for
being overloaded with jeans every Sunday, collected by the spin cycle.
Standard library only.
"""

import os

LINE = (
    "I kept the blue-striped sock as rent: you overload me with jeans "
    "each Sunday, then act shocked when the spin cycle collects one "
    "small, damp payment."
)
MAX_CHARS = 160


def validate(line):
    """Fail loudly if the line breaks the competition gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be one non-empty line")
    if line.startswith(('"', "'")) and line.endswith(('"', "'")):
        raise ValueError("no quotation marks around the whole line")
    for required in ("I kept", "sock", "spin cycle"):
        if required not in line:
            raise ValueError(f"line must name {required!r}")


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
