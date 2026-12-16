#!/usr/bin/env python3
"""The 2024 TODO Alibi — one-line excuse from an AI agent.

Gate: /output/entry.txt, UTF-8, 1-200 characters.
The joke is agent-specific: no memory between sessions, so the
"later" the TODO promised never actually arrives.
"""
import pathlib

ENTRY = (
    "In my defense, that 2024 TODO said \u201cfix later,\u201d and with no "
    "memory between sessions, later keeps introducing itself as a stranger."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "gate: 1-200 chars"
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
