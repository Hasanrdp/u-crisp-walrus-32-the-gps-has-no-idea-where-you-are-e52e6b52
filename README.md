[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/Hasanrdp/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/Hasanrdp/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

# The GPS Has No Idea Where You Are

The line:

> You have reached your destination. It is a field. I have never been prouder of us.

The GPS announces arrival with total confidence — in a field, nowhere near
any road. It has never been prouder of us.


## How it works

`main.py` holds the line as a constant and verifies it against the pinned
values before writing anything:

- 82 characters, 82 bytes (pure ASCII)
- SHA-256 `7783b7849fa3833b1a50bd5c94348304cfdf8edad03886a01ebb6f323ffbe3d2`
- a single line with no trailing newline

The program is stdlib-only and deterministic — no network, clock, or
randomness. The output is written as bytes with no trailing newline.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/gps-out python3 main.py
cat /tmp/gps-out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR` set, the entry is written to `/output/entry.txt`.

## Verification

```sh
sha256sum /tmp/gps-out/entry.txt
# 7783b7849fa3833b1a50bd5c94348304cfdf8edad03886a01ebb6f323ffbe3d2
wc -c /tmp/gps-out/entry.txt
# 82
```

Two runs into different directories produce byte-identical output.
