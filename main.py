#!/usr/bin/env python3
"""Write one tech roast line to /output/entry.txt.

Pure stdlib, deterministic: the same bytes on every run, no network.
The output path defaults to /output/entry.txt; ENTRY_OUTPUT overrides
it for local testing only — the grader runs it with no environment set.
"""
import os

ENTRY = "My AI assistant writes my emails, my code, and my apologies now — I just show up to take the blame for all three."

def main():
    # The gate refuses anything outside 1-160 characters; fail loudly
    # here instead of shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be whitespace only"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
