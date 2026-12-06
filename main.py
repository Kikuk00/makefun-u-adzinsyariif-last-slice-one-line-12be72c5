#!/usr/bin/env python3
"""Last Slice, One Line.

One line, spoken by the last slice of pizza nobody took.
No third-party packages, no network, no randomness: the same
line comes out on every run.
"""

import os
from pathlib import Path

# The slice is not sad. It is the only witness left in the box,
# and a last slice gets the last word.
LINE = (
    "You ate my whole family and left me in the box for later "
    "\u2014 I'm the last slice, I get the last word: Dave took two."
)


def pick_output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR wins; then /output; then ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return Path(env_dir)
    if Path("/output").is_dir():
        return Path("/output")
    return Path.cwd() / "output"


def main() -> None:
    out_dir = pick_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
