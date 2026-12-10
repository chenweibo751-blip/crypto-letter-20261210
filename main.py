#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake."""
import os
from pathlib import Path

LETTER = """Dear June,

I saw your 2:14 a.m. text — “I sold. Don't say I told you so” — and I won't. I know that bathroom-tile feeling: toothbrush in your mouth, chart refreshing, stomach dropping faster than the price.

You aren't careless. You bought in a rush, with money that already had a job, so every dip felt like danger. My one lesson, learned the same way: only use money that can sit quietly while you sleep. If a trade needs you awake at 2 a.m., it's too big.

Tonight, bury the app in a folder and eat something warm. Saturday, come over for noodles. We'll write down what happened and choose the next small step together. You're still June. This was a bad night, not your name.

— Alex
"""


def main() -> None:
    text = LETTER.strip() + "\n"
    assert 1 <= len(text.strip()) <= 700, len(text.strip())
    assert text.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(text, encoding="utf-8")
    os.chmod(out, 0o644)
    # Re-read and verify exactly what the gate will see.
    written = out.read_text(encoding="utf-8")
    assert written == text
    assert 1 <= len(written.strip()) <= 700
    print(f"wrote {out} ({len(written.strip())} chars)")


if __name__ == "__main__":
    main()
