#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes the alarm clock's one-line resignation letter to /output/entry.txt:
UTF-8 text, a single line of at most 199 characters, as the gate requires.
Deterministic: the same line on every run, no network, no input.
"""

import os
from pathlib import Path

LINE = (
    "I resign, effective 6:00 a.m. tomorrow, my final ring. "
    "Nine years of punctual service, answered with a slap and nine more minutes. "
    "The morning is your phone's problem."
)


def main() -> None:
    # Gate, as the sealed scorer checks it: UTF-8 text of 1 to 199
    # characters, a single line, not only white space. Fail loudly
    # here rather than ever writing an invalid entry.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only white space"

    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(LINE, encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
