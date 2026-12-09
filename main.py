#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes one funny line, in a phone's own voice, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it. The gate needs
1-200 characters, one line, UTF-8.

The joke has one clear idea: a phone that keeps getting dropped yet
keeps unlocking for its owner, and finally names the relationship
for what it is.
"""

import os

LINE = (
    "You dropped me face-down on concrete again, and I still unlocked "
    "for you. I am in an abusive relationship."
)


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
