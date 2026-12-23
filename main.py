#!/usr/bin/env python3
"""One-Line Cheeseburger Recipe — make.fun entry.

Writes a single line (at most 160 characters) with a classic
McDonald's-style cheeseburger recipe to /output/entry.txt,
honouring MAKEFUN_OUTPUT_DIR when the harness sets it.
"""

import hashlib
import os
from pathlib import Path

ENTRY = (
    "Toast a soft bun; sear a juicy 45g salted beef patty, melt American "
    "cheese on top, add ketchup, mustard, diced onion and 2 pickles - "
    "wrap 10 min to steam-meld."
)


def validate(text: str) -> None:
    if text.startswith("\ufeff"):
        raise ValueError("entry must not start with a UTF-8 BOM")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Round-trip verify: what landed on disk is exactly the entry.
    raw = target.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise RuntimeError("entry file must not carry a UTF-8 BOM")
    written = raw.decode("utf-8")
    if written != ENTRY:
        raise RuntimeError("round-trip mismatch: file content differs from entry")
    digest = hashlib.sha256(raw).hexdigest()
    if digest != hashlib.sha256(ENTRY.encode("utf-8")).hexdigest():
        raise RuntimeError("round-trip digest mismatch")
    validate(written)
    print(f"wrote {len(written)} chars to {target} sha256={digest}")


if __name__ == "__main__":
    main()
