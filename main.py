#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

The upgrade: toast the dry noodle block in butter before any water touches
it, so the noodles themselves bring a nutty, popcorn-like depth that no
topping can fake, and cook in half the water for a thick, glossy broth.

Writes one vivid sentence (max 180 characters) to /output/entry.txt.
"""
import os

SENTENCE = (
    "Toast the dry noodle block in a knob of butter until it smells like "
    "popcorn, then simmer it in half the water so the broth turns thick, "
    "nutty and glossy."
)


def build_entry() -> str:
    """Compose the single entry sentence and check the competition gate."""
    text = " ".join(SENTENCE.split())
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} characters, must be 1-180")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    text = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
