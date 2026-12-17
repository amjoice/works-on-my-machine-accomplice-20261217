"""Emit the entry line to the grader's output file.

The competition wants a single line, at most 280 characters, in
entry.txt. The confession below is assembled from its three beats --
the claim, the evidence, and the accomplice's silence -- then checked
against the format rules before it is written out.
"""

import os
import pathlib
import sys

CLAIM = "Works on my machine was technically true:"
EVIDENCE = (
    "my machine had the uncommitted .env, the hand-fed database, "
    "and the cached tokens,"
)
PUNCHLINE = "and like any good accomplice, it said nothing."

MAX_CHARS = 280
FILE_MODE = 0o644


def build_line() -> str:
    """Join the three beats into the single submitted line."""
    return " ".join((CLAIM, EVIDENCE, PUNCHLINE))


def validate(line: str) -> None:
    """Refuse to ship anything the grader would reject outright."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, limit is {MAX_CHARS}")


def write_entry(line: str) -> pathlib.Path:
    """Write the line plus a trailing newline into the output dir."""
    output_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    # Grader may read as a different user, so keep it world-readable.
    target.chmod(FILE_MODE)
    return target


def main() -> int:
    line = build_line()
    validate(line)
    write_entry(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
