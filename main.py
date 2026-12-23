"""One-line excuse from an elevator stopped between floors."""

import os

LINE = (
    "I stopped between 7 and 8 because the man who jabs my Close Door "
    "button like it owes him money finally had nowhere to hurry to."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
