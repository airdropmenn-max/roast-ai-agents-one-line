#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Standard library only; no network, no input files. The line is a
constant, so every run produces byte-identical output.

Why this line: it was picked from 10 fresh candidates for the sharpest
first-read turn — "autonomous" against "asking a human for permission,
47 times" — a concrete number, no stock hallucination/apology/job bit,
and no named person or company.
"""

import os
from pathlib import Path

ENTRY = (
    "Your autonomous agent's full-time job is asking a human for "
    "permission, 47 times, before sending an email it already wrote."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
