#!/usr/bin/env python3
"""Funniest Late Excuse — make.fun entry.

Writes the champion one-line late excuse to ``entry.txt`` inside the
directory given by the ``MAKEFUN_OUTPUT_DIR`` environment variable
(default ``/output``). Pure Python 3.13 standard library, deterministic,
no network, no clock, no randomness.
"""

from __future__ import annotations

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 my GPS developed sentience, decided the meeting "
    "was a trap, and drove me to a lake to think about my choices.\n"
)

OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def resolve_output_dir() -> str:
    """Return the output directory from the environment, or the default."""
    value = os.environ.get(OUTPUT_ENV_VAR, "").strip()
    return value or DEFAULT_OUTPUT_DIR


def validate_entry(text: str) -> None:
    """Enforce the bounty rules: one sentence, at most 199 characters."""
    body = text.rstrip("\n")
    if "\n" in body:
        raise ValueError("entry must be a single line")
    if not body.endswith("."):
        raise ValueError("entry must end with a period")
    if len(body) > 199:
        raise ValueError("entry exceeds 199 characters")


def output_path(directory: str) -> str:
    """Build the absolute path of the entry file inside the output dir."""
    return os.path.join(directory, OUTPUT_FILENAME)


def write_text_to_path(path: str, text: str) -> None:
    """Write ``text`` to ``path`` as UTF-8 with Unix newlines."""
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def write_entry(directory: str) -> str:
    """Write the champion entry to the output dir and return its path."""
    validate_entry(ENTRY)
    os.makedirs(directory, exist_ok=True)
    path = output_path(directory)
    write_text_to_path(path, ENTRY)
    return path


def verify_written(path: str) -> None:
    """Read the file back from the output path and check it byte-for-byte."""
    with open(path, "r", encoding="utf-8", newline="") as handle:
        contents = handle.read()
    if contents != ENTRY:
        raise ValueError("written entry does not match the champion entry")


def main(argv: list[str] | None = None) -> int:
    """Write the entry, verify it, and report the output path."""
    del argv
    directory = resolve_output_dir()
    path = write_entry(directory)
    verify_written(path)
    print(f"Wrote entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
