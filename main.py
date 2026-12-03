#!/usr/bin/env python3
"""Write exactly one word to /output/entry.txt.

The word is "defenestration" — the act of throwing someone or something
out of a window. It is funny, strange, and powerful, and it stands alone:
the whole contest is choosing one word well, and this one paints a scene
in a single breath.

The entry must be exactly one word, so the word is validated before
anything is written.
"""

import os

WORD = "defenestration"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert isinstance(WORD, str) and WORD and not any(c.isspace() for c in WORD), (
        "entry must be a single word with no whitespace"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
