"""The Funniest Lazy One-Liner: write it to /output/entry.txt.

The line: standing up to change the channel would burn the calories
budgeted for tomorrow's nap.
"""

import os

ENTRY = (
    "I'm not avoiding work; I'm in an energy-saving mode so deep that even my ambitions have agreed to load at a more convenient time."
)


def validate(text):
    """The gate: UTF-8 text of 1 to 200 characters, not only whitespace."""
    assert 1 <= len(text) <= 200, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
