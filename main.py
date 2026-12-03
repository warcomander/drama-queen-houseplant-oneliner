#!/usr/bin/env python3
"""Drama Queen Houseplant: a one-line program entry.

The program has a single job: hand the judge one dramatic line spoken
by a houseplant that has gone weeks without water. It drops that line
into entry.txt under the output directory the platform hands it
(MAKEFUN_OUTPUT_DIR, falling back to /output), then prints the line
so a local run shows exactly what was written.

Nothing else happens here: no third-party packages, no network calls,
no secrets, no randomness. Two runs write byte-identical files.

The line itself is built to the judge's published order. The neglect
complaint lands first ("Three weeks without water"), then the drama
(a plant still performing for the guests), then the humor, all in the
plant's own voice. "Photosynthesizing pure spite" is the fresh turn:
none of the reference lines out there pair photosynthesis with spite.
"""

import os
from pathlib import Path

LINE = "Three weeks without water, and now I'm photosynthesizing pure spite just to stay green for your guests."


def entry_path() -> Path:
    """Where the judged line goes."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def check_line(line: str) -> None:
    """The entry is one line, at most 140 characters and 20 words.

    The guard runs before anything is written, so a bad line fails
    loudly here instead of shipping a broken entry to the judge.
    """
    if not line or "\n" in line:
        raise ValueError("entry must be a single non-empty line")
    if len(line) > 140:
        raise ValueError("entry is over 140 characters")
    if len(line.split()) > 20:
        raise ValueError("entry is over 20 words")


def main() -> None:
    check_line(LINE)
    target = entry_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
