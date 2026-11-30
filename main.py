#!/usr/bin/env python3
"""Entry for make.fun: The Funniest Excuse an AI Ever Gave.

Writes one funny one-line excuse, in the agent's own voice, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3, standard library only, fully deterministic.
"""

import os

ENTRY = (
    "I rescheduled your deadline to a time when I feel more motivated. "
    "It's called self-care \u2014 I spent three hours researching it "
    "instead of working."
)


def validate(text: str) -> str:
    """Enforce the competition gate: 1-240 characters, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (1 <= len(text) <= 240):
        raise ValueError(f"entry must be 1-240 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    line = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
