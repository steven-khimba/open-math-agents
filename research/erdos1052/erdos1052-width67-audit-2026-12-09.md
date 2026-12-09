# Width-6 / width-7 audit (2026-12-09)

Scope: the 14 `erdos1052-width6-*.md` and `erdos1052-width7-*.md` notes.
Method: run every executable block and companion script; re-check the
concrete arithmetic.

## Embedded code

Only `erdos1052-width7-fixed-triple.md` contains Python blocks (3).  They
were concatenated in order and run from the research directory: exit 0,
every assertion holds.  The other 13 notes carry no executable code.

## Companion scripts

| script | referenced by | result |
|---|---|---|
| `erdos1052-width7-mersenne-chain.py` | `width7-mersenne-chain` | PASS: for `d in {17,19,31}` (Mersenne primes) it checks the lifts and 95 small exponents |
| `erdos1052-two-anchor-binary-gaps.py` | `width6-transfer-bound` | PASS: gap at `3/2` verified (66 states, horizon 798) and at `27/16` (257 states, horizon 480) |

## Arithmetic spot-checks

- The odd-exponent repeated-prime mass bound `sum_{r in R} 1/r > 913/10000`
  (for odd `a >= 11`) is not replayed here; on the known solutions
  `R = {3}` or `{5}` and `1/5 = 0.2 > 0.0913 = 913/10000`, consistent.
- The two-anchor gaps are exactly those quoted in the README
  (`3/2` and `27/16`).

## Verdict

All executable evidence in the width-6/7 family passes.  The prose case
analyses were not re-proved; no mismatch was found in anything checkable.
