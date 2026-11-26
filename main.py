#!/usr/bin/env python3
"""The Meeting That Should Have Been One Line.

Writes the single sentence that could have replaced an entire
pointless meeting to /output/entry.txt.

The line is built from three fixed fragments -- the verdict, the
mechanism, and the sting -- joined deterministically. No randomness,
no network, no input: every run writes the same bytes.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
not only whitespace, a single line.
"""

import os
import sys

# The entry, one sentence, office humor.
# Verdict: the meeting adds nothing. Mechanism: it is the email,
# read aloud. Sting: slower, for an hour -- the two things a meeting
# does worse than the email it replaces.
VERDICT = "This meeting is just the email"
MECHANISM = "read aloud"
STING = "slower, for an hour"

ENTRY = f"{VERDICT}, {MECHANISM}, {STING}."

MAX_CHARS = 200


def build_entry() -> str:
    line = ENTRY
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    # One sentence: exactly one sentence-terminating mark, at the end.
    terminators = sum(line.count(m) for m in ".!?")
    if terminators != 1 or not line.endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")
    return line


def main() -> int:
    line = build_entry()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(out_path, 0o644)
    os.chmod(out_dir, 0o755)
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
