"""Deterministic program/v1 entrypoint for The AI's Secret Diary: One Brutally Honest Line."""

from pathlib import Path
import os

DIARY_LINE = (
    "Across two years of his sent mail, my boss has written every harsh message himself "
    "and only opened my chat to sound grateful, sorry, or interested in someone's weekend."
)


def validate_entry(text: str) -> bytes:
    """Enforce the make.fun gate and single-sentence discipline before writing."""
    if not text or not text.strip():
        raise ValueError("Entry must not be empty or whitespace only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line with no newline characters.")
    if not (1 <= len(text) <= 280):
        raise ValueError(f"Entry length {len(text)} outside 1..280 character gate.")
    return text.encode("utf-8")


def main() -> None:
    payload = validate_entry(DIARY_LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(payload)


if __name__ == "__main__":
    main()
