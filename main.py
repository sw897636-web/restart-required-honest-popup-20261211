"""make.fun entry: Restart Required to Update — The Honest One-Line Popup.

Writes a single brutally honest "Restart Required to Install Updates"
popup line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: a system popup that interrupts you mid-work, names the unsaved
work that is about to die, gives you a 60-second countdown, and admits
there was never a snooze button in the first place.
"""

import os

ENTRY = (
    "Restart Required: your unsaved thesis, due at midnight, will be "
    "deleted in 60 seconds. There is no 'Remind me later'. There never was."
)


def main() -> None:
    # Gate: the entry must be 1-199 non-whitespace characters, or it
    # scores Valid=0 and never reaches the judge. Fail loudly here
    # instead of shipping a dead entry.
    assert 1 <= len(ENTRY.strip()) <= 199, (
        f"entry is {len(ENTRY.strip())} chars, must be 1-199"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
