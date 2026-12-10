"""Letter to Your Future Self: One Crypto Lesson.

Writes the entry letter to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only.
"""

import os
import sys

ENTRY = """Dear future me,

Remember the afternoon you sold half your bag to buy a laptop? The coin ran eight times higher in three months, and for a year you did the maths every time you opened it.

It cost you more than money. It taught you that a sale is not a verdict: you needed a tool to work, and the market owes no refund for using your own money.

Hold this: know which money is for living and which is for waiting. Never spend the waiting money in a hurry, or the living money in regret.

Yours,
me"""

MAX_CHARS = 500


def validate(text):
    """Reject empty text, control characters, or text over the RULES limit."""
    if not text or not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    for ch in text:
        if ord(ch) < 0x20 and ch not in ("\n", "\t"):
            raise ValueError("entry text contains a control character: U+%04X" % ord(ch))
    return True


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
