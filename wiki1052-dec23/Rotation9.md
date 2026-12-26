# Degree growth on paths from the binary power

Assume [Mixed9](Mixed9.md) and its geometric inputs. Take an
ultralimit of unitary perfect numbers with a=ν₂(n) tending to
infinity and log₂ rad(n)/a bounded by C. Suppose the radical is
tight, so the positive limiting base rates b_v=lim log₂ v/a sum
to the entire limiting radical rate. No bound on log n is assumed.
Use visible odd primes reachable from P=2^a in finitely many
visible steps. Each has fixed exponent e_v and H_v=e_v b_v.

Every such v has a least positive integer N_v such that

    v = f_v(2^floor(a/N_v)),       f_v ∈ k[X],       d_v = deg f_v,

where k denotes the small-height field at scale a. The polynomial
has nonzero constant term and d_v=N_v b_v. The degree is measured
before any common change of variables for an edge.

There is a probability distribution on infinite simple paths from
P with the following property. For every s>2, almost surely

    Σ_{u→v along the path after P} (d_u d_v)^(−s) < ∞.                (1)

Thus even arbitrarily large and unrelated subdivisions cannot
keep the degrees bounded. Among the first L odd steps all but
o(L) have d_u d_v > L^(1/2−ε) for each fixed 0<ε<1/2. At least
(1/2−o(1))L vertices then have degree over L^(1/4−ε). The same
holds for the natural walk allowing repeats.

## Why a single variable suffices

By [Mixed9](Mixed9.md) with E=D=0 all these primes belong to K=k(U).
In the Laurent description over a finite multiplicative basis of
U modulo k*, v divides P+1 at the first step, since its integer
cofactor also belongs to K. In that lattice choose the primitive
direction t of P, so P=c t^m, c in k*, m positive, and take t
positive. The ratio t/2^floor(a/m) belongs to k since its m-th
power is small. A Laurent divisor of a polynomial in t is, up to
a monomial unit, a polynomial in t with nonzero constant term,
by adding coordinate widths in every other variable.

Write v=w f(t), (P+1)/v=w^(-1) g(t), with f(0)g(0) nonzero and
small coefficients. All terms of either collected expression have
denominator of log o(a) by the finite-place interpolation bound
of [PrefixTorus §4](PrefixTorus.md) applied to an integer.
In particular the terms w f(0) and g(0)/w do. Hence w and its
inverse have small denominator, so w is small. Repeat with
u^e_u+1 in place of P+1, enlarging the lattice to include the
previous coordinate and the new prime and cofactor. The old
coordinate is a positive power of the refined direction times
a small positive scalar. The nonzero constant term persists
because all polynomials along the path are strictly positive
on the nonnegative axis, by the product and positive leading
coefficients as in [ThirdReturn](ThirdReturn.md).

## A rotation bound for a single edge

Let m be the actual order of u modulo v. It is fixed in the
limit since it divides 2e_u. Then

    r = N_u/gcd(N_u,N_v) ≤ 2d_u,       φ(m) ≤ r d_v ≤ 2 d_u d_v.    (2)

Indeed set l=lcm(N_u,N_v), j=l/N_u, r=l/N_v. In the common
variable X=2^floor(a/l) we have u=F(X^j), v=G(X^r) with small
coefficients and degrees d_u,d_v for F,G. The polynomial G(X^r)
divides Φ_m(F(X^j)) over k. It is irreducible since v is prime
and every positive-degree factor would have a positive rate
and small denominator. A Bézout identity in case of coprimality
would make v divide a nonzero integer of log o(a) after clearing
denominators.

Specialise to an actual rational-coefficient identity along the
ultrafilter with leading and constant terms nonzero. For any
complex root α of G(X^r), the value F(α^j) has order m, hence
φ(m)≤r d_v by its field degree. Since j and r are coprime the
points α^j ζ, ζ^r=1, all map under F to numbers of absolute
value one. On the circle |z|=|α^j|=R the condition is

    z^d (F(z) F(R²/z) − 1) = 0,       d=d_u.

This polynomial has degree 2d with nonzero leading coefficient
because F is real and F(0)≠0. The r points are distinct, proving
(2). This step is elementary.

