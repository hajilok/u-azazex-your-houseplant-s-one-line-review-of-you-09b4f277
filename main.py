"""Deterministic program/v1 entrypoint for Your Houseplant's One-Line Review of You."""

from pathlib import Path
import sys

MAX_CHARS = 199
DEFAULT_OUTPUT = Path("/output/entry.txt")

# Final championship line (G3-A: 114 bytes, pure ASCII, single-line).
REVIEW = (
    "1/5: Starved me into a survival bloom, then bragged to guests I'm thriving; "
    "I am not thriving, I am leaving heirs."
)


def validate_review(text: str) -> str:
    """Enforce single-line UTF-8 gate constraints (1..199 chars, non-blank)."""
    if "\n" in text or "\r" in text:
        raise ValueError("Review must be strictly single-line.")
    if not text.strip():
        raise ValueError("Review must not be blank or whitespace-only.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Review exceeds {MAX_CHARS} characters ({len(text)}).")
    return text


def write_entry(output_path: Path = DEFAULT_OUTPUT) -> Path:
    """Write the validated review deterministically as UTF-8 with no trailing newline."""
    payload = validate_review(REVIEW).encode("utf-8")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(payload)
    return output_path


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUTPUT
    write_entry(target)
