#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes one line -- the funniest possible excuse for being late to work --
deterministically to /output/entry.txt.

The line (75 characters):

    The lift broke down between floors and the only other passenger was a mime.

Why this line: it reads exactly like something a person would say to a boss,
straight-faced, while stretching the truth as far as it will go. The laugh
lives in the words themselves -- a mime cannot speak, so nobody in the lift
could call for help -- with no setup and nothing after it to explain it. The
premise is one the rest of the field is unlikely to use: not the alarm, not
the traffic, not the dog, and not just "the lift broke down" either; the mime
is the twist that makes the breakdown funny. Nothing is bolted on to fill the
line: 75 characters, one breath, one joke.
"""

import os

LINE = "The lift broke down between floors and the only other passenger was a mime."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check: UTF-8 text, 1-159 characters, not only whitespace,
    # single line -- the competition's own gate, verified before writing.
    assert LINE == LINE.strip(), "line must not start or end with whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 159, "line must be 1-159 characters"
    encoded = LINE.encode("utf-8")
    assert encoded.decode("utf-8") == LINE, "line must be valid UTF-8"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Read back and verify: what the grader will read must be exactly LINE.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "written entry does not match the line"


if __name__ == "__main__":
    main()
