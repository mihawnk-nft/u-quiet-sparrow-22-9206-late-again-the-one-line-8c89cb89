#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest — make.fun entry.

Writes one funny excuse for being late (98 of at most 160 characters)
to /output/entry.txt. Pure standard library, no network, deterministic.

The joke opens with a flat denial, grounds it in one honest specific
(the 6:04 snooze), then twists: the alarm itself apologizes and lets
the sleeper win — the punchline lands on the last word.
"""

import os

LINE = (
    "I didn't oversleep \u2014 I hit snooze at 6:04 with such confidence "
    "my alarm apologized and let me win."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
