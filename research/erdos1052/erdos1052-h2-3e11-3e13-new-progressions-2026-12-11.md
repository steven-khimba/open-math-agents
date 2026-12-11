# New divisor-progression exclusions for the open `3^11` and `3^13` phases (2026-12-11)

This advances five-stream-plan step 2.  It adds **314 new infinite-progression
exclusions** for the two still-open unrestricted-`a` configurations.  All 314
certificates pass the existing independent verifier.  Nothing here closes
either configuration globally.

Reproduce and verify with

```text
python3 -B experiments/h2_3e11_3e13_new_progressions.py
python3 -B experiments/h2_fermat_partial_collisions.py \
    experiments/reports/h2_3e11_3e13_new_progressions.json
```

The ledger is `experiments/reports/h2_3e11_3e13_new_progressions.json`.

## What was already open

The [exact seed probe](erdos1052-h2-3e11-3e13-probe-2026-12-10.md) excluded all
`1 <= a <= 256` and all phases in the table `T` except `{1,3}` for `3^11` and
except `{3}` for `3^13`.  Consequently these four phase families had no
infinite-phase exclusion and no divisor-progression ledger at all:

| repeated part | open phase | binary exponent shape |
|:---|:---:|:---|
| `3^11` | `t=0` | `a` odd |
| `3^11` | `t=1` | `a = 2u`, `u` odd |
| `3^11` | `t=3` | `a = 8u`, `u` odd |
| `3^13` | `t=0` | `a` odd |

Phase `t=1` for `3^13` is already excluded by the phase witness (root `5`,
collision at `19`), and phase `t=3` for `3^13` already has two
[divisor ladders](erdos1052-h2-3e13-phase3-divisor-ladder-2026-12-10.md)
[extended](erdos1052-h2-3e13-phase3-large-factor-ladder-2026-12-10.md).  Both
are deliberately left untouched.  No original ledger contains an `e=11` or
`e=13` record, so every certificate below is new.

## Method

For a fixed phase `t` and an odd prime `d`, let `m = 2^t d`.  A prime `q` with
`2^m = -1 (mod q)` is a compulsory simple binary seed root whenever `d | u`
in `a = 2^t u` with `u` odd, since then `u/d` is odd and `2^a = -1 (mod q)`.
The bounded search looks for such roots among `q = 2m k + 1` (the necessary
form for a prime divisor with even order of 2) and keeps at most six roots per
`d`.  Starting from the compulsory root and the fixed `3^e+1` core, the
replay follows only exact divisibility edges until a simple prime is demanded
twice or 3 is demanded more than `e` times.  Each resulting record has the
ledger shape already checked by
`experiments/h2_fermat_partial_collisions.py`:

```text
{e, phase, seeds:[q], odd_divisor:d, edges:[[source,target,weight],...], collision:p}
```

The existing verifier re-proves each seed prime, the congruence
`2^(2^t d) = -1 mod q`, every edge divisibility `value % target**weight == 0`,
and the over-capacity demand at the collision.  The search is a discovery hint
only; no certificate is accepted unless this verifier accepts it.

## Result

| repeated part | phase | new exclusions | prime index range | collision recipients |
|:---|:---:|---:|:---|:---|
| `3^11` | `t=0` | 66 | odd primes `17..997` | `5,7,11,17,41,67,83,331` |
| `3^11` | `t=1` | 110 | odd primes `3..997` | `5,7,11,13,17,19,37,41,67,83,331` |
| `3^11` | `t=3` | 59 | odd primes `3..971` | `5,7,17,19,23,43,67,83,331` |
| `3^13` | `t=0` | 79 | odd primes `11..997` | `5,7,11,13,17,19,41,103` |
| **total** | | **314** | | |

Each row excludes every `a = 2^t d m` with `m` odd for the listed prime `d`.
The largest certified root is `26321153` at `e=11, t=3, d=719`; the longest
witness has 19 edges.

Representative exact certificates:

* `3^11`, `t=3`, `d=3`: root `97 | 2^24+1`; `97+1 = 2*7^2` gives two copies
  of simple `7`, so every `a = 24m` (`m` odd) is excluded.
* `3^11`, `t=1`, `d=3`: root `13 | 2^6+1` forces `7` via `13+1`, while the
  fixed core forces `7` via `3^11+1 -> 661 -> 331 -> 83 -> 7`.
* `3^13`, `t=0`, `d=11`: root `683 | 2^11+1` forces `19` through
  `683+1 = 2^2 * 3^2 * 19`, duplicating the `19` forced by
  `3^13+1 -> 398581 -> 19`.
* `3^11`, `t=0`, `d=17`: root `43691 | 2^17+1` forces `331` through
  `43691+1`, duplicating `661 -> 331` in the fixed core.

## Verification record

At `2026-12-11` the generator and the unchanged existing verifier reported

```text
Verified and wrote 314 new progression certificates.
Counts by phase: {'e=11,t=0': 66, 'e=11,t=1': 110, 'e=11,t=3': 59, 'e=13,t=0': 79}
Ledger: experiments/reports/h2_3e11_3e13_new_progressions.json
```

```text
Verified 314 index certificates
```

No existing ledger, H1 file or `UniformBound.lean` was modified.

## Remaining gap

Among the 167 odd primes `d <= 1000` in each targeted phase, the uncovered
counts are 101 (`3^11,t=0`), 57 (`3^11,t=1`), 108 (`3^11,t=3`) and 88
(`3^13,t=0`).  Some are genuinely rootless in the bounded search, others have
a certified root whose successor closure did not reach a collision within the
witness horizon; all of them, and every `d > 1000`, remain open as
progressions.  The `3^13, t=3` phase is untouched and still stalls at the
first untreated odd index `u=241`, where the 1,920-bit cyclotomic cofactor is
known composite but has no certified auxiliary root.  These exclusions provide
no upper bound on `a`.  Closing any phase needs either an exhaustive table of
prime divisors of `2^(2^t d)+1` with colliding successors or a uniform theorem
controlling the successor of a primitive divisor, exactly the missing input
identified in the earlier ladder notes.
