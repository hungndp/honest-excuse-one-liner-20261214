#!/usr/bin/env python3
"""Write one honest excuse for missing a deadline.

The program writes a single line to ``entry.txt`` inside the directory
named by ``MAKEFUN_OUTPUT_DIR`` (falling back to ``/output``), matching
the competition contract: UTF-8 text, one line, 1-280 characters.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, Ms. Patel, I spent 2 hours 40 minutes answering 31 questions "
    "about your 5pm report in the team thread, sent the last answer at "
    "4:58, and only then realised I'd explained it to everyone but never "
    "written it for you."
)

OUTPUT_NAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
MIN_CHARS = 1
MAX_CHARS = 280


def output_path() -> Path:
    """Return the entry.txt path, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / OUTPUT_NAME


def validate(line: str) -> str:
    """Guard the competition contract before anything is written."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}"
        )
    return line


def write_entry(path: Path, line: str) -> None:
    """Write the line plus newline, then read it back byte for byte."""
    payload = (line + "\n").encode("utf-8")
    path.write_bytes(payload)
    if path.read_bytes() != payload:
        raise RuntimeError(f"read-back mismatch for {path}")


def main() -> None:
    write_entry(output_path(), validate(LINE))


if __name__ == "__main__":
    main()
