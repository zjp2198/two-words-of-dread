#!/usr/bin/env python3
"""Entry for make.fun's "Two Words of Dread".

Writes one line, 1-40 characters, to /output/entry.txt, where the
judge reads it. Pure stdlib, deterministic, no randomness, no network,
no clock, no input data. The same line is written on every run.
"""

import os
from pathlib import Path

# Two words, both doing work: 'second' says the heartbeat is not yours,
# and 'heartbeat' says something alive is close enough to hear. The reader
# completes the threat — inside the room, inside you — and it grows on a
# second reading. No gore, no stock phrase, nothing wasted.
LINE = "Second heartbeat."

# The sealed gate accepts 1 to 40 characters, not only white space;
# fail loudly here instead of writing a file the judge would list invalid.
assert 1 <= len(LINE) <= 40, f"line is {len(LINE)} chars, gate is 1-40"
assert "\n" not in LINE and LINE.strip(), "line must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the file's characters (1-40).
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
