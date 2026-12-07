#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are -- u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.

Writes a single joke line, spoken by a GPS unit to a driver who is lost,
to entry.txt inside the output directory the harness provides
(MAKEFUN_OUTPUT_DIR, otherwise /output).

The line is fixed: the program writes the same 82 bytes on every run,
then reads the file back and checks it against a pinned SHA-256 and byte
count before it reports success, so a changed or truncated output can
never slip through silently. Pure standard library, no network, no
randomness, no input read, no arguments.
"""

import hashlib
import os
import sys

LINE = "You have reached your destination. It is a field. I have never been prouder of us."
PINNED_SHA256 = "7783b7849fa3833b1a50bd5c94348304cfdf8edad03886a01ebb6f323ffbe3d2"
PINNED_BYTES = 82


def target_dir():
    """The harness output directory: its variable, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    data = LINE.encode("utf-8")
    if len(data) != PINNED_BYTES:
        print(f"line is {len(data)} bytes, expected {PINNED_BYTES}", file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != PINNED_SHA256:
        print("line does not match its pinned hash", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        print("line fails the 1-200 character gate", file=sys.stderr)
        return 1
    directory = target_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        print("written file differs from the pinned line", file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != PINNED_SHA256:
        print("written file fails its hash check", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
