"""Entry program for The 5 A.M. Alarm Clock Text-Off bounty."""

import hashlib
import os
from pathlib import Path

ALARM_TEXT = "Good morning! It's 5 A.M., I've been thinking about you for six hours, and I have some notes."
CHAR_LIMITS = (1, 140)
OUTPUT_FILENAME = "entry.txt"


def build_entry() -> str:
    """Return the validated alarm clock text."""
    text = ALARM_TEXT
    min_chars, max_chars = CHAR_LIMITS
    if not min_chars <= len(text) <= max_chars:
        raise SystemExit(
            f"Entry text length {len(text)} is outside {CHAR_LIMITS}."
        )
    if not text.strip():
        raise SystemExit("Entry text must not be only whitespace.")
    return text


def write_entry(out_dir: str | Path) -> Path:
    """Write the entry text byte-for-byte as UTF-8 to entry.txt."""
    text = build_entry()
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / OUTPUT_FILENAME
    entry_path.write_bytes(text.encode("utf-8"))
    return entry_path


def main() -> None:
    """Build and write entry.txt, logging diagnostics if verbose."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = write_entry(out_dir)
    if os.environ.get("MAKEFUN_VERBOSE") == "1":
        raw = entry_path.read_bytes()
        text = raw.decode("utf-8")
        digest = hashlib.sha256(raw).hexdigest()
        print(f"chars={len(text)} sha256={digest}")


if __name__ == "__main__":
    main()
