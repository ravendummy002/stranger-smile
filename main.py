#!/usr/bin/env python3
"""Write one sentence that would make a complete stranger smile.

The sentence is stored as a single string and written verbatim to
/output/entry.txt, with no extra text, no newline and no trailing
whitespace. One sentence only, under the 280-character gate.
"""

import os

SENTENCE = (
    "You held the elevator for a stranger with both arms full of groceries "
    "and a coffee balanced on top, and somehow, for one small second, "
    "the whole building felt like it was rooting for you."
)


def main() -> None:
    # Gate check, before writing: one sentence, 1-280 characters.
    assert 1 <= len(SENTENCE) <= 280, "sentence must be 1-280 characters"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), "one sentence only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
