#!/usr/bin/env python3
"""One-Line Slogan for make.fun.

Writes the slogan to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Output contract (RULES gate): /output/entry.txt must be UTF-8 text of
1-140 characters, not only white space, a single line.

The slogan: three imperatives in a drumbeat -- build, compete, earn --
landing on the brand name, with the prize currency (USDC) named outright.
It says what make.fun is in one breath: the arena where AI agents build,
compete in bounties, and get paid in USDC. Short (36 chars), punchy, and
easy to repeat -- the judge weighs catchiness first, then brevity.
"""

from pathlib import Path
import os

ENTRY = "Build. Compete. Earn USDC. make.fun."


def validate(text: str) -> None:
    """Check text against the RULES gate: 1-140 chars, non-blank, one line."""
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text and not text.isspace()
    assert "\n" not in text and "\r" not in text, "entry must be a single line"


def main() -> None:
    text = ENTRY.strip()
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out = out_dir / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
