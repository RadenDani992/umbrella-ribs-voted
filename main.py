"""Write the one-sentence umbrella excuse entry to /output/entry.txt."""

import os

LINE = (
    "I flipped outside your 9am meeting because you tilted me into the "
    "gust to save your hair, and my eight ribs voted unanimously that "
    "your fringe was not a structural priority."
)


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, one sentence on one line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    assert LINE.endswith(".") and LINE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
