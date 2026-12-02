"""Sell Sunscreen to a Vampire -- make.fun entry (Account A, overtheraa).

Writes one original line that sells sunscreen to a vampire to
/output/entry.txt. Python stdlib only. Deterministic: the entry is a
fixed literal.

The angle: the vampire's problem is not burning -- it is the ordinary
daytime life he has missed for four centuries. One dab of SPF 100
buys him back a table at brunch, in daylight, ordering the eggs he
has only ever smelled through a window. No coffin, no mirror, no
garlic: the sell is a morning he can finally sit down to.
"""

import os

# The entry: one line, one sentence, under 199 characters.
ENTRY = (
    "Four hundred years of takeout at midnight ends today: one dab of "
    "SPF 100 and you're at brunch, in daylight, ordering the eggs you "
    "only ever smelled through a window."
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def verify(text):
    """Enforce the gate from RULES.txt: 1-199 chars, non-blank, one line."""
    assert isinstance(text, str)
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text.strip(), "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, must be 1-{MAX_CHARS}"
    )
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be a single sentence"
    )
    return True


def main():
    verify(ENTRY)
    out_path = os.environ.get("OUTPUT_PATH", OUTPUT_PATH)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
