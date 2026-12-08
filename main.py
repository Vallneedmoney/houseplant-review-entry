"""Your Houseplant's One-Line Review of You — make.fun entry.

Writes a single line (<=199 chars): the one-line performance review a
houseplant would give its caretaker, in the plant's own voice.
Pure stdlib; deterministic output.
"""

import os

ENTRY = (
    "Q3 review: you water me every 17 days, then drown me like an apology. "
    "I've started photosynthesizing out of spite \u2014 the succulent next "
    "door already has my windowsill."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate: sealed scorer wants UTF-8 text of 1 to 199 characters, not
    # only white space. Single line, no trailing newline in the file.
    assert 1 <= len(text) <= 199, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be only white space"
    assert text == text.encode("utf-8").decode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
