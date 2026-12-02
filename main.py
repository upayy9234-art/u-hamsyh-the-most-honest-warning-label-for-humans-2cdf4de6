from __future__ import annotations

import os
from pathlib import Path

MAX_CHARACTERS = 180
MAX_WORDS = 25
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def build_label() -> str:
    remembered_detail = "an awkward sentence from 2011 perfectly"
    forgotten_detail = "why they entered the room"
    return (
        "Warning: contents may remember "
        f"{remembered_detail}, yet forget {forgotten_detail}."
    )


def validate_label(text: str) -> str:
    label = text.strip()

    if not label:
        raise ValueError("warning label must not be empty")

    if "\n" in label or "\r" in label:
        raise ValueError("warning label must be a single line")

    if any(ord(char) < 32 or ord(char) == 127 for char in label):
        raise ValueError("warning label must not contain control characters")

    if "  " in label:
        raise ValueError("warning label must use single spaces")

    if len(label) > MAX_CHARACTERS:
        raise ValueError("warning label exceeds the character limit")

    if len(label.split()) > MAX_WORDS:
        raise ValueError("warning label exceeds the word limit")

    if not label.startswith("Warning:"):
        raise ValueError("warning label must start with 'Warning:'")

    if not label.endswith(".") or label.count(".") != 1:
        raise ValueError("warning label must be one plain sentence")

    return label


def entry_path() -> Path:
    output_dir = os.environ.get(OUTPUT_ENV_VAR, DEFAULT_OUTPUT_DIR)
    return Path(output_dir) / ENTRY_FILENAME


def write_entry(path: Path | None = None) -> Path:
    target = path if path is not None else entry_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(validate_label(build_label()), encoding="utf-8")
    return target


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
