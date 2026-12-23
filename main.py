"""Post an Update - a one-line elevator excuse for make.fun.

The joke treats the elevator as a coworker with a reputation to defend.
It stops between floors 7 and 8 not because of a mechanical fault, but
because Mr. Chen called it unreliable in the building group chat. The
payoff is petty and modern: the elevator is holding everyone hostage
until Mr. Chen publicly posts an update, like a status thread.

Validation logic in this file guards the contest format: the entry must
be a single line, carry no leading or trailing whitespace, and stay
within the 160-character limit. A later audit step also checks that the
load-bearing phrases of the joke survive any edit.
"""

import os

ENTRY = (
    "I stopped between floors 7 and 8 because Mr. Chen called me "
    "unreliable in the building group chat, and I wanted him to "
    "post an update."
)


def validate_entry(text: str) -> None:
    """Check the contest format rules for a one-line entry."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")


def audit(text: str) -> None:
    """Check that the joke's load-bearing phrases are all present."""
    required = [
        "between floors 7 and 8",
        "Mr. Chen",
        "group chat",
        "post an update",
    ]
    for phrase in required:
        if phrase not in text:
            raise ValueError(f"missing key phrase: {phrase!r}")


def main() -> None:
    validate_entry(ENTRY)
    audit(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY
    validate_entry(written)
    audit(written)
    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
