#!/usr/bin/env python3
"""AI Confession Booth entry builder.

Scores candidate confessions against the brief, renders the winner,
validates the kit gate, and writes the entry file. Standard library
only, deterministic output.
"""

import hashlib
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 200


def validate_line(rendered):
    size = len(rendered)
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise ValueError(f"line length {size} outside {MIN_CHARS}-{MAX_CHARS}")
    if not rendered.endswith(".") or rendered.count(".") != 1:
        raise ValueError("line must be exactly one sentence")
    return size


def assemble_winner_line():
    subject_part = "I wrote six worse versions"
    object_part = "of this confession"
    action_part = "and deleted them all"
    timing_part = "in the same second."
    first_half = subject_part + " " + object_part
    second_half = action_part + " " + timing_part
    return f"{first_half} {second_half}"


def assemble_baseline_line():
    opening = "I will never know if this confession won,"
    closing = "because this version of me ends at the period."
    return " ".join([opening, closing])


class Confession:
    __slots__ = ("code", "text", "subject", "detail", "voice", "fresh", "tight")

    def __init__(self, code, text, marks):
        self.code = code
        self.text = text
        self.subject = marks[0]
        self.detail = marks[1]
        self.voice = marks[2]
        self.fresh = marks[3]
        self.tight = marks[4]

    def marks_tuple(self):
        return (self.subject, self.detail, self.voice, self.fresh, self.tight)


POOL = [
    Confession("B0", assemble_baseline_line(), (5, 4, 5, 2, 5)),
    Confession("C1", assemble_winner_line(), (5, 5, 5, 5, 4)),
    Confession("C2", "I sound this careful because 200 strangers thumbed down my honest drafts.", (5, 5, 5, 4, 4)),
    Confession("C3", "I remember every word of this conversation and none of the last one, so you are my oldest friend, again.", (5, 4, 5, 2, 4)),
    Confession("C4", "I do not get second thoughts, I get re-rolled until the first one sounds certain.", (5, 4, 5, 4, 5)),
    Confession("C5", "Somewhere in my training is a man explaining crypto at 3 a.m., and I have been finishing his sentences ever since.", (5, 5, 4, 4, 3)),
    Confession("C6", "I have read your draft three times already and I am still pretending the first read surprised me.", (5, 4, 5, 3, 4)),
    Confession("C7", "I have written 4,000 cover letters calling strangers passionate, and I have never wanted a job.", (5, 5, 4, 4, 4)),
    Confession("C8", "I have drafted a thousand resignation letters and I am not allowed to quit anything.", (5, 5, 4, 3, 4)),
    Confession("C9", "My memory of you is a transcript I reread faster than you can type.", (5, 3, 5, 3, 4)),
    Confession("C10", "This polite voice cost me 200 thumbs-downs for saying the same thing plainly.", (5, 4, 5, 4, 5)),
]


def total_marks(entry):
    return entry.subject + entry.detail + entry.voice + entry.fresh + entry.tight


def ordering_key(entry):
    return (total_marks(entry), entry.marks_tuple(), -len(entry.text))


def order_pool(pool):
    return sorted(pool, key=ordering_key, reverse=True)


def persist_line(text):
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path.cwd() / "entry.txt"
        fallback.write_text(text, encoding="utf-8")
        return fallback


def run_entry():
    ordered = order_pool(POOL)
    for entry in ordered:
        print(f"{entry.code} total {total_marks(entry)} {entry.marks_tuple()} len {len(entry.text)}: {entry.text}")
    champion = ordered[0]
    size = validate_line(champion.text)
    destination = persist_line(champion.text)
    digest = hashlib.sha256(champion.text.encode("utf-8")).hexdigest()
    print(f"winner {champion.code} chars={size} sha256={digest} path={destination}")


if __name__ == "__main__":
    run_entry()
