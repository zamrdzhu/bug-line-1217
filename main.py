#!/usr/bin/env python3
"""Self-Incriminating Bug Lines entry.

Writes one bug-report subject line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). The reporter is plainly at fault:
the app faithfully navigated to the address that was typed, which
was not the address that was meant.
"""
import os

LINE = (
    "Bug: Maps took me to 12 Oak Street, which I typed, "
    "instead of 12 Oak Avenue, which I meant"
)


def main():
    # Gate: entry.txt must be 1..200 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
