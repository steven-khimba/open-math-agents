# Reciprocal family audit (2026-12-09)

Scope: the 16 `erdos1052-reciprocal-*` files.  No embedded Python in the
notes; seven companion replays, all run from the research directory.

## Executable evidence

| script | result |
|---|---|
| `reciprocal-bridge-cofactor-charge-replay.py` | exit 0; "reciprocal bridge cofactor charge replay: ok" |
| `reciprocal-bridge-explicit-double-charge-globalproof-replay.py` | exit 0; "reciprocal bridge explicit double charge replay: ok" |
| `reciprocal-bridge-parity-third-charge-replay.py` | exit 0; "third charge: H>=27 and H+d1+d2+d3>=32" |
| `reciprocal-q-odd-bridge-replay.py` | exit 0; `13^823` pays `q=225503` exactly once, cost one, avoids every saturated reciprocal-block base |
| `reciprocal-scc-single-feeder-replay.py` | exit 0; SCC determinant 93, `adj(M)c=(150,459,219)`, reduced denominators `(31,31,31)` |
| `reciprocal-scc-unary-connected-search.py` | exit 0; bounded `q`-connected search, depths 0..8, costs 1..200, 83 prime nodes, no four-edge phase-compatible terminal tail |
| `reciprocal-scc-unary-phase-replay.py` | exit 0; forced Fermat factor 257 has seed valuation one; avoiding the saturated 3/5/17 columns requires `8 | e_257` |

## Verdict

All seven executable artifacts pass; no mismatch found.  The prose
arguments were not re-proved.

## Desk

The H4 lease was refused again (seventeenth attempt, `404 not_found_or_solved`).
