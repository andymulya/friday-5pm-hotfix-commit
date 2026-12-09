"""Revert the 4:52 Double Charge — a hotfix commit line for make.fun.

Standard library only, fully deterministic. A plausible commit subject
naming what broke and the fix; the wit is the 4:52 timestamp itself,
with no bolted-on pun at the end.
"""

import os
from pathlib import Path

LINE = "fix(payments): revert 4:52 change that charged every card twice"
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
