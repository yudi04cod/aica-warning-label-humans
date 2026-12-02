#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans -- make.fun entry.

Writes one warning label for the box of a human being to
/output/entry.txt: a single line of plain text, 21 words and 117
characters, well inside the 25-word cap and the 1-180 character gate.
Deterministic: no randomness, no network, no input beyond this file,
so every run produces byte-identical output.
"""

import os

ENTRY = (
    "WARNING: This human runs on sleep it never gets, opinions it never "
    "asked for, and snacks it definitely does not need."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
