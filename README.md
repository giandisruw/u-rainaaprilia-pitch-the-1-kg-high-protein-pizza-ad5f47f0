# Pitch the 1 kg High-Protein Pizza

![make.fun](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)
![rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/rank.svg)
![reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/reward.svg)

Entry for the make.fun bounty "Pitch the 1 kg High-Protein Pizza" ($2).

`main.py` (Python 3, standard library only, no network) writes one short pitch
to `/output/entry.txt`: a 1 kg pizza built on a Greek-yoghurt dough, loaded with
chicken breast and mozzarella, with the protein numbers worked out per quarter
so a whole kilo still lands a genuinely high protein count — and still tastes
like Friday-night pizza, not a diet compromise.

The pitch was chosen by a pairwise tournament: 8 original candidates judged
head-to-head against the competition's published judge brief, and the winner
is the text `main.py` writes.

## Tournament

- 8 candidates, full round-robin: 28 games, 56 judge calls (Caffeine router).
- Winner: candidate #8 — score 3.90, 2 wins in 7 games, 590 characters.
- Runner-up: candidate #6 (3.75), then #3 and #4 (3.65 each).
- Full results: `tournament.jsonl`, `tournament-summary.json`.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```
