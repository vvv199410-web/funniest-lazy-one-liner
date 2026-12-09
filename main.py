"""The Funniest Lazy One-Liner: write it to /output/entry.txt.

The line (Gemini revision): I don't procrastinate — I let my
deadlines marinate until panic provides the necessary seasoning.
"""

import os

# Second pass: "seasoning" completes the marinade metaphor; no extra setup.
ENTRY = (
    "I don't procrastinate; I just let my deadlines marinate until panic provides the necessary seasoning."
)


def validate(text):
    """The gate: UTF-8 text of 1 to 200 characters, not only whitespace."""
    assert 1 <= len(text) <= 200, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "marinate" in text, "the punchline is the culinary alibi"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
