#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes a single release-note line (<=160 chars) for an everyday minor
life bug to /output/entry.txt.
"""

import os

ENTRY = (
    "v1.4.0 — BUG-882: fridge opened 00:00, 00:03, 00:07 expecting new "
    "stock; inventory unchanged (1 lemon, 3 olives, mystery jar). "
    "Reopening spawns no cheese."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-160 non-blank chars, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
