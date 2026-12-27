# Bounded repeated bases force a small split target and squarefree chains

Let `n>1` be unitary perfect, let `a=nu_2(n)`, and write
`X_p=p^nu_p(n)`. Let `R` be the set of odd prime bases occurring
with exponent at least two and put `r=|R|`. No upper bound on `n`,
its exponents, or its number of simple prime bases is assumed.

This note gives two unconditional restrictions. The first turns a
bound on `r` into a finite local payment. The second describes exactly
what remains after the repeated bases are removed.

## A small split target

Every split odd prime belongs to `R`. For a split prime `q`, let
`E_q` be the set of positive valuations `nu_q(X_p+1)` contributed by
odd suppliers and put

    Z_q = sum_(h in E_q) q^(-h),
    c_q = Z_q/(1+Z_q).

The whole-power gap in [WholeGap](WholeGap.md) proves, for `a>=38`,

    sum_(q split) c_q > gamma,                                  (1)

where one may take

    gamma = 3/10^12              in general,
    gamma = 1/100                when a is odd,
    gamma = 1/13000000           when a == 2 mod 4.

There are at most `r` terms in (1). Hence some repeated split prime
`q` satisfies

    c_q > gamma/r,       Z_q > gamma/(r-gamma).                  (2)

If `h` is the least member of `E_q`, geometric summation gives

    Z_q <= q^(-h)/(1-1/q) = q^(1-h)/(q-1).

Combining this with (2) yields

    q < r/gamma,
    q^h < (q/(q-1))(r-gamma)/gamma < 3r/(2 gamma).               (3)

Thus a bounded number of repeated bases forces not merely a bounded
split base, but a bounded odd prime-power payment into it. Explicitly,

| Congruence of `a` | Forced `q` | Forced payment `q^h` |
|---|---:|---:|
| arbitrary | `< (10^12/3)r` | `< 5*10^11 r` |
| odd | `< 100r` | `< 150r` |
| `a == 2 mod 4` | `< 13000000r` | `< 19500000r` |

When `r=0`, the no-splitting classification in WholeGap gives only
`6`, `60`, and `87360`. For each fixed positive `r`, (3) leaves only
finitely many triples `(q,h,q^h)` for the forced local payment. The
supplier itself can still vary.

## The simple supplier forest

Remove the vertices in `R` from the odd supplier graph and retain the
simple odd bases. Draw an edge `p -> q` when `q` divides `p+1` and
both bases are simple.

This graph is a forest directed towards smaller primes.

* A simple base has total incoming valuation one, so it has at most
  one parent among the simple bases. If it has no such parent, its
  unique supplier is `2` or a repeated base.
* Every retained edge has valuation one. A higher valuation at its
  simple target would make that target repeated.
* Along an edge, `q <= (p+1)/2 < p`. Hence there are no directed
  cycles among the simple vertices.

Call a simple vertex dirty if its successor pays at least one prime
in `R`. Let `D` be the number of dirty simple vertices. Let `M` be
the number of leaves whose successor pays no member of `R`. Every
such leaf is a simple Mersenne prime

    p=2^t-1.

The indices `t` are distinct primes and the binary valuation identity
gives

    sum_(Mersenne leaves) t <= a+1.                              (4)

In particular, the elementary lower bound for the sum of the first
`M` primes gives

    M << sqrt(a/log(a+2)).                                      (5)

Each dirty vertex supplies at least one copy at a repeated base, so

    D <= sum_(q in R) nu_q(n).                                  (6)

These estimates count actual vertices and allow one vertex to pay
several repeated targets.

## Decomposition into exact chains

Suppress every maximal run of vertices which has exactly one simple
child and is not dirty. On such a run the successor identity is
exactly

    p_i+1 = 2^(t_i) p_(i+1).                                    (7)

If `L` is the number of leaves of the simple forest, then
`L<=D+M`. In any rooted forest the number of branching vertices is
at most `L` minus the number of components. Suppressing unary
vertices therefore produces at most `2L` chain edges. Marking the
`D` dirty vertices subdivides at most `D` of them. Consequently the
whole simple graph is covered by at most

    2L+D <= 3D+2M                                               (8)

maximal clean chain segments, allowing isolated one-vertex segments.

The abundance on every clean segment telescopes. If its successive
vertices are `p_0,...,p_k`, then

    product_(i<k) (1+1/p_i) = 2^(sum_(i<k)t_i) p_k/p_0.          (9)

Thus all non-path behaviour is concentrated at branching vertices,
suppliers to repeated bases, and Mersenne leaves. Equations (5), (6),
and (8) give the unconditional global bound

    number of clean segments
      << sum_(q in R) nu_q(n) + sqrt(a/log(a+2)).                (10)

This makes precise how the prime-path arguments in [FourThree](FourThree.md),
[TwiceOdd](TwiceOdd.md), and [FiveSteps](FiveSteps.md) extend beyond a
fixed path count.

## Remaining obstruction

A bound on `r` alone does not bound the right side of (10). A fixed
repeated base may absorb arbitrarily many supplier copies through a
growing exponent, and the binary budget permits a growing collection
of Mersenne leaves. Incidence combinatorics cannot remove either
possibility.

The useful reduction is therefore the following dichotomy for fixed
`r`.

1. One of the finitely many local payments in (3) occurs.
2. Outside those repeated targets, every simple row lies on one of
   the exact chains (7), with the number of chains controlled by the
   total repeated exponents and the Mersenne-leaf budget as in (10).

To obtain finiteness from bounded `r`, a further argument must bound
the total repeated exponent sum or charge the Mersenne leaves. The
one-bit excess estimate in [Repeat58](Repeat58.md) supplies the first
bound for repeated nonseeds under a bounded-`VH` contradiction, while
the seed repeated powers and the Mersenne leaves remain the two
unrestricted parts.
