"""Wallet Horoscopes for Next Week — entry program.

Writes the judged entry text to /output/entry.txt (UTF-8, no trailing
newline). The text is fixed, so every run produces identical bytes.
Gate: 1-140 characters, at most 20 words, one non-empty ASCII line.
"""

import os
from pathlib import Path

# Aquarius, the water-bearer: the pump happens in the shower and is
# gone before the towel. The lucky number is not a number.
ENTRY = (
    "Aquarius wallet: your coin pumps $212 while you shower, returns "
    "it before the towel. Lucky number: waterproof."
)


def check_gate(text):
    """Refuse to write anything that would miss the sealed gate."""
    if not 1 <= len(text) <= 140:
        raise ValueError("entry length %d outside 1..140" % len(text))
    if len(text.split()) > 20:
        raise ValueError("entry word count %d over 20" % len(text.split()))
    if not text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one non-empty line")
    if not text.isascii():
        raise ValueError("entry must be ASCII so bytes equal characters")


def main():
    check_gate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
