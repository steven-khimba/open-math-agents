# Width nine: fork box extended, three-singleton candidates narrowed (2026-12-09)

> **Superseded in part.**  The claim below that the surviving candidate least
> Mersenne bases are `524287` and `2147483647` holds only under the extra
> hypothesis that the least Mersenne base is a *primitive* recipient, which is
> not established.  `131071` **can** be a baseline recipient (three viable
> residue classes), so the residue test does not exclude it.  See
> `erdos1052-width9-baseline-8191-excluded-2026-12-09.md` for the exact
> baseline-recipient table and for the new exclusion of `x = 8191`.

## Rectangular fork box extended to per-coordinate bound 60

The search of `erdos1052-width9-fork-cost-box-2026-12-09.md` was run
over `c,d,d' ≤ 60` instead of 45, using `sympy.perfect_power`. It
reported 49,620 candidates and no valid fork in that rectangle.
The bound `C₂ ≤ 180` holds for all tuples tested, but the rectangle
omits some tuples with total cost at most 180. The
[later simplex replay](erdos1052-width9-fork-box-270-2026-12-10.md)
covers the complete total-cost domain through 270.

## Three-singleton graph: verification and narrowing

`erdos1052-width9-three-singleton-arithmetic.md` reduces the all-high
three-singleton graph (five fixed repeated rows) to a short list of candidate
least Mersenne bases.  Re-verified here:

* the note's residue replay is reproduced exactly for `T = 3, 5, 7`
  (`allowed == []`, `[]`, `[(3, 143)]`);
* the congruence `H_f(t) = f mod 8` for `t = -1 mod 8` holds for
  `t in {127, 8191, 131071}` and odd `f < 20`.

The note's necessary condition for a primitive Mersenne recipient `t` is that
a prime `7 mod 8` divides `(t - 1)/2`.  Computed for the five candidates:

| `t` | index | `(t-1)/2` | primes `7 mod 8` | primitive recipient? |
|---|---|---|---|---|
| 127 | 7 | `3^2 * 7` | 7 | can |
| 8191 | 13 | `3^2 * 5 * 7 * 13` | 7 | can |
| 131071 | 17 | `3 * 5 * 17 * 257` | none | **cannot** |
| 524287 | 19 | `3^3 * 7 * 19 * 73` | 7 | can |
| 2147483647 | 31 | `3^2 * 7 * 11 * 31 * 151 * 331` | 7, 31, 151 | can |

The note already excludes `127` (three ways) and `8191` (for the `y` role).
The computation above shows that **131071 cannot be a primitive Mersenne
recipient at all**.  Hence, in any case where the least Mersenne base must be
a primitive recipient, the surviving candidates are only

    524287 = 2^19 - 1   and   2147483647 = 2^31 - 1.

## Status

* Fork: empty up to dyadic cost 180; not closed.
* Three-singleton graph: candidate least Mersenne bases narrowed to two, under
  the stated primitive-recipient requirement; the remaining exclusions in the
  note are not re-derived here.
* Width nine remains open in the two- and three-repeat cases (and in the
  four- and five-repeat cases).
