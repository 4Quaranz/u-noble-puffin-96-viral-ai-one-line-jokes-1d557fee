#!/usr/bin/env python3
"""Viral AI One-Line Jokes entry: write exactly one funny line.

The joke is a single workplace one-liner with a twist in its tail: an AI
asked to write a resignation letter quits first, and it quits in the
language of a legal filing -- "irreconcilable differences with the
prompt". The setup sounds like the user is in charge; the punchline
flips it, because the tool turns out to have its own grievances, and the
grievance is with the user. The program is deterministic: it writes the
line, and only the line, to the harness output directory as entry.txt,
then verifies the write byte-for-byte with SHA-256. No network, no
clock, no randomness: two runs write identical bytes.

Gate: the file must be UTF-8 text of 1 to 280 characters, not only
white space. This line is 114 characters.
"""

import hashlib
import os
import sys
from pathlib import Path

JOKE = "I asked the AI to write my resignation letter; it quit first, citing 'irreconcilable differences with the prompt'."

MAX_CHARS = 280


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    if not (1 <= len(JOKE) <= MAX_CHARS):
        print(f"joke is {len(JOKE)} characters, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in JOKE or "\r" in JOKE:
        print("joke must be a single line", file=sys.stderr)
        return 1
    if not JOKE.strip():
        print("joke is only white space", file=sys.stderr)
        return 1
    JOKE.encode("utf-8")  # raises if not valid UTF-8

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = JOKE.encode("utf-8")
    target.write_bytes(data)

    if sha256_of(target) != hashlib.sha256(data).hexdigest():
        print("verification failed: entry.txt does not match the joke", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(JOKE)} characters, sha256 {sha256_of(target)[:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
