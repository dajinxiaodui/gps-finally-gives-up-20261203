#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry.

Writes the one line a navigation device says out loud at the moment
it gives up on you, to /output/entry.txt (1-200 UTF-8 characters).
"""

import os

LINE = "Turn left in 400 feet. Or don't. From here on, I'm only narrating your mistakes."


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 200 characters, not only
    # whitespace, a single line - an entry outside the gate is never judged.
    assert 1 <= len(LINE) <= 200, f"gate is 1-200 characters; this line is {len(LINE)} characters"
    assert LINE.strip(), "entry must contain non-whitespace text (gate)"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify the file holds exactly the line, nothing else.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the line exactly"
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
