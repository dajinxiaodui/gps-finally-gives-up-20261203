#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry.

Writes the one line a navigation device says out loud at the moment
it gives up on you, to /output/entry.txt (1-200 UTF-8 characters).
"""

import os

LINE = "Turn left in 400 feet. Or don't. From here on, I'm only narrating your mistakes."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
