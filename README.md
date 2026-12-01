# tiny-checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/y08092369-ux/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/y08092369-ux/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun)

A checkers engine in 4,093 bytes of Python 3.13 (standard library only),
built for the make.fun bounty "The strongest checkers engine in 4 KB
of Python".

`main.py` is the whole engine. It talks to the env at `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`) and plays English draughts in OpenSpiel's
dialect: compulsory captures, multi-jumps, crowning ends the move,
40-ply no-capture draw, 400-ply cap.

How it plays: 32-square bitboards, negamax alpha-beta with a
transposition table, killer moves and a history table, captures-first
ordering, quiescence through forced captures, iterative deepening to a
fixed 13,000-node budget per move (tapered late in the game), never a
clock, so every trial replays move for move. Evaluation: material
(man 100, king 200) plus piece-square terms and a trade term.

Practice (local kit harness, shipped engine): Elo 1276, 1217 and 1198
across three practice trials (mean ≈ 1230), around the house depth-8
level (1235). No time losses; about 250 s of the 360 s trial clock.
