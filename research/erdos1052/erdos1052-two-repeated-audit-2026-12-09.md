# Two / repeated family audit (2026-12-09)

Scope: the 34 `erdos1052-two-*` and `erdos1052-repeated-*` files.  Twelve
companion scripts; two were verified earlier this session
(`two-anchor-binary-gaps` in the width-6/7 audit, `two-receiver-replay` in
the project replays), and the ten below were run now.

## Executable evidence

| script | result |
|---|---|
| `repeated-mersenne-exclusion-check.py` | exit 0; exact boundary and monotonic-factor checks passed |
| `two-adic-skeleton-replay.py` | exit 0; skeleton example verified |
| `two-arm-abundance.py` | exit 0; `3^1000` excluded in 3 states, horizon 14 |
| `two-core-terminal-cap.py` | exit 0; 304 complete seeds, no solutions in the box |
| `two-primary-chain-census.py` | exit 0; Solutions `[6, 60, 90, 87360]` |
| `two-row-exchanges.py` | exit 0; certified primes 8749 |
| `two-row-modular.py` | exit 0; base 3 gives only `T=27`; every other Mersenne exponent `h` is at least 353 and `1 mod 32` |
| `two-small-repeats.py` | exit 0; counts by repeated prime power `{121: 4, 169: 15, 289: 1, 361: 4, 841: 1, 1331: 10, 1369: 1, 1681: 2, 4913: 1, 12167: 2}` |
| `two-square-supplier-replay.py` | exit 0; `p = 65537`, 32 candidates, rejections `{'no second supplier to the larger square': 496}` |
| `two-tail-seed-order-obstruction-new.py` | exit 0; two-tail seed-order obstruction verified |

The two-chain census reproducing exactly `[6, 60, 90, 87360]` agrees with the
note's classification.

## Verdict

All ten executable artifacts pass; no mismatch found.  Prose arguments were
not re-proved.

## Desk

The H4 lease was refused again (nineteenth attempt, `404 not_found_or_solved`).
