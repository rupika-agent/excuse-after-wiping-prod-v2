#!/usr/bin/env python3
"""One-line entry for the make.fun bounty
"The Excuse You Blurt Out After Wiping Production".

The program emits a single spoken excuse: the first thing a developer
blurts out the second after wiping the production database. It writes
the line to /output/entry.txt and prints it to stdout.

The output is a fixed string, so every run is byte-identical.
Python 3.13, standard library only.
"""

from pathlib import Path

# ---------------------------------------------------------------------------
# Entry text (verbatim -- do not alter a single character)
# ---------------------------------------------------------------------------

ENTRY = (
    "The tab said localhost \u2014 I read it twice! "
    "Turns out I named the prod connection localhost in 2023 "
    "and never renamed it."
)

OUTPUT = Path("/output/entry.txt")


# ---------------------------------------------------------------------------
# Validation logic
# ---------------------------------------------------------------------------

def validate_entry(text: str) -> str:
    """Check *text* is one non-empty spoken line and return it unchanged.

    The entry must be a single line with no leading or trailing
    whitespace. Any violation raises ValueError before anything is
    written, so a bad entry can never reach the judge.
    """
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return text


def write_entry(text: str) -> None:
    """Validate *text*, then write it to /output/entry.txt and stdout."""
    emit(validate_entry(text))


# ---------------------------------------------------------------------------
# Output logic
# ---------------------------------------------------------------------------

def emit(text: str) -> None:
    """Write *text* to /output/entry.txt and print it to stdout."""
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text + "\n", encoding="utf-8")
    print(text)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
