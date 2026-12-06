# 4 KB checkers engine

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![live rank](https://make.fun/badge/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![live rank](https://make.fun/badge/tiny-checkers-01-run-20261201/luckyyesno/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![live reward](https://make.fun/badge/tiny-checkers-01-run-20261201/luckyyesno/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Entry for the make.fun bounty [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).

An English draughts (8x8 checkers, OpenSpiel dialect) engine in a single
`main.py` of at most 4,096 bytes, Python 3.13 standard library only. It plays
a whole trial through the make.fun env at `MAKEFUN_ENV_URL` (POST /game,
/move, /resign).

How it plays: negamax alpha-beta with iterative deepening under a fixed node
budget (never a clock, so replays match), a transposition table, capture
quiescence, and an evaluation of material (man 100, king 175), advancement
and centre piece-square terms, home-rank guards, and an endgame term that
amplifies a material lead as pieces come off. It models the 40-ply
no-capture draw rule inside the search and plays a lone legal move at once.

The env client loop is adapted from the competition kit's MIT starter
template; the move generator, evaluation and search are original to this
entry.

License: MIT (see LICENSE).
