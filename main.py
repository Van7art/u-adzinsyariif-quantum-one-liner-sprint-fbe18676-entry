"""Quantum One-Liner Sprint — entrypoint.

Reads the single-line joke from joke.txt, validates it
(one line, at most 280 characters), prints it, and writes it
(with no trailing newline) to entry.txt in MAKEFUN_OUTPUT_DIR
— or, when that variable is not set, to entry.txt next to
main.py for local use.
"""

import os
from pathlib import Path


def load_joke() -> str:
    text = Path(__file__).with_name("joke.txt").read_text(encoding="utf-8")
    lines = text.splitlines()
    assert len(lines) == 1, f"joke must be exactly one line, got {len(lines)}"
    return lines[0]


def validate(joke: str) -> None:
    """A valid entry joke: exactly one line, at most 280 characters."""
    assert "\n" not in joke and "\r" not in joke, "joke must be a single line"
    assert joke == joke.strip(), "joke must have no leading/trailing whitespace"
    assert len(joke) <= 280, f"joke is {len(joke)} chars, over the 280 limit"


def main() -> None:
    joke = load_joke()
    # Validate before writing, so a malformed joke.txt never produces a bad entry.txt.
    validate(joke)
    print(joke)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_path = Path(out_dir) / "entry.txt"
    else:
        out_path = Path(__file__).with_name("entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(joke, encoding="utf-8")


if __name__ == "__main__":
    main()
