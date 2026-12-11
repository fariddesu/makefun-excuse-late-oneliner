"""Generate the one-line excuse for being late for the make.fun bounty."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

LIMIT_CHARS = 200
SANDBOX_ENTRY_FILE = Path("/output/entry.txt")
EXCUSE = (
    "Sorry I'm late \u2014 I woke up on time, then my cat sat on my chest "
    "until I agreed mornings were a scam."
)


def verify_single_line(candidate: str) -> str:
    """Validate that the candidate passes the bounty's UTF-8 single-line gate."""
    trimmed = candidate.strip()
    if not trimmed:
        raise ValueError("Candidate excuse cannot be blank.")
    if any(ch in candidate for ch in ("\r", "\n")):
        raise ValueError("Candidate excuse must stay on one single line.")
    char_count = len(candidate)
    if char_count > LIMIT_CHARS:
        raise ValueError(f"Candidate excuse is {char_count} chars; max is {LIMIT_CHARS}.")
    # Confirm clean UTF-8 encoding before writing to disk.
    candidate.encode("utf-8", errors="strict")
    return candidate


def choose_destination(cli_target: str | None) -> Path | None:
    """Determine where to save entry.txt based on CLI flags, env, or sandbox."""
    if cli_target:
        return Path(cli_target)
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return Path(override)
    if os.name != "nt" or SANDBOX_ENTRY_FILE.parent.is_dir():
        return SANDBOX_ENTRY_FILE
    return None


def save_artifact(destination: Path, payload: str) -> int:
    """Persist the UTF-8 payload without trailing line endings and return byte size."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    raw = payload.encode("utf-8")
    destination.write_bytes(raw)
    return len(raw)


def emit_stdout(payload: str) -> None:
    """Print the single-line excuse safely even on non-UTF-8 consoles."""
    reconfigure = getattr(sys.stdout, "reconfigure", None)
    if callable(reconfigure):
        try:
            reconfigure(encoding="utf-8")
        except OSError:
            pass
    sys.stdout.write(payload + "\n")


def parse_cli(argv: list[str] | None = None) -> argparse.Namespace:
    cli = argparse.ArgumentParser(
        description="Emit the one-line excuse for being late to /output/entry.txt and stdout."
    )
    cli.add_argument(
        "--output",
        dest="output_file",
        default=None,
        help="Write the UTF-8 excuse to a custom path instead of /output/entry.txt.",
    )
    cli.add_argument(
        "--check",
        action="store_true",
        help="Validate the line constraints and print character/byte diagnostics to stderr.",
    )
    return cli.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    options = parse_cli(argv)
    payload = verify_single_line(EXCUSE)

    destination = choose_destination(options.output_file)
    if destination is not None:
        save_artifact(destination, payload)

    if options.check:
        byte_len = len(payload.encode("utf-8"))
        sys.stderr.write(f"OK: {len(payload)} chars, {byte_len} UTF-8 bytes (limit {LIMIT_CHARS})\n")

    emit_stdout(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
