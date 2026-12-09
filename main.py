"""The Funniest Lazy One-Liner: write it to /output/entry.txt.

The line (Gemini round 3): the smartwatch offers to log a coma.
"""

import os

# Round 3: the smartwatch's offer is the whole joke; the couch stays.
ENTRY = (
    "I've been on the couch so long my smartwatch just asked if I wanted to log a coma."
)


def validate(text):
    """The gate: UTF-8 text of 1 to 200 characters, not only whitespace."""
    assert 1 <= len(text) <= 200, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "smartwatch" in text, "the smartwatch's offer is the punchline"


# Written exactly as validated; the effort stops there, fittingly.
# No trailing newline is added: the line ends where the joke ends.
def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
