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

ENTRY = (
    "The tab said localhost \u2014 I read it twice! "
    "Turns out I named the prod connection localhost in 2023 "
    "and never renamed it."
)

OUTPUT = Path("/output/entry.txt")


def build_entry() -> str:
    """Return the excuse line exactly as it goes to the judge."""
    return ENTRY


def emit(text: str) -> None:
    """Write *text* to /output/entry.txt and print it to stdout."""
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text + "\n", encoding="utf-8")
    print(text)


def main() -> None:
    emit(build_entry())


if __name__ == "__main__":
    main()
