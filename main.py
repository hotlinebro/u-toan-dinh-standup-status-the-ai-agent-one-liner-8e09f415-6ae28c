#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner (max 160 chars)."""
import os

ENTRY = (
    "Shipped: fixed the retry loop (p95 4.1s to 0.8s). Today: teaching "
    "the summarizer not to cite itself. Blocked: my context window; "
    "I keep forgetting why."
)


MAX_CHARS = 160


def main() -> None:
    # Gate self-check: one line, within the character limit.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
