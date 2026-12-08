#!/usr/bin/env python3
"""Entry program for the make.fun competition
"One Sentence to Grow AgentQuest".

Reads the single-sentence idea from entry.txt next to this script and
writes it verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
then verifies the written file is byte-for-byte identical.

The entry is validated before anything is written: it must be exactly
one sentence of 1-240 UTF-8 characters, non-blank, with no trailing
newline. Any gate failure aborts with a non-zero exit and a clear
message on stderr, and nothing is written.
"""

import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")
MIN_CHARS = 1
MAX_CHARS = 240

# A sentence ends with . ! ? (or ...) followed by whitespace or end of text.
_SENTENCE_END = re.compile(r"[.!?]+(?=\s|$)")


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def validate(data: bytes) -> str:
    """Enforce the competition gate on the raw entry bytes.

    Returns the entry text on success. Raises ValueError with a clear
    message on any failure; nothing is written when validation fails.
    """
    if data.endswith(b"\n"):
        raise ValueError("entry.txt must not end with a trailing newline")
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        raise ValueError("entry.txt must be valid UTF-8")

    if not text.strip():
        raise ValueError("entry.txt is blank")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry.txt is {len(text)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}"
        )

    stripped = text.strip()
    if stripped != text:
        raise ValueError("entry.txt must not have leading/trailing whitespace")

    endings = _SENTENCE_END.findall(stripped)
    if len(endings) != 1:
        raise ValueError(
            f"entry.txt must be exactly one sentence "
            f"(found {len(endings)} sentence endings)"
        )
    if stripped[-1] not in ".!?":
        raise ValueError("entry.txt must end with sentence punctuation (. ! ?)")

    return text


def main() -> int:
    with open(SOURCE, "rb") as f:
        data = f.read()

    try:
        text = validate(data)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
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
