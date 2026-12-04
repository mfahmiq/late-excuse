#!/usr/bin/env python3
"""Entry for make.fun bounty u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.

Deterministically writes the champion one-sentence late excuse to
/output/entry.txt (the grader's path) and to entry.txt when run locally.
No randomness, no timestamps, no network: the same bytes every run.
"""

import os
from pathlib import Path

ENTRY = "Sorry I'm late \u2014 my GPS developed sentience, decided the meeting was a trap, and drove me to a lake to think about my choices.\n"

# Bounty constraints for a one-sentence late excuse.
MAX_CHARS = 199


def validate_entry(text: str) -> str:
    """Check the entry meets the bounty rules before anything is written.

    Rules: 1-199 characters (excluding the trailing newline), exactly
    one line, and valid UTF-8 round-trip. Returns the payload to write
    (entry + trailing newline) so the writer never has to guess the format.
    """
    body = text[:-1] if text.endswith("\n") else text
    if not 1 <= len(body) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(body)}")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")
    body.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    if body.encode("utf-8").decode("utf-8") != body:
        raise ValueError("entry is not valid UTF-8")
    return text if text.endswith("\n") else text + "\n"


def write_entry(path: Path, payload: str) -> None:
    """Write the validated payload to ``path`` (UTF-8, exact bytes)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(payload, encoding="utf-8")
    # Read-back verification: the file on disk must be byte-identical
    # to the payload we intended to write; fail loudly if it is not.
    written = path.read_text(encoding="utf-8")
    if written != payload:
        raise SystemExit(
            f"verification failed: {path} does not match ENTRY "
            f"(wrote {len(written)} chars, expected {len(payload)})"
        )


def main() -> None:
    payload = validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(output_dir / "entry.txt", payload)
    write_entry(Path(__file__).with_name("entry.txt"), payload)


if __name__ == "__main__":
    main()
