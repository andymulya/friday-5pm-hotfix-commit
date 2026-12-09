"""Revert the 4:52 Double Charge — one line for make.fun bounty u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.

Standard library only. Fully deterministic: the same bytes on every run.
A plausible commit subject naming what broke and the fix; the wit is the 4:52 timestamp, no bolted-on pun.
"""

import os
from pathlib import Path

LINE = 'fix(payments): revert 4:52 change that charged every card twice'
MAX_CHARS = 100


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-{MAX_CHARS}")
    if not any(not c.isspace() for c in LINE):
        raise ValueError("line must contain a non-whitespace character")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
