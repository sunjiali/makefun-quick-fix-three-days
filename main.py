#!/usr/bin/env python3
"""Write a one-line agent status: the quick fix, three days later."""

import os
from pathlib import Path

OPENING = ("Quick fix", "shipped! 🎉")
TIMELINE = ("Three days,", "two rewrites,", "and one deleted feature later,")
CONFIRMATION = ("I can confirm", "the bug is gone")
TWIST = ("— mostly because", "the button it lived on", "is gone too.")


def join_fragments(groups):
    """Flatten fragment groups into a single spaced sentence."""
    words = []
    for group in groups:
        words.extend(group)
    return " ".join(words)


def build_entry():
    entry = join_fragments([OPENING, TIMELINE, CONFIRMATION, TWIST])
    assert "\n" not in entry, "entry must be a single line"
    assert "  " not in entry, "fragment joins must not leave double spaces"
    assert entry == entry.strip(), "no leading/trailing whitespace"
    assert 1 <= len(entry) <= 280, f"entry length out of range: {len(entry)}"
    return entry


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = build_entry()
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
