"""Microwave excuse entry for the make.fun bounty.

The joke: the appliance performed every visible ritual of cooking —
the turntable spun, the lamp lit up, the timer beeped right on cue —
yet the actual heating was never part of the deal. This script stores
that single excuse line and drops it into /output/entry.txt.
"""

from pathlib import Path

ENTRY = "The plate turned, the light glowed, the beep was on time — I just never agreed to heat the food."

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 280


def verify_entry(text: str) -> None:
    """Raise ValueError unless text fits the bounty gate.

    The gate wants exactly one line of text: non-blank, no embedded
    newlines, and between 1 and 280 characters long.
    """
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry has {len(text)} chars; allowed range is {MIN_CHARS}-{MAX_CHARS}"
        )


def main() -> None:
    verify_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")

    # Read the file back and check what actually landed on disk: it
    # must still pass the gate and be identical to the source line.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    verify_entry(written)
    if written != ENTRY:
        raise RuntimeError(
            f"output mismatch: wrote {ENTRY!r} but read back {written!r}"
        )


if __name__ == "__main__":
    main()
