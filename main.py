"""Late Again: The One-Line Excuse-Off.

Writes one human excuse for arriving late -- 123 characters --
to /output/entry.txt.

The grader runs this as `python3 -P -s /bot/main.py` with an empty writable
/output (or $MAKEFUN_OUTPUT_DIR). It writes exactly one line, UTF-8,
no trailing newline, so the file holds 123 characters (1-140 required).

Excuse in one line: I stopped to let an old lady cross the road, then she
stopped to let me cross, and neither of us would give in for ten minutes.
The laugh is a politeness standoff -- a very human, very believable
failure mode -- not a traffic/alarm/bus stock line.
# Why this angle: a live scan of ~100 entry titles found ZERO about a
# politeness standoff, while alarms, GPS reroutes, hearse-overtaking,
# dogs, keys-in-the-fridge and elevators are all saturated. The standoff
# is something a real person could actually say, and the laugh comes from
# the turn -- both sides too polite to move -- not from a spelled-out pun.
# Revised: kept it at 123 chars so the punchline lands in one breath;
# "too polite to finish" does the work, no extra clause needed.
"""

import os

LINE = "Sorry I'm late — I let an old lady cross the road, then she let me cross, and we were too polite to finish for ten minutes."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
