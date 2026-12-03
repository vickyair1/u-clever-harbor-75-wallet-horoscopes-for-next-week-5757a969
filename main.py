"""Wallet Horoscopes for Next Week — entry program.

Writes the entry text to /output/entry.txt, exactly as judged.
"""

import os
from pathlib import Path

ENTRY = 'Aquarius wallet: your coin pumps $212 while you shower, returns it before the towel. Lucky number: waterproof.'


def check_gate(text: str) -> None:
    """Fail loudly if the entry would miss the sealed gate."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry length {len(text)} outside 1..140")
    if len(text.split()) > 20:
        raise ValueError(f"entry word count {len(text.split())} over 20")
    if not text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one non-empty line")
    if not text.isascii():
        raise ValueError("entry must be ASCII so bytes equal characters")


def main() -> None:
    check_gate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
