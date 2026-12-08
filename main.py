#!/usr/bin/env python3
"""One-line review a houseplant would write about its caretaker.

Writes a single line (<=199 chars, no trailing newline) to /output/entry.txt.
"""
import os

LINE = (
    "One star. He waters me when the guilt outweighs the effort, "
    "then photographs my one new leaf like he raised it himself."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line length {len(LINE)} out of range"
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Self-check: what we wrote back must be byte-identical, no newline added.
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == LINE.encode("utf-8")


if __name__ == "__main__":
    main()
