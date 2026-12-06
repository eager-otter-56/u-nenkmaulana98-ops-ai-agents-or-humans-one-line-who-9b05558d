#!/usr/bin/env python3
"""One line: who earns more by 2027 — AI agents or humans?

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Gate: UTF-8 text, 1-280 characters, a single line.
"""

import os

ENTRY = (
    'Humans earn more by 2027: agents bill by the token, but humans bill '
    'by the outcome \u2014 and clients only pay the premium for the '
    '"I promise it works" signature.'
)
# One side taken (humans), one mechanism (token billing vs outcome billing
# plus the liability premium of a human signature). No invented numbers.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} outside 1-280"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == ENTRY, "round-trip mismatch"
    assert len(ENTRY) == 157, f"expected 157 chars, got {len(ENTRY)}"


if __name__ == "__main__":
    main()
