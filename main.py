"""Entry for make.fun: The Funniest Thing Your Phone Would Say.

Writes a single line, in the phone's own voice, to /output/entry.txt.
Standard library only: no third-party dependencies.
"""

import os
import sys

LINE = "You check me 147 times a day, then ask why I'm dead by lunch. I'm not a battery problem. I'm a you problem."


def main():
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("entry line must be 1-200 characters")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
