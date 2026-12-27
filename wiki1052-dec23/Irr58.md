# Rational Mersenne products and why elementary prime gaps do not yet force cost

This note tests whether the rational product obtained in
[MovingPrefix](MovingPrefix.md), together with elementary gaps between
primes, can rule out a bounded-`VH` sequence. The answer from the
present estimates is negative. The calculation below isolates the
stronger gap statement that would suffice.

Suppose

    2 <= t_1 < t_2 < ...,
    R = product_j (1-2^(-t_j)) = B/A

with `A,B` positive and coprime. In the application every `t_j` is
prime because `2^(t_j)-1` is a Mersenne prime. Put

    S_j = sum_(i<=j) t_i,
    Q_j = product_(i<=j) (2^(t_i)-1),
    d_j = A Q_j-B 2^(S_j).

The omitted tail is nonempty, so `d_j` is a positive integer. If
`k=t_(j+1)`, geometric summation gives

    1 <= d_j <= 4 A 2^(S_j-k)                              (1)

for all sufficiently large `j`. Consequently

    t_(j+1) <= S_j + log(4A).                              (2)

This is the basic rational-separation bound from [Depth](Depth.md).
The two-step recurrence there and the residue refinement in
[TwoModuli](TwoModuli.md) improve the right side in some configurations,
but it remains on the scale of a cumulative sum of earlier indices.

## The denominator obstruction

The scale `S_j` in (1) is intrinsic to this argument. The finite prefix
is the reduced dyadic rational

    Q_j/2^(S_j),

because `Q_j` is odd. Distinct prime indices also make the Mersenne
factors pairwise coprime. Thus there is no cancellation that could
replace `S_j` by the last index or by the number of indices. Applying
rational separation to a tail does not help. Dividing `R` by the
prefix puts `Q_j` into the denominator of that rational tail and has
the same logarithmic height.

It follows immediately from (1) that the following condition would
exclude rationality.

    t_(j+1) > S_j + C_A

for infinitely many `j`, where `C_A` is any fixed constant larger than
`log(4A)`. This is a superincreasing-gap condition, not an ordinary
prime-gap condition.

## Comparison with elementary prime-free intervals

The factorial construction gives an interval of `L-1` consecutive
composites

    L!+2, ..., L!+L.

At location `T` its length is only of order
`log T/log log T`. Even if one uses every such interval, its length is
far below the denominator scale forced by the rational product.

There is a second quantitative obstruction. [ScaleDensity](ScaleDensity.md)
already shows that rationality forces

    N(T) = #{j:t_j<T} >= c_A (log T)^2                       (3)

for all sufficiently large `T`. The sum of `N` distinct odd primes is
at least a constant times `N^2 log N`, by the elementary lower bound
for the `N`th prime and partial summation. Hence the cumulative index
sum below `T` obeys

    S(T) >= c'_A (log T)^4 log log T.                         (4)

The factorial gap is smaller than (4) by more than three powers of
`log T`. It therefore cannot make the next selected prime exceed the
cumulative denominator height. Bertrand's postulate supplies an upper
bound for prime gaps and gives no missing lower bound.

The same mismatch persists if the selected indices are restricted to
Mersenne-prime exponents. Their being a subset of the primes gives
prime-free intervals, but no elementary result places a sufficiently
long such interval immediately after a selected exponent. No known
elementary sparsity estimate for Mersenne primes yields a gap comparable
with the sum of all earlier selected exponents.

## Consequence for bounded `VH`

Under the stabilisation hypotheses of MovingPrefix, bounded cost gives
the rational product above. Equations (1)--(4) impose genuine density
and spacing restrictions on its Mersenne indices, but they are mutually
compatible. They do not force `VH` to grow.

A proof along this route would need at least one new input of the
following kind.

1. A separation inequality whose denominator cost is `o(S_j)`, using
   the supplier ancestry to cancel most of the prefix height.
2. A structural theorem forcing a superincreasing gap among the
   particular Mersenne indices arising from one seed row.
3. A congruence obstruction that contradicts the dense alternative
   (3), rather than a gap theorem for arbitrary primes.

The first option is the most closely tied to #1052. The odd factors
`Q_j` cannot cancel in the isolated Mersenne product, so any saving
must come from reintroducing the ancestor equations and showing that
most of `Q_j` is already represented on both sides. Rationality plus
elementary prime gaps alone cannot provide that saving.
