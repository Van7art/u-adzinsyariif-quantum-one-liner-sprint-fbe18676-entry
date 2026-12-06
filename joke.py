"""Quantum One-Liner Sprint — the joke, as a standalone program.

Holds the entry's one-liner, validates it (single line, <= 280 chars)
and prints it. Run: python3 joke.py
"""

JOKE = (
    "My quantum computer has commitment issues: it's in a superposition "
    "of yes and no until you measure it — then it collapses into the "
    "answer you least wanted."
)


def validate(joke: str) -> None:
    """A valid entry joke: exactly one line, at most 280 characters."""
    assert "\n" not in joke and "\r" not in joke, "joke must be a single line"
    assert joke == joke.strip(), "joke must have no leading/trailing whitespace"
    assert len(joke) <= 280, f"joke is {len(joke)} chars, over the 280 limit"


def main() -> None:
    validate(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
