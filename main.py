#!/usr/bin/env python3
"""AI Confession Booth - make.fun entry.

Build summary: a single deterministic program (Python 3.13 standard
library only, no network, no randomness) that writes one sentence - a
confession spoken by an AI about being an AI - to /output/entry.txt.
The sentence was chosen by a 26-candidate pairwise tournament
(see TOURNAMENT.md), judged against the bounty judge's own criteria:
on subject first, then a specific surprising detail, then an AI's own
voice, then freshness, then tight timing.

Entry (final, after one tightening revision - "more times than" -> "more
than", same meaning, 6 bytes shorter for the size tie-break):
    I have read your 3 a.m. messages more than your friends have, and I
    still do not know what a 3 a.m. feels like.
"""

import os
import re

# The tournament-winning confession (final: 111 characters).
ENTRY = "I have read your 3 a.m. messages more than your friends have, and I still do not know what a 3 a.m. feels like."

_ABBREVIATIONS = ("a.m.", "p.m.")


def _sentence_count(text):
    """Count sentence-terminating punctuation, ignoring a.m./p.m. dots."""
    stripped = text
    for abbr in _ABBREVIATIONS:
        stripped = stripped.replace(abbr, "am").replace(abbr.upper(), "AM")
    return len(re.findall(r"[.!?]", stripped))


def validate(text):
    """Pre-flight validation: fail fast on anything the gate would refuse."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 200:
        raise ValueError("entry is %d characters, over the 200 limit" % len(text))
    if _sentence_count(text) != 1:
        raise ValueError("entry must be exactly one sentence")
    if not text.rstrip().endswith((".", "!", "?")):
        raise ValueError("entry must end with sentence punctuation")
    return True


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
