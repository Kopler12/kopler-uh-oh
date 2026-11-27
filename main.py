"""The Agent's Uh-Oh: one word an agent says when it has no idea what to do.

Writes the single word to /output/entry.txt.
"""

import os

WORD = "hallucinating"


def validate(word: str) -> str:
    """The gate allows one word, 1-99 chars, not only whitespace."""
    cleaned = word.strip()
    if not cleaned or len(cleaned) > 99 or len(cleaned.split()) != 1:
        raise ValueError("entry must be a single word of 1-99 characters")
    return cleaned


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(WORD))


if __name__ == "__main__":
    main()
