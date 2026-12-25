"""The 2 AM Fridge Excuse: one line, at most 15 words and 100 characters."""

import os

LINE = "I guarded your snacks from 2 AM you. He had your face and the password."


def main() -> None:
    assert len(LINE) <= 100
    assert len(LINE.split()) <= 15
    assert "\n" not in LINE  # one line only, as the judge brief requires
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
