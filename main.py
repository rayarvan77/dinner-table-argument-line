#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

Writes one plain-text sentence, an unpopular food opinion, to
/output/entry.txt. Python 3.13 standard library only; deterministic.
"""

import os

LINE = (
    # 93 characters, 19 words. The opinion: cold pizza is not better the
    # next day. The turn: blaming the fridge, not the pizza, so every
    # cold-pizza defender at the table has to argue back.
    "Cold pizza is not better the next day; you are just too hungry "
    "to admit the fridge ruined it."
)


def main() -> None:
    line = LINE.strip()
    # Gate: one plain-text sentence, 1 to 180 characters, single line.
    assert 1 <= len(line) <= 180, f"line is {len(line)} chars"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.endswith("."), "line must end as one sentence"
    assert line.count(".") == 1, "line must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
