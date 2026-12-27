# A linear budget for the divisor complexity of every exponent

Let `n` be unitary perfect, let `a=ν₂(n)`, and let `m` be the
number of odd prime bases in `n`. Put `Y=2^a+1`, let `S` be its
prime support, and write `s=|S|`. At every odd base `p` write

    e_p=ν_p(n),        u_p=oddpart(e_p).

Also write

    a=2^w u_2,         u_2 odd.

The result below is elementary apart from the standard Bang--Zsigmondy
primitive-divisor theorem. It does not use `abc` or a distribution
claim about primes.

## Primitive-layer budget

For every unitary perfect number,

    τ(u_2)−1 ≤ s,                                                  (1)

and

    ∑_{p odd} (τ(u_p)−1)
      ≤ ∑_{q in S}(e_q−ν_q(Y)) + ∑_{q outside S}e_q.               (2)

The right side of (2) is exactly the number of odd prime copies in
`n` supplied by odd rows, counting multiplicity. Copies supplied by
the binary row are excluded.

Suppose in addition that `n/8^a≤K`, where `K≥1`. Put

    C=∑_{q in S}ν₂(q^e_q+1).

Then [Repeat58](Repeat58.md) and [Mass59](Mass59.md) give the quantitative bound

    ∑_{p odd}(τ(u_p)−1)
      < m−s + (C+1+log₂K)/log₂3.                               (3)

Consequently

    τ(u_2)−1 + ∑_{p odd}(τ(u_p)−1)
      < m + (C+1+log₂K)/log₂3.                                (4)

For the proposed counterexample range `K=1`, this becomes

    even a:  total exponent complexity
               < m + (s+1)/log₂3
               ≤ 1.631m+0.631,

    odd a:   total exponent complexity
               < m + (2s+1)/log₂3
               ≤ 2.262m+0.631.                                  (5)

The displayed decimals are rounded upwards. Thus the sum of the
divisor counts of the odd parts of **all** exponents is linear in the
number of odd bases in any hypothetical `n≤8^a`.

Since `τ(v)≥1+Ω(v)` for odd `v`, equations (1)--(5) remain valid
with every `τ(v)−1` replaced by `Ω(v)`. In particular

    Ω(oddpart(a)) ≤ s ≤ m                                       (6)

without assuming `n≤8^a`.

## Proof of the primitive counts

Fix an odd row `p^e`, write `e=2^v u` with `u` odd, and take any
divisor `d>1` of `u`. Bang--Zsigmondy gives a prime `q` of exact
order

    ord_q(p)=2^(v+1)d.

Indeed apply the theorem to `p^(2^(v+1)d)−1`. Its exceptions do not
occur for odd `p` and `d>1`. The prime divides

    p^(2^v d)+1,

and hence divides `p^e+1` because `u/d` is odd. Different values of
`d` give different exact orders and therefore distinct recipients
within this row. This gives `τ(u)−1` primitive layers.

Across different source rows a recipient may be reused. Every chosen
layer nevertheless consumes at least one copy of its recipient in an
odd successor. The odd valuation identity says that the total number
of available copies is

    ∑_{q in S}(e_q−ν_q(Y)) + ∑_{q outside S}e_q.

This proves (2), even with arbitrary collisions and lifting.

For the binary row, every divisor `d|u_2` gives a primitive prime of
order `2^(w+1)d` dividing `Y`. The sole relevant exceptional layer is
`w=0,d=3`, where `2^6−1` has no primitive prime. Discarding one layer
uniformly proves (1). The recipients in (1) use copies supplied by 2,
whereas those in (2) use copies supplied by odd rows, so the two counts
can be added.

## Paying for reused recipients under `n/8^a≤K`

Put

    A=∑_{q in S}(e_q−ν_q(Y)),
    B=∑_{q outside S, e_q≥2}(e_q−1).

The copy count on the right of (2) is `m−s+A+B`. Moreover

    log₂V ≥ A log₂3,
    T_R  = ∑_{q outside S, e_q≥2}e_q log₂q ≥ B log₂3.

By (2) of [Repeat58](Repeat58.md) and (6) of [Mass59](Mass59.md),

    3^(A+B) ≤ V ∏_{q outside S} q^(e_q−1) < 2VH < 2^(1+C)K.

Thus A+B < (C+1+log₂K)/log₂3. Substitution in (2) proves (3).
Equation (4) follows from (1), and (5) uses C=s for even a
and C≤2s for odd a.

## A height dichotomy

Equation (6) does not bound the magnitude of `a`, but it gives a
useful exact dichotomy. If `P` is the largest prime divisor of
`oddpart(a)`, then

    oddpart(a) ≤ P^m,
    P ≥ oddpart(a)^(1/m).                                        (7)

Thus a binary exponent large relative to `m` must have either a large
power of two or a large odd prime divisor. More generally, (4) gives
the same statement simultaneously for all the odd parts `u_p`: if
their prime divisors are bounded by `B`, their product is at most

    B^(m+(C+1+log₂K)/log₂3).                                  (8)

This converts any independent upper bound on the prime divisors and
2-adic parts of the exponents into an explicit upper bound on their
heights.

## What primitive divisors cannot do

A prime exponent and a power-of-two exponent each have bounded odd
divisor complexity regardless of their magnitude. Therefore no bound
`a≤f(m)` can follow from primitive-divisor counts alone. The genuine
remaining cases are precisely those in which `a` or some `e_p` has a
very large prime factor or a very large 2-adic part. This matches the
large-prime and Fermat-layer cases treated separately in
[Fermat55](Fermat55.md), [PrimeExponentCost](PrimeExponentCost.md),
and [PhaseLayers](PhaseLayers.md).

The new contribution here is the global collision accounting in (2)
and its linear form (4): primitive recipients may coincide across
arbitrarily many rows, but every collision spends a repeated copy,
and Mass59 pays all such copies within the same `O(m)` budget.
