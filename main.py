#!/usr/bin/env python3
"""Last Cookie Excuse — one-line entry for make.fun."""

import os

TEXT = "Grandma said to share it with someone I love, so I took her advice very personally."


def main() -> None:
    # Gate: one line of 1-120 characters.
    assert 1 <= len(TEXT) <= 120 and "\n" not in TEXT
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
