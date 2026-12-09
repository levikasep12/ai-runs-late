#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Machine-logic turn: an AI assistant does not oversleep or hit traffic.
It burns a finite token budget. Here it spends that budget on the
classic assistant loop -- answering "are you sure?" over and over --
until the budget is gone and the only remaining output is lateness
itself. The excuse is the assistant's own resource limit, not a
human stock excuse dressed up in robot words.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — I burned my token budget answering "
    "\"are you sure?\" three times; turns out I wasn't, and neither was my ETA."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
