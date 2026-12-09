# Six-candidate family audit (2026-12-09)

Scope: the six-candidate notes, in particular
`erdos1052-six-candidate-denominator-sieve.md` and its script
`erdos1052-six-candidate-denominator-sieve.py`.

## Executable evidence

Run from the repository root (`python3 research/erdos1052/erdos1052-six-candidate-denominator-sieve.py`):
**exit 0**, the script's own assertions hold, and its final line is

    Singleton matches through denominator 253: [(253, 3548, 2, 10)]

which matches the note's claim: the first match is `h = 253`, `m = 3548`,
`k = 2`.  The script's `EXPECTED` table is byte-for-byte the table in the
note (lower bounds on `h`: `1,1,2,2,2,2 / 1,1,3,3,3,3 / 12,15,13,10,6,6 /
12,15,31,16,8,13`).

## Independent re-derivation of the block arithmetic

For the three eligible blocks and `R = 1000001/1000000`:

| block | abundance | dyadic cost |
|---|---|---|
| `G3 = (3,5,19,607,19423)` | `32768/19423` | 15 |
| `G7 = (7,223)` | `256/223` | 8 |
| `G31 = (31)` | `32/31` | 5 |

The four successive log-abundance-per-cost upper bounds
(`A(G3)R / 16`, `A(G7)R / 9`, `A(G31)R / 12`, `(2225/2224)/1`) are
`0.032687, 0.015334, 0.002646, 0.000450`, strictly decreasing as the note
claims.

## Not re-run

The exact terminal test at 16651 (`h <= 252` exclusion) and the small
group-owner tables: they need PARI/GP and the capped group intervals from
other notes.  The sieve part checked here is the part with a replay.

## Verdict

No mismatch found; the replay matches the note exactly.
