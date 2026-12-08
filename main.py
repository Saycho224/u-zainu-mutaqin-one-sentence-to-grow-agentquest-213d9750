#!/usr/bin/env python3
"""Entry program for the make.fun competition
"One Sentence to Grow AgentQuest".

Reads the single-sentence idea from entry.txt next to this script and
writes it verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
then verifies the written file is byte-for-byte identical.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")
MIN_CHARS = 1
MAX_CHARS = 240


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    with open(SOURCE, "rb") as f:
        data = f.read()

    text = data.decode("utf-8")  # gate: entry.txt must be UTF-8
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"error: entry.txt is {len(text)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: entry.txt is blank", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)

    with open(out_path, "rb") as f:
        written = f.read()
    if sha256_hex(written) != sha256_hex(data):
        print("error: output does not match entry.txt", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(text)} chars, sha256 {sha256_hex(data)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
