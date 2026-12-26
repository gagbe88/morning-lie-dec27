#!/usr/bin/env python3
"""make.fun entry: Just Checking One Thing, Then I Will Get Up.

Writes the one-sentence lie told every morning, phone in hand.
"""

import pathlib

ENTRY = (
    "I'll just check one thing before I get up, I tell myself, phone already warm "
    "in my hand, kettle still cold downstairs, and one email becomes the whole "
    "world's inbox, and the duvet wins, and it is somehow quarter past nine."
)


def main() -> None:
    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
