#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off — make.fun entry.

Writes one funny line, the text an alarm clock would send its owner
at 5 A.M., to /output/entry.txt. Deterministic: no network, no
randomness, no clock — the same line on every run.
"""

import os

LINE = (
    "Good morning. I have already told your calendar you are awake, "
    "so now one of us has to stop lying."
)


def validate_line(line: str) -> None:
    """Fail fast if the entry would break any of the bounty gates."""
    # Length is measured in characters, as the gate specifies.
    assert 1 <= len(line) <= 140, "gate: 1-140 characters"
    assert line.strip(), "gate: not only whitespace"
    # No padding: judges read the raw line, so leading/trailing
    # whitespace would count against the character budget.
    assert line == line.strip(), "gate: no leading/trailing whitespace"
    assert line.endswith("."), "gate: ends with a period"
    # Exactly one line, with no stray carriage returns or tabs that
    # could render differently across platforms.
    assert "\n" not in line, "gate: one line"
    assert "\r" not in line, "gate: no carriage return"
    assert "\t" not in line, "gate: no tab characters"
    assert "  " not in line, "gate: no double spaces"


def main() -> None:
    validate_line(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    # newline="\n" pins the line ending so the file is byte-identical
    # on every platform, not just on Linux.
    with open(
        os.path.join(out_dir, "entry.txt"),
        "w",
        encoding="utf-8",
        newline="\n",
    ) as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
