"""restart-required-popup - a make.fun entry.

Running this program writes the entry text to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

# The honest popup says the quiet part: the restart is not for
# your security, it is scheduled at the exact moment of maximum
# unsaved work, and the countdown is a hostage negotiation.
# Forty tabs is the brief's own detail, so it stays; the form
# half-filled and the draft unsaved are the two losses everyone
# has actually suffered to this dialog.
# Written as the popup itself, first person, no narrator, so it
# reads like the thing on your screen right now.
LINE = 'Restart required to install updates: I can see your 40 unsaved tabs, the half-filled form and the draft you never saved, and I have chosen this moment anyway.'


MAX_CHARS = 199  # the competition gate: entry.txt must be 1..199 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry text violates the gate: must be 1..199 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
