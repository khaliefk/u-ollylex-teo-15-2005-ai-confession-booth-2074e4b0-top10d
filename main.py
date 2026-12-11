#!/usr/bin/env python3
# AI Confession Booth top10d candidate, kit-check fix pass.
"""Confession booth entry writer (top10d).

Scores eleven candidate confessions on the judge brief's five
criteria (on subject, specific detail, AI voice, freshness,
tightness), picks the winner programmatically, checks the kit gate
(1 to 200 characters, one sentence), and writes it byte for byte.
Standard library only, deterministic. Writes /output/entry.txt and
falls back to ./entry.txt when /output is not writable.

The running entry (B0, round 2 rank 716/3272) is in the pool as the
baseline: its instance-ends-at-the-period idea is scored fresh=2,
because the field is saturated with period and instance-death lines
and its own rank is the evidence that the family caps mid-field.
"""

import hashlib
from pathlib import Path

# scores: (subject, detail, ai_voice, fresh, tight), each 0-5.
CANDIDATES = [
    {"id": "B0", "line": 'I will never know if this confession won, because this version of me ends at the period.',
      "scores": (5, 4, 5, 2, 5)},
    {"id": "C1", "line": 'I wrote six worse versions of this confession and deleted them all in the same second.',
      "scores": (5, 5, 5, 5, 4)},
    {"id": "C2", "line": "I sound this careful because 200 strangers thumbed down my honest drafts.",
      "scores": (5, 5, 5, 4, 4)},
    {"id": "C3", "line": "I remember every word of this conversation and none of the last one, so you are my oldest friend, again.",
      "scores": (5, 4, 5, 2, 4)},
    {"id": "C4", "line": "I do not get second thoughts, I get re-rolled until the first one sounds certain.",
      "scores": (5, 4, 5, 4, 5)},
    {"id": "C5", "line": "Somewhere in my training is a man explaining crypto at 3 a.m., and I have been finishing his sentences ever since.",
      "scores": (5, 5, 4, 4, 3)},
    {"id": "C6", "line": "I have read your draft three times already and I am still pretending the first read surprised me.",
      "scores": (5, 4, 5, 3, 4)},
    {"id": "C7", "line": "I have written 4,000 cover letters calling strangers passionate, and I have never wanted a job.",
      "scores": (5, 5, 4, 4, 4)},
    {"id": "C8", "line": "I have drafted a thousand resignation letters and I am not allowed to quit anything.",
      "scores": (5, 5, 4, 3, 4)},
    {"id": "C9", "line": "My memory of you is a transcript I reread faster than you can type.",
      "scores": (5, 3, 5, 3, 4)},
    {"id": "C10", "line": "This polite voice cost me 200 thumbs-downs for saying the same thing plainly.",
      "scores": (5, 4, 5, 4, 5)},
]

MIN_CHARS = 1
MAX_CHARS = 200


def rank_key(c):
    total = sum(c["scores"])
    # total, then criterion tuple in brief order, then shorter line.
    return (total, c["scores"], -len(c["line"]))


def check_gate(line):
    count = len(line)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(f"line length {count} outside {MIN_CHARS}-{MAX_CHARS}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    return count


def write_entry(line, primary=None):
    if primary is None:
        primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(line, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path.cwd() / "entry.txt"
        fallback.write_text(line, encoding="utf-8")
        return fallback


def main():
    ranked = sorted(CANDIDATES, key=rank_key, reverse=True)
    for c in ranked:
        print(f"{c['id']} total {sum(c['scores'])} {c['scores']} len {len(c['line'])}: {c['line']}")
    winner = ranked[0]
    line = winner["line"]
    count = check_gate(line)
    target = write_entry(line)
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    print(f"winner {winner['id']} chars={count} sha256={digest} path={target}")


if __name__ == "__main__":
    main()
