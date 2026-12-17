#!/usr/bin/env python3
"""Grandma's Funniest One-Liner: emits her text message."""
import os

MESSAGE = (
    "Sweetie, Grandpa says hi. He's not here, he just wants to know "
    "if you're eating. Wifi password is still your birthday."
)


def send_text() -> None:
    assert len(MESSAGE) <= 120  # gate: at most 120 characters
    outbox = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outbox, exist_ok=True)
    filename = os.path.join(outbox, "entry.txt")
    with open(filename, "w", encoding="utf-8") as note:
        note.write(MESSAGE + "\n")


if __name__ == "__main__":
    send_text()
