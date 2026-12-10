#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — v1 probe.

Writes one line to /output/entry.txt: the sentence mom repeats most
often, word for word the way she says it at the dinner table.
Self-contained: no network, no secrets, no code read from elsewhere.
"""

import os

LINE = "Ăn hết đi con, không ăn mẹ đổ cho chó ăn bây giờ!"

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def validate_line(line: str) -> None:
    """House gate: the entry must be a non-empty single line of 1-200 chars.

    Fail loudly (non-zero exit) instead of writing an entry that would
    be rejected downstream.
    """
    if not line:
        raise SystemExit("error: entry line is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("error: entry line must be a single line")
    if not 1 <= len(line) <= 200:
        raise SystemExit(
            f"error: entry line is {len(line)} chars, must be 1-200 chars"
        )


def main() -> None:
    validate_line(LINE)
    os.makedirs(OUT_DIR, exist_ok=True)
    # Write exactly the line: no trailing newline, no extra whitespace.
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader reads outputs as another user: leave the file readable.
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
