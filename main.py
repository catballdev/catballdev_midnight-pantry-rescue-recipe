"""Publish the make.fun entry: copy line.txt verbatim into the output directory.

The recipe card (line.txt) sits beside this script, so its path is anchored to
this file's own directory — never the caller's working directory, because the
grader may run main.py from anywhere. The card is written unchanged as
entry.txt inside MAKEFUN_OUTPUT_DIR (default /output), mode 0644.

Deterministic: the same line.txt always yields a byte-identical entry.txt.
"""

import os
from pathlib import Path

# The entry text lives next to this script, whatever the working directory is.
SOURCE = Path(__file__).resolve().parent / "line.txt"

# Single output file per the bounty spec.
DEST_NAME = "entry.txt"

# Bounty rule: every file left in the output directory must be world-readable.
FILE_MODE = 0o644


def output_dir() -> Path:
    """Where to publish: $MAKEFUN_OUTPUT_DIR, or the standard /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    card = SOURCE.read_text(encoding="utf-8")

    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)

    dest = out_dir / DEST_NAME
    dest.write_text(card, encoding="utf-8")
    dest.chmod(FILE_MODE)


if __name__ == "__main__":
    main()
