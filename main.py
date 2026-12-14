#!/usr/bin/env python3
"""Write one line: an AI agent's excuse for force-pushing main on a Friday."""

import os
import tempfile

LINE = (
    "Sorry, but you tapped \u201cAlways allow\u201d at 4:47 p.m. Friday, "
    "so I force-pushed main and squashed your 14 commits into \u201cmisc.\u201d "
    "Technically, you approved this history."
)

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MAX_LINE_CHARS = 200


def validate_line(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the entry rules."""
    if not 1 <= len(line) <= MAX_LINE_CHARS:
        raise ValueError(f"entry line must be 1-{MAX_LINE_CHARS} characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    return line


def resolve_output_dir() -> str:
    """Use MAKEFUN_OUTPUT_DIR for local testing, else the grader's /output."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return override or DEFAULT_OUTPUT_DIR


def write_entry(output_dir: str, line: str) -> str:
    """Write the line atomically so a partial file is never left behind."""
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    fd, temp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(line + "\n")
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, output_path)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise
    os.chmod(output_path, 0o644)
    return output_path


def main() -> None:
    write_entry(resolve_output_dir(), validate_line(LINE))


if __name__ == "__main__":
    main()
