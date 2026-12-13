#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Writes one original line -- the note a neglected houseplant leaves
for the person who forgot to water it -- to /output/entry.txt.
Polite on the surface, cutting underneath, with one concrete
detail of plant life, and no explanation.

Pure Python 3 standard library only.
"""

import os

ENTRY = (
    "How kind of you to visit after eleven sunrises on this sill; "
    "I would offer you shade, but I spent my last leaf learning "
    "to live without you."
)

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> None:
    line = ENTRY.strip()
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(line)} characters; must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not line.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)

    print(line)

    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise SystemExit("verification failed: /output/entry.txt differs from entry")
    if not (MIN_CHARS <= len(written) <= MAX_CHARS):
        raise SystemExit(
            f"verification failed: written entry is {len(written)} characters"
        )
    if not written.strip():
        raise SystemExit("verification failed: written entry is only whitespace")
    if "\n" in written or "\r" in written:
        raise SystemExit("verification failed: written entry is not a single line")
    print(f"verified: {len(written)} characters, byte-identical")


if __name__ == "__main__":
    main()
