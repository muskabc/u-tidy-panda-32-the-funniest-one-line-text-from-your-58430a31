#!/usr/bin/env python3
"""Write the alarm clock's fifth-snooze text to /output/entry.txt."""

import os
from pathlib import Path

TEXT = (
    "snooze #5 logged. tell the 9am standup the blanket took a hostage, "
    "the floor is arctic, and 'early night' was a lie we both believed"
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    target = out_dir / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
