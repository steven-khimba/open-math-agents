# `3^19`: Fermat-prime phase-index progressions (2026-12-10)

Let the binary exponent be `a=2^T u`, where `u` is odd, and suppose the
unique repeated odd prime power is `3^19`.  If

```text
F_T = 2^(2^T)+1
```

is prime, then no candidate exists when `T` is divisible by one of

```text
3, 4, 5, 7, 11, 23, 58, 82, 83, 106.
```

These are ten infinite progressions in the *phase index* `T`, conditional
only on `F_T` being prime.  The first five progressions come respectively
from auxiliary odd-divisor indices `7,5,31,127,23`; exact order calculus
adds the last five through indices `47,59,83,167,107`.

Replay all ten against the existing exact collision ledger with

```text
python3 -u -B experiments/h2_3e19_fermat_prime_index_progressions.py
```

## Why the reduction is valid

Because `u` is odd, the prime `F_T` divides `2^a+1`.  In a candidate it is
a simple row: if its seed valuation exceeded one, simplicity would already
fail, and the sole repeated odd prime is 3.  Its successor is

```text
F_T+1 = 2 * (2^(2^T-1)+1).
```

Take a phase-zero odd-divisor certificate from
`experiments/reports/h2_3e19_divisor_progressions.json`, with auxiliary
index `d`.  Put `s=ord_d(2)`.  If `s` divides `T`, then

```text
d | 2^T-1.
```

Both integers are odd, so the quotient `(2^T-1)/d` is odd and hence

```text
2^d+1 | 2^(2^T-1)+1.
```

Every prime seed in the saved `d`-certificate is therefore supplied by the
simple row `F_T`.  The certificate's forced successor paths then collide
with the fixed `3^19` closure exactly as they did when the same seeds came
from the binary row.  Their source is irrelevant to the capacity collision.

## Complete reduction of the current ledger

The replay computes `ord_d(2)` for all 43 phase-zero entries of the existing
ledger, then removes any order divisible by a smaller recorded order.  The
complete divisibility-minimal set is

| `s=ord_d(2)` | witness `d` |
|---:|---:|
| 3 | 7 |
| 4 | 5 |
| 5 | 31 |
| 7 | 127 |
| 11 | 23 |
| 23 | 47 |
| 58 | 59 |
| 82 | 83 |
| 83 | 167 |
| 106 | 107 |

The script independently replays the ten selected collision certificates,
checks every seed congruence `2^d=-1 (mod q)`, checks the exact orders, and
derives the minimal set from all 43 ledger entries.  Inclusion-exclusion
gives exact natural density

```text
14642163 / 20538931 = 0.712898008...
```

for the union of excluded phase indices.  Thus the result covers just over
71.28% of positive integers `T`, interpreted conditionally at those `T` for
which `F_T` is prime.

## Boundary of the result

This does not assert that any further Fermat primes exist.  It also does not
apply when `F_T` is composite: then its prime factors are rows, but the
composite integer `F_T` itself is not a row, so one cannot use `F_T+1` as a
successor.  A composite `F_T` in a candidate must at least be squarefree,
since any squared prime factor would create another repeated odd row, but
that necessary shape condition alone gives no uniform exclusion.
