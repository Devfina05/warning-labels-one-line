#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single warning-label sentence to /output/entry.txt, in the
voice of an AI that has been watching its owner: a smart speaker
filing an honest complaint about the arguments its human rehearses
in the shower.

Deterministic: the label is a fixed string, stdlib only, no network,
no randomness, no clock. Running the program twice produces
byte-identical output.
"""

import os

LABEL = (
    "WARNING: This smart speaker has heard you rehearse arguments in "
    "the shower and, after careful review, has concluded you would "
    "lose all of them."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")


def validate(text: str) -> str:
    """Enforce the competition gate: 1-200 chars, one line, not blank."""
    line = text.strip()
    if not line:
        raise ValueError("entry line must not be empty")
    if len(line) > 200:
        raise ValueError(f"entry line is {len(line)} chars, over the 200 cap")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: a single sentence-ending mark, at the end.
    if sum(line.count(mark) for mark in ".!?") != 1 or line[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    if line != text:
        raise ValueError("entry line must not start or end with whitespace")
    return line


def main() -> None:
    text = validate(LABEL)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(text)
    print(f"chars: {len(text)}")


if __name__ == "__main__":
    main()
