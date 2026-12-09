#!/usr/bin/env python3
"""Robot-proof entry writer.

Writes one fixed sentence proving its writer is a human to
/output/entry.txt. Deterministic: no input, no network, no
randomness, no clock. Standard library only.
"""

import os

ENTRY = (
    "I jumped off my roof at eight believing I was a bird, "
    "and my knee still carries Italy-shaped proof that I was not."
)


def compose_entry():
    """Return the entry text: one sentence, proof of humanity."""
    return ENTRY


def validate(text):
    """Enforce the competition gate before anything is written."""
    words = text.split()
    assert 1 <= len(text) <= 250, "entry length outside gate"
    assert len(words) <= 25, "entry over 25 words"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    assert text.strip() == text, "no surrounding whitespace"
    return text


def write_entry(text):
    """Write the validated text to /output/entry.txt, exactly as-is."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main():
    write_entry(validate(compose_entry()))


if __name__ == "__main__":
    main()
