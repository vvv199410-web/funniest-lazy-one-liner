"""The Funniest Lazy One-Liner: write it to /output/entry.txt.

The line (Gemini round 2): three episodes of a Polish baking
show without subtitles, because the remote landed two inches
past my longest toe.
"""

import os

# Round 2: the two-inch gap is the whole tragedy; no rescue attempt.
ENTRY = (
    "I watched three episodes of a Polish baking show without subtitles because the remote landed two inches past my longest toe."
)


def validate(text):
    """The gate: UTF-8 text of 1 to 200 characters, not only whitespace."""
    assert 1 <= len(text) <= 200, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "longest toe" in text, "the punchline is the two-inch gap"


# Written exactly as validated; the effort stops there, fittingly.
def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
