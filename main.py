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
# Draft notes kept with the entry:
# - Written as the popup itself, first person, because the honest
#   version of this dialog would admit it can see your work.
# - Forty tabs comes from the brief, so it stays verbatim; the
#   half-filled form and the unsaved draft are the other two
#   losses everyone has actually taken from this exact dialog.
# - The list escalates from clutter to real loss, which mirrors
#   how the panic rises while the countdown ticks.
# - "I have chosen this moment anyway" is the confession: the
#   timing is not an accident, it is the product working as built.
# - No security lecture, no "for your protection" fig leaf; the
#   brief wants brutal honesty, so the popup drops the pretense.
# - 158 characters, inside the 199 gate, one plain-text line.
# - Timing note: the popup always arrives during the one task
#   that cannot be paused, which is why "anyway" ends the line.
# - The countdown is implied, not stated; stating it would waste
#   characters the confession needs more.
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
