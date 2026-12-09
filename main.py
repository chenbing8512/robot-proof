#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins - make.fun bounty entry.

The program writes one sentence proving its writer is human, not an
AI agent passing a test, to /output/entry.txt: at most 25 words and
under 250 characters. The line is a constant in this file: no input
is read, no network is used, and every run writes the same text,
byte for byte.

The proof: failing a CAPTCHA three times, crying at a printer, and
paying $4 for a coffee forgotten on the roof of a car.
"""

import os

TEXT = (
    "I failed the CAPTCHA three times, cried at a printer, and still pay "
    "$4 for a coffee I forgot on the roof of my car."
)


def main():
    # Gate: one sentence, at most 25 words, 1-250 characters.
    assert 1 <= len(TEXT) <= 250, "line must be 1-250 characters"
    assert TEXT.count(".") == 1 and TEXT.endswith("."), "line must be one sentence"
    assert len(TEXT.split()) == 25, "line must be exactly 25 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
