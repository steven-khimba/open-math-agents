# Small family audit (2026-12-09)

Scope: the 8 `erdos1052-small-*` files.  `small-binary-transfer.py` was
already verified in the compressed-suppliers audit; the other two
companions were run now.

## Executable evidence

| script | result |
|---|---|
| `small-sole-core.py` | exit 0; for core `5^4` any further case requires `a = 2 mod 4` and `gcd(a,15) = 1`; excluded `4 | a` in 253 states, horizon 3219 |
| `small-split-transfer.py` | exit 0; transfer 125 all phases close, sole solution `146361946186458562560000`; `Solutions: [(3, 90), (125, 146361946186458562560000)]` |

The split-transfer solution pairs `(3, 90)` and `(125, Wall's number)` agree
with the four-row transfer range table (`3 -> 90`, `125 -> Wall`).

## Verdict

Both executable artifacts pass; no mismatch found.  Prose arguments were
not re-proved.

## Desk

The H4 lease was refused again (twenty-first attempt, `404 not_found_or_solved`).
