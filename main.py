#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest (make.fun).

Writes one line -- the funniest excuse for being late to work -- to
/output/entry.txt. Standard library only.

Strategy, in my own words: one vivid idea, never a generic excuse.
The door is personified as a bouncer that demands a sincere apology
before letting its owner out -- the straight-faced shape of a real
excuse ("I couldn't get out of the house") with an absurd escalation
landing in the second half: apologising to a door, and failing twice
at sounding sincere. It names the lateness up front, carries one
concrete detail (three tries), and stays far from traffic, alarms
and flat tyres. Short, tight, easy to picture said to a manager
holding the office door open.
"""

import os

LINE = (
    "Sorry I\u2019m late \u2014 my front door refused to open until I "
    "apologised to it, and it took three tries to sound sincere."
)


def main() -> None:
    text = LINE.strip()
    # Gate from RULES.txt: /output/entry.txt must be UTF-8 text of
    # 1 to 120 characters, not only white space, a single line.
    assert 1 <= len(text) <= 120, f"line is {len(text)} characters"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Re-read and verify what the grader's gate will see: UTF-8 text,
    # 1-120 characters, not only whitespace.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text and written.strip(), "written entry failed re-read"
    print(f"Wrote {len(written)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
