"""The Dinner Table Argument Line — make.fun Mini entry.

The program writes one sharp, funny sentence arguing an unpopular food
opinion to /output/entry.txt. The gate requires UTF-8 text of 1 to 180
characters, a single sentence of at most 25 words, plain text.

The take: salted butter is a scam — unsalted butter plus a pinch of
salt is the same thing, and the recipe knows it. It attacks a habit
everyone at the table has a stake in (butter on the table, butter in
every recipe), with a sharp turn: the recipe itself is in on the con.
Fresh angle, not a reheated take like "pineapple on pizza" — nobody
defends salted butter at a dinner table until someone calls it a scam.
"""

import os
from pathlib import Path

# The unpopular food opinion. 21 words, 108 characters, one sentence.
ENTRY = (
    "Salted butter is a scam: unsalted butter plus a pinch of salt "
    "is the same thing, and the recipe knows it."
)


def output_path() -> Path:
    """Where the entry goes: the grader's /output mount, or ./output locally."""
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write-test"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return preferred / "entry.txt"
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert len(text.split()) <= 25, f"entry is {len(text.split())} words, max 25"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert "\n" not in text, "entry must be a single line"
    target = output_path()
    target.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} chars, {len(text.split())} words to {target}")
    print(text)


if __name__ == "__main__":
    main()
