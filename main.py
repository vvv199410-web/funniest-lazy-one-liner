import os

ENTRY = (
    "I'm not avoiding work; I'm in an energy-saving mode so deep that even my ambitions have agreed to load at a more convenient time."
)


def main():
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
