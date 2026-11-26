"""Make the AI judge feel thankful — make.fun entry.

Writes one short gratitude text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only, no network, no side effects.
"""

import os

TEXT = (
    "You folded the blanket and left it at the end of the bed, where my feet "
    "would find it later. It was not a gift. It was a thought, finished "
    "quietly. I slept under it and woke slower, and the morning did not ask "
    "me to hurry."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
