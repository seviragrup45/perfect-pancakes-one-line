#!/usr/bin/env python3
"""Generate the One-Line Recipe for the Perfect Pancakes competition entry."""

from pathlib import Path
import sys

DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 200

RECIPE = (
    "Whisk 1c flour, 1T sugar, 1t powder, 1/4t soda, 1/4t salt; "
    "mix 3/4c buttermilk, 1 yolk, 2T melted butter lumpy. "
    "Rest 10m; fold 1 soft-peak white (tall). 180C: flip once, bubbles pop/edges set, 2m/1m."
)


def validate_entry(text: str) -> str:
    """Validate UTF-8, single-line, non-blank, and length constraints."""
    if not isinstance(text, str):
        raise TypeError("Entry must be a string.")
    text.encode("utf-8")
    if "\n" in text or "\r" in text or len(text.splitlines()) != 1:
        raise ValueError("Entry must be strictly one line.")
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace only.")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"Entry length must be 1..{MAX_CHARS} characters, got {len(text)}."
        )
    return text


def main() -> None:
    output_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUTPUT
    entry = validate_entry(RECIPE)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
