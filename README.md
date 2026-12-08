[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/rohmatnur103/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/rohmatnur103/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — strongest engine in 4 KB of Python

A deterministic alpha-beta checkers engine in a single `main.py`
(3,902 bytes), stdlib only, no network, no randomness, no model calls.

- Compulsory captures, multi-jumps, crowning ends the move,
  English draughts on the 32 dark squares, Black moves first.
- Negamax alpha-beta with iterative deepening (depths 1-8) under a
  fixed node budget (12,000 nodes a move), transposition table with
  bounds, killer moves + history ordering, capture-only quiescence
  to depth 8, and an evaluation with piece-square terms, back-rank
  guard, 7th-rank bonus and endgame scaling.
- Never searches to a clock: every move is decided by the node
  budget, so play is fully deterministic and well under the
  10-second per-move limit (about 0.2-0.3 s a move).

## Run

The engine talks the kit's env protocol over HTTP:

```sh
python3 main.py
# with MAKEFUN_ENV_URL=http://127.0.0.1:8080
# and MAKEFUN_TRIAL_SEED=<seed>
```

Locally it plays legal games against the kit's practice env
(`program/env/server.mjs`): 24-game practice trial, 3 won, 10 drawn,
11 lost, no time losses, scorer Elo 977 (first version) — the
tuned version in this repo finished the same trial with no
clock losses.

## Files

- `main.py` — the whole engine (3,902 bytes)
- `LICENSE` — MIT
- `.makefun/owner.json` — owner wallet
