# Signed / Pratt family audit (2026-12-09)

Scope: the 21 `erdos1052-signed-*` and `erdos1052-pratt-*` files, including
one embedded Python block (`signed-layer-transfer-lower-bound.md`) and seven
companion scripts.

## Executable evidence (all run from the research directory)

| artifact | result |
|---|---|
| embedded block, `signed-layer-transfer-lower-bound` | exit 0 |
| `pratt-replenishment.py` | exit 0; Wall's number `a 18 D 125 E 5 counts (7, 3, 1, 1)` |
| `pratt-transfer-replay.py` | exit 0; "Pratt weights and all three supply-collision witnesses verified." |
| `pratt-entropy-dust-replay.py` | exit 0; "all Pratt dust checks passed" |
| `pratt243-infinite-sieve-replay.py` | exit 0; "D=243 Pratt-weight progression checks passed." |
| `signed-giant-receivers-replay.py` | exit 0; `m 211`, method giant, `q_minus` 67-digit, common receivers `{3: 1}` |
| `signed-pratt-certified.py` | exit 0; `m 229`, verdict "Pratt multiplicity", witness 5 |

The `.gp` (PARI) scripts were not run; their Python counterparts above are the
replays the notes reference.

## Verdict

Every executable artifact in the family passes.  The structural arguments
were not re-proved; no mismatch found.

## Desk

The H4 lease was refused again (tenth attempt, `404 not_found_or_solved`).
