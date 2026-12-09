#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes one debugging rule to /output/entry.txt and prints it.
"""

import os
from pathlib import Path

SENTENCE = (
    "When a function returns success but nothing changed, rerun it and "
    "print the database row count before and after the call."
)

# The bounty gate: 1 to 200 characters, not only white space.
assert 1 <= len(SENTENCE) <= 200 and SENTENCE.strip(), "entry fails the gate"

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)

with open(out_dir / "entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)

print(SENTENCE)
