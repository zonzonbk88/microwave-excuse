"""Entry for make.fun "The Microwave's Best Excuse".

Writes the one line the microwave says when the food comes out cold
but the plate has been turning the whole time, to /output/entry.txt.
"""

import os

LINE = "The plate turned, the light glowed, the beep was on time \u2014 I just never agreed to heat the food."


def main() -> None:
    # Enforce the bounty gate ourselves: 1-280 chars, one line, not blank.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, gate is 1-280"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
