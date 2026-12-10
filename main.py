#!/usr/bin/env python3
"""Write the entry line for the 'Did You Run the Tests?' make.fun bounty.

The program is intentionally self-contained: it uses only the Python
standard library, performs no network access, and deterministically
writes a single UTF-8 line to ``entry.txt`` in the output directory
named by ``MAKEFUN_OUTPUT_DIR`` (falling back to ``/output``).
"""

from __future__ import annotations

import os
from pathlib import Path

ENTRY_LINE = (
    "I didn't run the tests. I believed in the code, "
    "which is how cults and outages start."
)

# The bounty caps the entry at 140 characters; guard the byte length too
# so a future edit cannot silently push the line over the limit.
MAX_ENTRY_BYTES = 140


def output_directory() -> Path:
    """Return the directory the judge reads ``entry.txt`` from."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def render_entry() -> bytes:
    """Encode the entry line as UTF-8 with exactly one trailing newline."""
    rendered = (ENTRY_LINE + "\n").encode("utf-8")
    assert len(rendered) <= MAX_ENTRY_BYTES, (
        f"entry is {len(rendered)} bytes, over the {MAX_ENTRY_BYTES}-byte guard"
    )
    return rendered


def write_entry(directory: Path) -> Path:
    """Write the rendered entry into ``directory`` and return its path."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_bytes(render_entry())
    return target


def self_check(path: Path) -> None:
    """Assert the written file round-trips to the exact entry line."""
    raw = path.read_bytes()
    assert raw == render_entry(), "entry.txt bytes differ from rendered entry"
    assert raw.decode("utf-8") == ENTRY_LINE + "\n", "entry.txt is not the entry line"


def main() -> None:
    written = write_entry(output_directory())
    self_check(written)


if __name__ == "__main__":
    main()
