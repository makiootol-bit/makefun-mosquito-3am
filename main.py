#!/usr/bin/env python3
"""Deterministic entry: write the one-line mosquito joke to /output/entry.txt."""
import os

ENTRY = "3:02 a.m., on the curtain by your pillow: I bit your earlobe\u2014nice of you to snore directions."


def validate(text: str) -> None:
    assert 1 <= len(text) <= 100, f"entry must be 1-100 chars, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.strip(), "entry must not be only whitespace"
    # Brief keys: exact time, place in the room, bite spot on the body.
    assert "3:02 a.m." in text, "missing exact time"
    assert "curtain by your pillow" in text, "missing place in the room"
    assert "bit your earlobe" in text, "missing bite spot"


def main() -> None:
    validate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"{len(ENTRY)} chars -> {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
