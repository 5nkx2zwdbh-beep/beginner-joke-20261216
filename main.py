#!/usr/bin/env python3
"""A beginner's one-liner, hand-written 2026-12-16.
Light, friendly, one sentence."""
import os
from pathlib import Path

LINE = (
    "I told my houseplant I believed in it, and now it is the "
    "only one of us actually growing."
)


def main():
    assert "\n" not in LINE and 0 < len(LINE) < 200
    assert "houseplant" in LINE and "growing" in LINE
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
