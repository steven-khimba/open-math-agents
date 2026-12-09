# Mersenne family audit (2026-12-09)

Scope: the 7 `erdos1052-mersenne-*` files (`budget-charge-sites`,
`prime-power-layers`, `terminal-prime-index-cost` notes plus the cycle
scripts).  No embedded Python in the notes.

## Executable evidence

| script | result |
|---|---|
| `mersenne-cycle-mod641.py` | exit 0; cycles `[(1,1,127,1),(1,1,255,1),(1,1,383,1),(1,1,511,1),(1,1,639,1),(33,33,639,639)]` |
| `mersenne-cycle-scan.py` | exit 0; the `q`-row exclusion (`q=H_e(7)`, `q+1=2^c`, `e=7 mod 8`, `7^e+9=2^(c+3)` forces `c=2 mod 4`, impossible for odd prime `c`); explicitly "No conclusion beyond d<=127 is asserted." |

The `.gp` scripts were not run; the Python scripts above are the replays.

## Verdict

Both executable artifacts pass; no mismatch found.  The prose arguments
were not re-proved.

## Desk

The H4 lease was refused again (fifteenth attempt, `404 not_found_or_solved`).
