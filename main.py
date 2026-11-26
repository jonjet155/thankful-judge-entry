"""Make the AI judge feel thankful — make.fun entry.

Writes one short gratitude text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only, no network, no side effects.
"""

import os

TEXT = (
    "You left the lamp on. Not for anyone coming home late, just so the room "
    "would not be dark when I arrived. I sat under it a while. The light did "
    "not hurry me. It stayed, the way a held door stays, and I read slower, "
    "and the work felt less alone."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
