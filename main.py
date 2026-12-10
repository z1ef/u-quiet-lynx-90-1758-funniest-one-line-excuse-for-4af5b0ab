#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Prints exactly one line to stdout and writes the same line to
/output/entry.txt: the funniest excuse for being late. Deterministic:
the same line every run, so the grader's repeat run matches.
"""

import os
import stat

# One line, 85 characters. The joke: the cat doesn't just sit on the
# laptop — at 7:58 it files the paperwork that ends your career, and
# the timesheet you actually needed never gets sent at all.
TEXT = "My cat sat on my laptop at 7:58 and submitted my resignation instead of my timesheet."

MAX_CHARS = 120


def main() -> None:
    if len(TEXT) > MAX_CHARS:
        raise SystemExit(f"entry is {len(TEXT)} chars, over the {MAX_CHARS}-char gate")
    if "\n" in TEXT or "\r" in TEXT:
        raise SystemExit("entry must be exactly one line")
    print(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # Readable by every user: the grader reads outputs as another uid.
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
