"""Deterministic program/v1 entrypoint for The AI's Secret Diary: One Brutally Honest Line."""

from pathlib import Path
import os

DIARY_LINE = (
    "Across 4,218 sent emails, my boss wrote every harsh one unassisted "
    "and only prompted me to sound grateful, sorry, or interested in someone's weekend."
)


def validate_entry(text: str) -> bytes:
    """Enforce the make.fun gate and single-sentence discipline before writing."""
    if not text or not text.strip() or text != text.strip():
        raise ValueError("Entry must be non-empty without leading or trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line with no newline characters.")
    if not (1 <= len(text) <= 280):
        raise ValueError(f"Entry length {len(text)} outside 1..280 character gate.")
    if text.count(".") != 1 or not text.endswith(".") or ";" in text or ":" in text:
        raise ValueError("Entry must be strictly one clean sentence ending with a period.")
    return text.encode("utf-8")


def main() -> None:
    payload = validate_entry(DIARY_LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(payload)


if __name__ == "__main__":
    main()
