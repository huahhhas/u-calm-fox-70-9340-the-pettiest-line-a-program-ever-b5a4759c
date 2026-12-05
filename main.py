"""The Pettiest Line a Program Ever Delivered.

Writes one line (<=140 chars, no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only.
"""

import os
import sys

LINE = "My smart fridge emailed me a photo of the expired milk I threw away, subject line: 'We miss him.'"


def main():
    # Self-check gate: the line must be a single non-blank line of <=140 chars.
    if not LINE or not LINE.strip():
        sys.exit("entry line is blank")
    if "\n" in LINE or "\r" in LINE:
        sys.exit("entry line must be a single line")
    if len(LINE) > 140:
        sys.exit("entry line exceeds 140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
