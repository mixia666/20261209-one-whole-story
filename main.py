#!/usr/bin/env python3
"""Write one line that tells a whole story to /output/entry.txt.

A single sentence with a complete arc: a habit held for years, then
one morning when it quietly ends.
"""

import os

LINE = (
    "She kept his voicemails for three years, then deleted them "
    "the morning she realized she had stopped hoping he would call."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 240, f"line is {len(text)} chars, must be 1-240"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
