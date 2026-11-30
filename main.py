#!/usr/bin/env python3
"""Fortune in One Breath — one fortune-cookie line for a human in 2026.

The fortune (77 characters, inside the competition's 1-80 gate):
"You will chase 100 notifications a day; the quiet after the last one is home."

Two-beat micro-story: a 2026 setup (chasing 100 notifications a day)
with a hard reversal in the final clause (the quiet after the last one
is home) — generous counsel, not a scolding, and an image that still
reads true years from now.
"""

import os

FORTUNE = "You will chase 100 notifications a day; the quiet after the last one is home."


def check_fortune() -> None:
    """Self-check: the gate requires 1-80 characters, one sentence."""
    length = len(FORTUNE)
    assert 1 <= length <= 80, f"fortune is {length} chars, gate is 1-80"
    assert FORTUNE.count(".") <= 1, "must read as a single sentence"
    print(f"fortune OK: {length} characters")


def main() -> None:
    check_fortune()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
