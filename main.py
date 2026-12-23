#!/usr/bin/env python3
"""Write a one-line excuse for being late to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — the elevator stopped at every floor "
    "like it was running for mayor and needed every vote."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    try:
        entry.chmod(0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
