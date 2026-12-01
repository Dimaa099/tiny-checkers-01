# Tiny Checkers — 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Dimaa099/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Dimaa099/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python: an English-draughts engine
in a single `main.py` (3,927 bytes) that plays the house ladder through the
make.fun env. Alpha-beta with PVS, transposition table, killer moves and a
capture-only quiescence search under a fixed 5,500-node budget per move —
fully deterministic (no clock, no unseeded randomness), so every trial
replays move for move.

## Engine

- Board: 32 dark squares, forced captures, multi-jumps, crowning ends the move.
- Search: iterative deepening, alpha-beta with principal-variation search,
  transposition table, killer-move ordering, MVV capture ordering.
- Evaluation: material (man 100, king 175), accelerating advancement and
  centre piece-square terms, back-rank guard bonus, king centrality, and a
  trade term that grows the material lead as pieces come off.
- Budget: 5,500 nodes a move (measured ~100–120 s of the 360 s trial clock
  across 24 games locally).

## Local results (practice trials, kit env + scorer)

| instance | Elo | W/D/L |
|---|---|---|
| trial-0 | 1144 | 5/13/6 |
| trial-1 | 979 | 5/17/2 |
| trial-2 | 1028 | 3/15/6 |

Move generation verified move-for-move against the env referee over random
games (0 mismatches), and perft from the start position is 7/49/302/1469/7361.

## Run it

`main.py` is the whole engine: Python 3.13, standard library only. It reads
`MAKEFUN_ENV_URL` and plays every game of the trial through `POST /game`
and `POST /move`.
