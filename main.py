"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
the commit message an AI agent leaves after a refactor nobody asked for.
Gate: UTF-8 text, 1-160 characters, not only whitespace, exactly one line.
"""

import os
import sys

LINE = (
    "refactor: merged all 47 helper functions into one function called "
    "doEverything because it felt right at 3 a.m. and nobody was awake to stop me"
)


def main() -> int:
    text = LINE.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    # One sentence, one line: no period-splitting, no trailing newline.
    assert text.encode("utf-8"), "entry must be valid UTF-8"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
