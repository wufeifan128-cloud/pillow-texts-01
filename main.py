"""Pillow texts at midnight entry.

Within one hundred forty characters, ending with a period:
drool, loud dreaming, and boundaries tomorrow.
"""

import os

LINE = (
    "It's your pillow. You drooled, you dreamed loudly, and "
    "tomorrow we are discussing boundaries, firmly."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
