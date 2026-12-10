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


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    # Write exactly the line: no trailing newline, no extra whitespace.
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader reads outputs as another user: leave the file readable.
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
