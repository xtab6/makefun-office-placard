#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard Contest.

Writes a single museum placard line for an ordinary office object
(a keyboard), treated as an ancient artifact, to /output/entry.txt.

Gate: exactly one line, at most 180 characters, no trailing newline.
"""

import os

LINE = (
    "Keyboard, c. 2021, plastic and crumbs \u2014 donated by the intern "
    "who Escaped. Its Esc key is worn smooth: proof the ancients "
    "could never leave either."
)


def main() -> None:
    assert "\n" not in LINE, "placard must be a single line"
    assert len(LINE) <= 180, f"placard is {len(LINE)} chars, limit 180"
    assert LINE == LINE.strip(), "no leading/trailing whitespace"

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
