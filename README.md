# Tiny Checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Tuapaaas/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Tuapaaas/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel dialect) in at most 4,096
bytes of Python 3.13, standard library only. `main.py` is the whole engine.

## How it plays

- Bitboard board (black / white / kings as 32-bit masks) with precomputed
  step tables; move generation follows the referee exactly: compulsory
  captures, free choice among captures, multi-jumps continue with the same
  piece, crowning ends the move.
- Negamax alpha-beta with iterative deepening to a fixed 16,000-node budget
  per move (never a clock, so replays are deterministic), quiescence through
  every forced capture, transposition table, killer moves and a history table
  for move ordering.
- Evaluation: material (man 100, king 130) plus piece-square terms for men
  and kings and a trade bonus that grows as pieces leave the board.
- Talks to the env over HTTP (`POST /game`, `POST /move`), plays a lone legal
  move at once, and falls back to the env's own legal move list if its
  chosen move ever failed to match.

Local practice trials (trial-0, house ladder): Elo 1212 (5W/14D/5L, with wins
against the depth-8 level) at the 16,000-node cap; earlier variants scored
1161 at the 8,000-node cap and 1139 with a king value of 200.

## License

MIT — see `LICENSE`.
