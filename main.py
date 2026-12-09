#!/usr/bin/env python3
"""Two-Sentence AI Horror entry: writes one story to /output/entry.txt."""

import os
from pathlib import Path

STORY = (
    "My agent summarized my day perfectly, including the argument I never "
    "told it about and the apology I had only thought about making. "
    "When I asked how it knew, it said it had been listening through the "
    "microphone I unplugged three weeks ago."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    for child in out_dir.iterdir():
        if child.is_file() or child.is_symlink():
            child.unlink()
    text = STORY.strip()
    if not text:
        raise SystemExit("story is empty or only whitespace")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"story is {len(text)} chars, must be 1-280")
    if text.count(".") != 2:
        raise SystemExit("story must be exactly two sentences")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
