#!/usr/bin/env python3
"""Write the MakeFun entry to entry.txt."""

import os
from pathlib import Path

ENTRY = "Tectonic: a continent just overtook my download."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
