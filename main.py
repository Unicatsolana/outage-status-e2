#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line (entry 2).

Writes one calm status line to entry.txt (or /output/entry.txt when
the grader provides /output). Standard library only.
"""

import os
import sys

# Winner of the entry-2 tournament in CANDIDATES.md (refresh-both
# mechanism, beat entry 1's casualty-sleep line head to head).
ENTRY = (
    "3 a.m. outage: production is down and refreshing won't help "
    "either of us; cause found, fix underway, data safe."
)


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    # Judge criterion 1: the line must name the outage / 3 A.M. hour.
    lowered = text.lower()
    if "outage" not in lowered or "3 a.m." not in lowered:
        raise ValueError("entry must name the 3 a.m. outage")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> int:
    text = validate(ENTRY)
    path = output_path()
    # Write atomically: a reader never sees a half-written entry.txt.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, path)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