## Conservation and summation

Give an edge its full limiting weight w_uv=ν_v(u^e_u+1)b_v and
use the analogous valuation at P. Each reached row sends exactly
H_u, and P sends one. Indeed outside finitely many visible
recipients the remaining support can be made arbitrarily small
in radical rate by tightness. For any fixed row its shift is a
polynomial in a single subdivision with nonzero constant term.
Each distinct irreducible factor has negligible repeated part
by the saturated marked line computation of [Path4](Path4.md).
Its evaluated denominator costs o(a). Thus the omitted weight
is bounded by the omitted radical rate times a fixed maximum
polynomial multiplicity plus o(1). This also disposes of 2.
Total incoming weight at any odd vertex is at most H_v by
unitary perfection, with no equality needed.

One may first cancel all finite simple directed cycles in a
countable enumeration, subtracting the minimum current edge
weight on each. There are no cycles through the source. Limits
preserve the local incoming upper bound by the remaining outgoing
sum J_v, by summability at each vertex. Alternatively take the
uncancelled weights. Follow outgoing edges proportionally to
their remaining weights. A zero-outflow vertex has no input.
By induction the expected cumulative visits through any time at
v are at most J_v, since the source injects one unit just once
and the incoming sum is at most J_v. Consequently each edge has
expected traversals at most w_uv. Cancellation gives simple paths.

For each fixed u and m, all payments of order m together cost at
most φ(m)b_u, by divisibility into Φ_m(u) and its log size.
Here the visible primes exceed the fixed integer 2e_u, so the
cyclotomic factors are disjoint at those primes. Thus the
expected sum in (1) is at most

    2^s Σ_u b_u Σ_{m≥1} φ(m)^(1−s) ≤ 2^s C Σ_{m≥1} φ(m)^(1−s).

The last series converges for s>2 by its Euler product, since
the terms with prime-power argument p^j equal
((p−1)p^(j−1))^(1−s). This proves (1), simultaneously by a
countable sequence of s decreasing to 2. Choose s with
s(1/2−ε)<1 for the frequency statement. Each large product
requires a large endpoint, and an endpoint covers at most two
steps. Nothing here excludes arbitrarily high degrees.

## Nearly linear products on the natural walk

For the uncancelled walk the exponent 1/2 for the product improves
to **1**. For every ε in (0,1), almost surely all but o(L) of the
first L odd steps have

    d_u d_v > L^(1−ε).

In fact the exceptional count is O(L^(1−ε/2)). Work at dyadic L,
with threshold M=(2L)^(1−ε), so intermediate lengths follow by
monotonicity. For u with e_u≤L⁴, (2) bounds the total exceptional
outgoing weight by 2M τ(2e_u) b_u, where τ counts divisors.
This contributes O(C M L^(ε/4)) in expectation over the whole
walk by the occupation estimate. Here τ(n)=O_δ(n^δ) for every
δ>0, by bounding j+1 by p^(δj) for sufficiently large p and
absorbing the finitely many remaining prime constants.

For e_u>L⁴ the conditional probability of an exceptional next
step is at most 2M τ(2e_u)/e_u = O(M/L³), taking δ=1/4.
This uses the original outgoing weight H_u. Over L steps it
costs O(M/L²). Markov's inequality at L^(1−ε/2) now gives a
summable bound along the dyadic sequence, proving the assertion.
This improvement need not hold after deleting cycles.

Also Σ b_v over visits has expectation at most Σ H_v b_v ≤ C²
since the line inequality gives H_v≤C. For any summable sequence
of positive terms only o(L) among the first L can exceed 1/L,
by first removing a fixed prefix and then using its remaining
tail sum. Thus on at least (1/2−o(1))L visits we have both

    d_v > L^(1/2−ε),        N_v > L^(3/2−ε).

[Exact tests](check_rotation9.py) and [output](rotation9.log)
cover 537 polynomial divisors, including 162 nontrivial rotations.
Equality r=2d is possible for polynomial data. For instance
F=(1+X)/2 maps the two roots of X²+3 to primitive sixth roots.
These checks do not establish that the data arise in a unitary
perfect number or verify the geometric inputs.
