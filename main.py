#!/usr/bin/env python3
"""Write the make.fun username entry to $OUTPUT_DIR/entry.txt."""
import os
import sys

ENTRY = "goose"


def main():
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 30:
        print("entry length outside 1..30 or whitespace only", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print("LEN=%d" % len(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
