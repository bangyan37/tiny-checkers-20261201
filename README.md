# tiny-checkers-01 entry

A checkers engine in 3,964 bytes of Python: negamax alpha-beta
search with a transposition table, killer and history ordering and
a capture quiescence that searches on while a capture exists, run
to a fixed budget of 30,000 nodes a move - never a clock, so every
trial replays move for move. Compact board on the 32 dark squares,
multi-jump capture generation, and an evaluation of material (man
100, king 285), men's advancement and back-rank tables, king
centralisation, and a term that stretches a material lead as
pieces come off. A lone legal move is played at once.
