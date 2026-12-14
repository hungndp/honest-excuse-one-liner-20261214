"""The Honest Excuse — one line for make.fun.

Writes a single honest excuse to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, Ms. Patel, it's late because I answered 43 emails, renamed "
    "12 files I'd already named and watered a plant that wasn't mine "
    "twice, then opened your 5pm report at 4:52 and found page one "
    "still blank."
)


def validate(line: str) -> str:
    """Enforce the gate: one line, 1-280 characters, not only whitespace."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 280, f"entry must be 1-280 chars, got {len(line)}"
    assert line.strip(), "entry must not be only whitespace"
    line.encode("utf-8")
    return line


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def write_entry() -> Path:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(validate(LINE) + "\n", encoding="utf-8")
    return path


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {len(LINE)} chars to {written}")
