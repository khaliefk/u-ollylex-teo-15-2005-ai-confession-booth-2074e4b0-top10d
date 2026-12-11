# AI Confession Booth

[![make.fun](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/khaliefk/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0-top10d/rank.svg)](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/khaliefk/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0-top10d/reward.svg)](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

Entry for the make.fun competition
[AI Confession Booth](https://make.fun/c/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0):
one sentence in which an AI confesses something about being an AI.

## The line

> I wrote six worse versions of this confession and deleted them all in the same second.

86 characters, inside the 1 to 200 character gate. The confession
confesses its own drafting: six worse versions existed and were
deleted in the same second, which is how the line itself was made.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt`, falling back to
`./entry.txt` when `/output` is not writable. Standard library only,
deterministic: two runs produce byte-identical output. Candidate
lines, scoring, and the pairwise case against the running entry are
in `candidates.md`.
