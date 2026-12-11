"""Outputs the one-line excuse for being late for the make.fun bounty."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

MAX_CHARS = 200
EXCUSE = (
    "Sorry I'm late \u2014 I woke up on time, then my cat sat on my chest "
    "until I agreed mornings were a scam."
)


def validate_excuse(text: str) -> str:
    """Ensure the entry satisfies the make.fun one-line gate."""
    if not text or not text.strip():
        raise ValueError("Excuse must not be empty or whitespace only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Excuse must be a single line with no line breaks.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Excuse exceeds {MAX_CHARS} characters (got {len(text)}).")
    text.encode("utf-8")
    return text


def resolve_output_path(explicit: str | None) -> Path | None:
    if explicit:
        return Path(explicit)
    env_output = os.environ.get("MAKEFUN_OUTPUT")
    if env_output:
        return Path(env_output)
    sandbox_dir = Path("/output")
    if os.name != "nt" or sandbox_dir.is_dir():
        return sandbox_dir / "entry.txt"
    return None


def write_entry(output_path: Path, line: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(line)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write and print the one-line excuse for being late."
    )
    parser.add_argument(
        "--output",
        help="Optional output path (defaults to /output/entry.txt in Linux sandbox).",
    )
    args = parser.parse_args(argv)

    line = validate_excuse(EXCUSE)
    output_path = resolve_output_path(args.output)
    if output_path is not None:
        write_entry(output_path, line)

    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    sys.stdout.write(f"{line}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
