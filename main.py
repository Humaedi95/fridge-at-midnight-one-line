# SPDX-License-Identifier: MIT
"""One Line: The Fridge at Midnight.

Writes a single sentence to /output/entry.txt for the make.fun gate.
"""

import os

LINE = (
    "I opened the fridge at midnight and, finding only mustard, "
    "half a lemon, and leftover rice, briefly became the kind of "
    "chef whose confidence has never been tested by evidence."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def validate(text):
    """Check the gate rules: 1-280 chars, not only whitespace, one sentence."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence ending in a period")
    if any(mark in text[:-1] for mark in "!?"):
        raise ValueError("entry must contain exactly one sentence")
    return text


def main():
    entry = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
