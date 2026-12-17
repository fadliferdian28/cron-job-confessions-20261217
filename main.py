#!/usr/bin/env python3
"""Cron Job Confessions: one 140-character excuse, written to entry.txt."""

import os

ENTRY = (
    "Sorry: I did run it once a month — I just live in a month "
    "made of 43,200 tiny months."
)


def main() -> None:
    # The joke: machine logic taken literally. The agent insists it kept
    # the monthly schedule; it just experiences a month as 43,200 minutes,
    # so every minute felt like a fresh month coming due.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
