#!/usr/bin/env python3
"""Best Excuse Wins — line writer (u-cukimbekk-best-excuse-wins-ff0b70e9).

Writes one single-sentence excuse for missing a deadline to
/output/entry.txt, deterministically. Python standard library only;
no input, no network, no randomness.

The line (winner of the K1 candidate duel in BRIEF.md §E, 123 chars /
125 bytes UTF-8, inside the 1-140 gate):
    The report is finished — it's just locked in a laptop whose
    password I changed at 2 a.m. to something only 2 a.m. me knows.

Why this line: one idea with tight cause and effect (changed the
password at 2 a.m. -> locked out of my own laptop -> late), a concrete
detail that cannot be swapped out (2 a.m.), and a sharp turn in the
last four words ("only 2 a.m. me knows" — the speaker split into two
people). Sayable out loud to a colleague, lands on first reading.
"""

import os

LINE = (
    "The report is finished \u2014 it's just locked in a laptop whose "
    "password I changed at 2 a.m. to something only 2 a.m. me knows."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only whitespace. No trailing newline: the file is exactly the
    # line, 123 characters / 125 bytes.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, outside gate 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    # Single sentence: ends with one terminal period, no "!" or "?", and
    # no period-space-capital boundary (the "2 a.m." abbreviations contain
    # periods but are followed by lowercase, so they are not boundaries).
    import re

    assert LINE.endswith("."), "must end with a period"
    assert "!" not in LINE and "?" not in LINE, "must be a single sentence"
    assert not re.search(r"\.\s+[A-Z]", LINE), "must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
