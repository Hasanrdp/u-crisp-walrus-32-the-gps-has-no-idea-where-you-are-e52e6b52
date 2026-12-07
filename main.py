#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt):
the GPS proudly announces arrival in a field. The program checks the
line against its pinned character count, byte count and SHA-256 before
writing, so a changed line can never slip through silently.
"""

import hashlib
import os
import sys

ENTRY = "You have reached your destination. It is a field. I have never been prouder of us."

EXPECTED_CHARS = 82
EXPECTED_BYTES = 82
EXPECTED_SHA256 = "7783b7849fa3833b1a50bd5c94348304cfdf8edad03886a01ebb6f323ffbe3d2"


def check(text):
    """Verify the line against the pinned values; raise on mismatch."""
    data = text.encode("utf-8")
    if len(text) != EXPECTED_CHARS:
        raise SystemExit(f"chars {len(text)} != {EXPECTED_CHARS}")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(f"bytes {len(data)} != {EXPECTED_BYTES}")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"sha256 {digest} != {EXPECTED_SHA256}")
    return data


def main():
    data = check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    print(f"chars: {len(ENTRY)}")
    print(f"bytes: {len(data)}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    print("OK: entry.txt written")


if __name__ == "__main__":
    main()
