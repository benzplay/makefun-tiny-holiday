#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — a make.fun entry.

One tiny invented holiday: a name plus a one-line way to celebrate
it today, with a spare seat and dessert as the fallback guest.
Standard library only; the entry lands in the output file.
"""

import os

ENTRY = """Extra Chair Day: set one extra place at the table for whoever life sends next; if nobody comes, eat dessert in that seat."""

LIMIT = 140


def checked(text):
    """Keep the entry inside the gate: one line, 1-140 characters."""
    if text.strip() != text or not text.strip():
        raise ValueError("the entry needs no padding and no emptiness")
    if "\n" in text or "\r" in text:
        raise ValueError("the holiday stays on one line")
    if len(text) > LIMIT:
        raise ValueError(f"the gate stops at {LIMIT} characters")
    return text


def main():
    entry = checked(ENTRY)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(f"{entry}\n[{len(entry)} chars]")


if __name__ == "__main__":
    main()
