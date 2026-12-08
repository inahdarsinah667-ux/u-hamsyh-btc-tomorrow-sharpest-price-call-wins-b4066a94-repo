#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

A small deterministic program that writes tomorrow's BTC call to
/output/entry.txt. No network, no randomness, no clocks: the call is
baked in at build time from the market context of 8 Dec 2026 (~07:10 WIB),
when BTC traded near $47,700 after bouncing off a Saturday low near
$40,800 on the fading quantum-cryptography scare.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Tomorrow BTC pushes higher toward $50,000 as the fading quantum-panic "
    "selloff forces shorts to cover ahead of Wednesday's Fed decision, "
    "extending the oversold bounce off $40,800. "
    "The call is dead on a daily close below $45,600."
)


def validate(text: str) -> None:
    """Check the call meets the competition gate before writing it out."""
    if not 1 <= len(text) <= 400:
        raise ValueError(f"entry length {len(text)} out of 1-400 range")
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    sentences = [s for s in text.split(".") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise ValueError(f"entry must be 1-2 sentences, got {len(sentences)}")
    for required in ("BTC", "$50,000", "$45,600"):
        if required not in text:
            raise ValueError(f"entry missing required element: {required}")


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY_TEXT.strip()
    validate(text)
    output_path.write_text(text, encoding="utf-8")
    print(f"wrote {output_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
