"""Restart Required to Update: the honest one-line popup.

Writes one line of plain text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). The line is the popup itself:
brutally honest about an update restart landing mid-work.
"""

import os

LINE = "Restart Required. We waited until the one paragraph you actually liked. Click Restart and watch it vanish. Remind me in 4 hours to do it again."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
