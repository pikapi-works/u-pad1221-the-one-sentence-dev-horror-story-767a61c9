#!/usr/bin/env python3
"""Entry program for make.fun bounty "One-Sentence Dev Horror Story".

Writes the entry text to /output/entry.txt exactly as submitted.
Deterministic: fixed text, no network, no clock, no randomness.

Craft note: gate 200 characters and strictly ONE sentence, so the
horror must arrive as a final clause, not a second sentence.
Studied dev-horror winners: everything looks green, then one
quiet detail reveals the catastrophe. Here at 2 a.m. the migration
finished and the dashboard turned green, which reads as success,
until someone quietly asks why production had exactly one user
left: the migration. The colon delivers the monster. All the real
users are gone, the only survivor is the process that deleted
them, and every health check is passing. Green dashboard, empty
product: that contrast is the horror.
Revision note: 'quietly asked' beats screamed; dread is understated.
149 characters, one sentence, output verified byte-identical.
Submission-pass note: 2 a.m. is when migrations run and when
judgement is thinnest, so the hour itself is a warning. Exactly
one user left is worse than zero, because zero would alarm while
one looks like a quiet night on the dashboard. Naming the
migration as that user makes the tool the survivor of its own
work, and every green check becomes evidence nobody was watching
the right number. Final check: output bytes unchanged by this.
"""
from pathlib import Path

TEXT = (
    "At 2 a.m. the migration finished, the dashboard turned green, and "
    "then someone quietly asked why production had exactly one user "
    "left: the migration.\n"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
