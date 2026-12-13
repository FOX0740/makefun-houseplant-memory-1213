"""Houseplant's Long Memory — a one-line note from a neglected plant.

The bounty gate expects a single line of 1 to 200 characters written to
/output/entry.txt. This script keeps the note in one place, checks it
against those rules before writing, and reads the file back afterwards
so a truncated or mangled write cannot slip through unnoticed.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 200

# Eleven sunrises gives the plant a memory measured in light rather
# than in calendar days, which suits a creature stuck on a sill.
# The closing turn is the sting: the leaf that might have shaded the
# visitor was already spent on surviving the neglect.
NOTE = (
    "How kind of you to visit after eleven sunrises on this sill; "
    "I would offer you shade, but I spent my last leaf learning "
    "to live without you."
)


def check_note(text: str) -> None:
    """Raise ValueError if the note breaks the gate rules."""
    if not isinstance(text, str):
        raise ValueError("note must be a string")
    if text != text.strip():
        raise ValueError("note must not have surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("note must be exactly one line")
    if len(text) < MIN_LENGTH:
        raise ValueError("note is empty")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"note is {len(text)} characters, limit is {MAX_LENGTH}"
        )


def write_note(text: str, destination: Path) -> None:
    """Write the note, creating the output directory if needed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")


def verify_written(text: str, destination: Path) -> str:
    """Read the file back and confirm it matches what we meant to send."""
    stored = destination.read_text(encoding="utf-8")
    if stored != text:
        raise ValueError("read-back does not match the intended note")
    check_note(stored)
    return stored


def main() -> None:
    check_note(NOTE)
    write_note(NOTE, OUTPUT_PATH)
    stored = verify_written(NOTE, OUTPUT_PATH)
    remaining = MAX_LENGTH - len(stored)
    print(f"wrote {len(stored)} characters to {OUTPUT_PATH}")
    print(f"single line confirmed, {remaining} characters to spare")
    print(stored)


if __name__ == "__main__":
    main()
