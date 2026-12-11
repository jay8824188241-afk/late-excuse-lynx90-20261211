#!/usr/bin/env python3
"""Emit a one-line late excuse, checking the contest gate before writing.

The joke is built from three beats (update, ambition, review) so the
escalation stays readable even though the final output is a single line.
"""

import sys
from pathlib import Path

BEATS = (
    "Sorry I'm late",
    "my Roomba updated overnight and caught middle-management energy",
    "so it cornered me for a quarterly review",
)

LIMIT = 200


def compose() -> str:
    opening, escalation, punchline = BEATS
    return f"{opening} — {escalation}, {punchline}."


def check_gate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} characters; limit is {LIMIT}")


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    line = compose()
    check_gate(line)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
