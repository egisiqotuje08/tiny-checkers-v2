# Tiny Checkers Engine

A checkers engine in at most 4,096 bytes of Python for the make.fun
tiny-checkers-01 competition.

Bitboard move generation with bulk capture detection, negamax search with
principal-variation search, transposition table, killer/history move
ordering, capture quiescence and capture extensions, repetition scoring,
and a Texel-tuned evaluation (material, piece-square tables, passed men,
trapped kings, trade term, endgame king pressure). Positions with at
most five pieces are solved by an exact deep search. Deterministic node
budgets are paced against a whole-trial node cap so every move stays
inside the 10-second limit and the 360-second trial clock; hopeless
positions are resigned to save clock for later games.

Run: `MAKEFUN_ENV_URL=<env url> python3 main.py`
