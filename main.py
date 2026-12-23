#!/usr/bin/env python3
"""Write the MakeFun entry to entry.txt."""

import os
from pathlib import Path

ENTRY = "Geological: my download moves in eras, not seconds."


def validate(entry: str) -> None:
    word, sep, note = entry.partition(": ")
    assert sep and " " not in word, "entry must start with one word"
    assert len(note.rstrip(".").split()) <= 8, "note must be <= 8 words"
    assert len(entry) <= 180, "entry must be <= 180 chars"


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
