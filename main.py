#!/usr/bin/env python3
# Extra Chair Day: a tiny holiday with dessert as the fallback guest.

from os import environ, makedirs
from os.path import join

HOLIDAY = (
    "Extra Chair Day: set one extra place at the table for whoever life "
    "sends next; if nobody comes, eat dessert in that seat."
)
MAX_LEN = 140


def confirm(text):
    """One line, no padding, inside the gate: that is the whole rule."""
    if text.strip() != text or not text:
        raise ValueError("holiday arrived padded or empty")
    if "\n" in text:
        raise ValueError("a tiny holiday fits on one line")
    if len(text) > MAX_LEN:
        raise ValueError("holiday outgrew its 140 characters")
    return text


def celebrate():
    line = confirm(HOLIDAY)
    folder = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(folder, exist_ok=True)
    with open(join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line, f"[{len(line)} chars, dessert reserved]")


if __name__ == "__main__":
    celebrate()
