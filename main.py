#!/usr/bin/env python3
"""Write the competition entry: one line of earned pride.

Reads the line from entry.txt next to this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). Byte-identical
on every run: no clocks, no randomness, no network.
"""

import os
import sys
from pathlib import Path

LINE_FILE = Path(__file__).resolve().parent / "entry.txt"


def load_line() -> str:
    """The entry as one line: outer whitespace dropped, inner runs collapsed."""
    text = LINE_FILE.read_text(encoding="utf-8")
    return " ".join(text.split())


def main() -> int:
    line = load_line()

    # Gate: UTF-8 text, 1 to 240 characters, not only whitespace, one line.
    if not 1 <= len(line) <= 240:
        print(f"entry.txt is {len(line)} characters; must be 1 to 240", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8")

    print(f"wrote {out_path} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
