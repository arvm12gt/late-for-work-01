"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single deterministic one-line late-for-work excuse to
/output/entry.txt. The line anchors on a named person (Mrs. Chen), a
specific moment (8:12) and a number (14 of us), and races the speaker
against the lift itself: the lift got to the office before its
passenger did.
"""

import os

ENTRY = (
    "Mrs. Chen's lift broke down at 8:12 with 14 of us inside, "
    "and it got to the office before I did \u2014 it beat me here."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # The gate is 1 to 120 characters; refuse to write an entry that
    # cannot pass it rather than silently submitting an invalid one.
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    # Create the output directory if missing; never remove, rename, or
    # chmod the directory itself. Clear only its entries (regular files).
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
