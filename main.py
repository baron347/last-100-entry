"""What You'd Do With Your Last $100 — make.fun entry.

Writes a single line (1-280 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. No network, no input files, no randomness:
the output is identical on every run.
"""

import os
import sys

ENTRY = (
    "I'd buy a used bike, a good lock, and a helmet, then ride to every "
    "job interview in town \u2014 because the last $100 should buy the way "
    "to the next paycheck, not just a meal."
)


def check_entry(text):
    """Self-check gate: the sealed scorer's validity rule, applied locally.

    The gate is strict on purpose: the scorer gives Valid 1 only to UTF-8
    text of 1 to 280 characters that is not only white space, so the entry
    is rejected here first if it ever drifts outside those bounds.
    """
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (1 <= len(text) <= 280):
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # must be valid UTF-8 text
    return True


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 2
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
