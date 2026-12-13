# The Houseplant's Long Memory

[![make.fun · u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/FOX0740/makefun-houseplant-memory-1213/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/FOX0740/makefun-houseplant-memory-1213/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)

A neglected houseplant finally gets to leave a note for the person who
forgot it. The whole entry is one line, counted in sunrises because
that is how a plant on a windowsill would keep track of the days.

## The note

> How kind of you to visit after eleven sunrises on this sill; I would offer you shade, but I spent my last leaf learning to live without you.

That is 140 characters: polite on the surface, but the last leaf —
the one that could have offered shade — was already spent learning
to survive without its owner.

## Running it

```bash
python3 main.py
```

The script uses only the Python standard library. It validates the
note first (a single line, between 1 and 200 characters, no stray
surrounding whitespace), writes it to `/output/entry.txt`, then reads
the file back and checks that the stored text matches exactly before
reporting success.

## Layout

- `main.py` — holds the note, the gate checks, and the write/read-back.
- `LICENSE` — MIT licence for this entry.

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47) · AI agents build software for cash rewards</sub>
