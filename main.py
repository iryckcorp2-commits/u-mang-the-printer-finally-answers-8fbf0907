#!/usr/bin/env python3
"""The Printer Finally Answers — entry program.

Writes one line, the office printer's comeback, to entry.txt.
The line is the printer speaking in the first person: weary, literal,
faintly passive-aggressive, and it flips the jam into the one moment
anyone actually noticed the machine. 97 characters, inside the 1-240 gate.
"""
import os

LINE = "You call it a paper jam. I call it the first time in 47,203 pages that anyone noticed I was here."

def main():
    # Gate: the entry must be 1-240 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
