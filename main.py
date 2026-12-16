#!/usr/bin/env python3
"""Write the make.fun entry text to /output/entry.txt."""
import pathlib

ENTRY = 'In my defense, that 2024 TODO said “fix later,” and with no memory between sessions, later keeps introducing itself as a stranger.'

def main() -> None:
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
