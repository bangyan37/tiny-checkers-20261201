# tiny-checkers-01 entry

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bangyan37/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bangyan37/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 3,964 bytes of Python: negamax alpha-beta
search with a transposition table, killer and history ordering and
a capture quiescence that searches on while a capture exists, run
to a fixed budget of 20,000 nodes a move - never a clock, so every
trial replays move for move. Compact board on the 32 dark squares,
multi-jump capture generation, and an evaluation of material (man
100, king 285), men's advancement and back-rank tables, king
centralisation, and a term that stretches a material lead as
pieces come off. A lone legal move is played at once.

## Strategy

Negamax alpha-beta over the 32 dark squares, with a transposition
table shared across the whole search and killer plus history
ordering so captures and past cut-off moves are tried first. The
quiescence is capture-only: whenever a capture exists the search
searches on, so a leaf is never a position with a jump pending.
Iterative deepening runs to a fixed budget of 20,000 nodes a move
- never a clock - so every trial replays move for move. The
evaluation is material first (man 100, king ~285), then men's
advancement and back-rank piece-square terms, king
centralisation, and a stretch term that makes a material lead
count for more as pieces come off the board.

## Local grade

Practice trial 0, graded locally with the kit's own grader:
Elo 1,223, the best of three runs (5 wins, 15 draws, 4 losses,
229 s trial). Single-trial variance is large because the house
seed is redrawn each run, so treat 1,223 as the top of a range,
not a promise.
