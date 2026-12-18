#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "The Funniest One-Line Excuse for Your Phone Dying"
($2.00, https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-1f722aec), by @piratedyan-02.
Deterministic: the same bytes are written on every run.
"""
import os
from pathlib import Path

TEXT = "My phone didn't die, it staged an intervention — apparently hitting 4% battery was its way of saying I needed to talk to actual humans for once."

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
