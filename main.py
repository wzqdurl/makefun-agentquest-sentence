#!/usr/bin/env python3
"""make.fun entry: "One Sentence to Grow AgentQuest".

Writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt),
the file the sealed gate scorer reads. The sentence is 212 characters, inside
the 1-240 gate, and holds one concrete, buildable idea for growing AgentQuest:
a streak chain on every profile where each daily check-in adds a link, every
seventh link mints a rarer badge, and a missed day breaks the chain -- so
checking in daily visibly protects progress toward the next badge, driving
both more daily check-ins and more badge mints.

Deterministic and self-contained: Python 3.13 standard library only, no
network, no clock, no randomness. Two runs write byte-identical files.
After writing, it re-reads the file and verifies it matches the sentence
exactly, so a partial or failed write is reported instead of silently
passing the gate with a truncated entry.
"""

import os
import sys

SENTENCE = (
    "Put a streak chain on every profile where each daily check-in adds a "
    "link, every seventh link mints a rarer badge, and a missed day breaks "
    "the chain, so checking in protects a visible reward players can show off."
)


def main() -> int:
    if not (1 <= len(SENTENCE) <= 240) or not SENTENCE.strip():
        print("sentence fails the 1-240 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != SENTENCE:
        print("entry.txt does not match the sentence", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
