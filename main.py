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


def main() -> None:
    assert 1 <= len(LINE) <= 140, "gate: 1-140 characters"
    assert LINE.strip(), "gate: not only whitespace"
    assert LINE.endswith("."), "gate: ends with a period"
    assert "\n" not in LINE, "gate: one line"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
