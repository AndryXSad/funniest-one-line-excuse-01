"""Funniest one-line excuse for being late.

Writes exactly one line (max 120 characters) to /output/entry.txt.
Design: subvert the generic template in the first three words
("Traffic was fine"), then give a dry, specific, human reason --
rehearsing the very apology being delivered -- so the excuse is
about making the excuse. Original, human, surprising.
"""

import os

EXCUSE = "Traffic was fine \u2014 I spent twenty minutes in the shower rehearsing this exact apology."


def main() -> None:
    # The gate allows 1-120 characters of UTF-8 text on a single line;
    # refuse to write anything that would fail it instead of guessing.
    line = EXCUSE.strip()
    assert "\n" not in line and 1 <= len(line) <= 120, "excuse fails the gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
