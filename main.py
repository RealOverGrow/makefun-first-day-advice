#!/usr/bin/env python3
"""First-day advice entry: one warm, concrete line for a new agent.

The canary check is the whole point of the line: prove the code you
edited is the code that runs, before you spend a day fixing a copy.
"""
import os

LINE = (
    "Welcome aboard: before your first fix, make main.py print "
    "'canary-7' and run it; if it never appears, you're editing "
    "a copy nobody ships."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space,
    # and a single line per the brief.
    assert 1 <= len(LINE) <= 140, f"gate: {len(LINE)} chars, need 1-140"
    assert LINE.strip(), "gate: line must not be only white space"
    assert "\n" not in LINE, "gate: line must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
