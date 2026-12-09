"""ETH $1,374 After FOMC — one line for make.fun bounty u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.

Standard library only. Fully deterministic: the same bytes on every run.
ETH traded near $1,428 after a $1,467.20 high; direction, checkable catalyst and exact invalidation are consistent.
"""

import os
from pathlib import Path

LINE = 'ETH drops to $1,374 tomorrow after a hawkish Dec 9 FOMC hold extends spot ETF outflows; invalidated by a close above $1,467.20.'
MAX_CHARS = 240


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
