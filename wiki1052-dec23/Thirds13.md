# A full unit of radical survives deletion at large exponent 2-parts

Use the conditional field, height and abc inputs of [Fork12](Fork12.md).
Write a=ν₂(n) for a unitary perfect number and h_q=2^ν₂(ν_q(n))
for each prime base. Assume as a→∞ that ν₂(a)≠1 and the least
prime divisor of a other than 2 and 3 tends to infinity, with the
empty minimum interpreted as infinity. There is **no restriction
on the power of 3 dividing a**. For example a=3^j or a=12·3^j
is allowed. Take the absolute H from Fork12. After deleting
**any fixed number k of prime bases with h_q>H**, the remaining
bases satisfy

    Σ log₂ q ≥ (1−o(1))a.                                          (1)

Let T_k be the sum of log₂ q outside the k largest bases, divided
by a. For every fixed 0<δ<1, if T_k≤1−δ there is an odd q among
those k bases reached from 2 in at most k payments, with

    h_q≤H,     log₂ q ≥ (2δ/3−o(1))a.                               (2)

With bounded tight radical the sum of visible base rates with
h_q≤H is at least one, and for a=3^j there must be **infinitely
many distinct** such visible primes in the limiting sequence field.
No size cap is assumed in (1) or (2).

## A quadratic starting polynomial

Use [Tower12](Tower12.md), but start with F₀(X)=(X²−X+1)/D₀
for positive odd D₀, retaining F_{j+1}=(F_j^h_j+1)/(2D_{j+1})
for arbitrary positive odd D_{j+1}. All h_j through h=h_i are
powers of two at least four. Exactly the same stopping tests
as there suffice for irreducibility over ℚ of

    F_i(2^b X^N)^h+1       for all b≥0 and N≥1.                       (3)

Write F_i(X)=G(X²−X+1), with G of degree d=∏_{j<i} h_j.
Let ζ be primitive of order 2h, K=ℚ(ζ), and G(W)=ζ.
The inverse valuation computation in Tower12 gives
t=ν₂(W−1) strictly between zero and one with reduced denominator
hd. Indeed the last operation is multiplication by D₀, which
preserves the order of the difference from 1. Thus E=ℚ(W)
has degree hd and its completion at 2 has absolute ramification
index hd. In particular [E:K]=d.

The equation α²−α+1=W has discriminant 4W−3. Its norm
from E to K is a nonzero rational multiple of G(3/4)−ζ,
by evaluating the degree-d minimal polynomial. The absolute
norm is therefore a rational square times

    A^h+B^h,       A/B=G(3/4)>0

because h is even. This is not a square by
[Fermat's descent for two fourth powers, Theorem 3.1](https://kconrad.math.uconn.edu/ross2007/descent.pdf#page=5)
applied to A^(h/4),B^(h/4). Consequently the quadratic is
irreducible over E, giving the full degree 2hd.

At the chosen dyadic completion the quadratic instead splits,
since the reduction X²−X has two simple roots. Choose the root
reducing to zero. Then ν₂(α)=t by α(α−1)=W−1. Its order
in the integral valuation is odd and remains odd after dividing
by 2^b, since the local index is hd. Thus α/2^b is not a square
in ℚ(α). That field contains a square root of −1, excluding
the exceptional −4 fourth powers too. For odd primes take
the norm to K exactly as in Tower12. It is a nonzero rational
multiple of F_i(0)−ζ because the degree over K is now 2d.
The constants F_i(0) are unchanged from the linear start.
The same odd-power obstruction and binomial criterion prove (3).

## Simultaneous accounting

Work on a witnessing ultrafilter. If T_k or the proposed remaining
sum in (1) is bounded on scale a, the full radical rate is bounded
by [Escape8](Escape8.md#a-local-cut-and-a-global-tail). Write Δ
for its diffuse part, and use the initial small-support field K₀
of [Mixed9](Mixed9.md). Pass to fixed ν₃(a)=l or ν₃(a)→∞,
writing l=∞ in the latter case. By [Diffuse10](Diffuse10.md#the-exact-list-of-possible-concentrated-contributions)
the binary factors at positive rates are indexed by

    j=0,…,l−1:  X²−X+1 at X=2^(a/3^(j+1)),     w_j=2/3^(j+1),
    j=l finite: X+1 at X=2^(a/3^l),             w_l=1/3^l.

These are actual divisors of 2^a+1 and the weights sum to one.
They are irreducible on every fixed subdivision under the
substitution for that variable by the factorisation in
[CompositeStrip](CompositeStrip.md#all-irreducible-factors-including-the-split-at-two)
used by Diffuse10. Indeed any fixed odd prime in the residual
exponent must be 3, already in the sixth-root order at a
quadratic start, and the final linear start has no such prime.

For each j, if the starting value has no visible prime divisor
in K₀, record it as a missing factor. Otherwise the polynomial
argument of Fork12 gives one prime of full rate w_j, with
negligible cofactor. If its exponent 2-part is ≤H record that
prime as terminal. Otherwise apply (3), or Tower12 for the
linear start, and repeat with the shift q^h_q+1. Every prime
of this value belongs to n. A realised step has odd D_{i+1}
as in Tower12 and multiplies the rate by h_q≥4. Thus each
chain stops in finitely many steps by bounded radical.

The rates encountered on chain j are w_j times powers of two.
Across different quadratic starts their ratios cannot be one,
by the different 3-orders. The last quadratic and the final
linear start, if present, have the same 3-order. To exclude a
collision in this case, work in their common variable X. Every
quadratic-start continuation has a dyadic unit root (choose
the lift reducing to one above), whereas all linear-start
continuations have strictly positive root valuation by Tower12.
The linear start itself has only unit roots, whereas a quadratic
continuation also has a positive-valuation root. The two initial
polynomials are coprime. A linear continuation cannot coincide
with the quadratic start either. These tests persist on common
refinements by applying the same affine transformation of
valuations to both root sets. All comparisons use irreducibility
and hence give coprimality. Within each chain the rates strictly
increase. Distinct realised primes therefore cannot be reused,
and all missing polynomials are pairwise coprime on any common
refinement. Common prime divisors of their values have negligible
log weight by the small nonzero resultants.

For any finite selection of missing factors their combined
distinct radical rate equals the sum of their rates. Mark their
roots together with zero and infinity on the common binary line,
using the moving-coefficient argument of Packet12. Their
constant terms are nonzero and the marks reduced and disjoint.
They lie in K₀ and have no visible prime divisors belonging to
K₀. By [the simultaneous charge](Diffuse10.md#paying-once-for-all-shifts)
their full rate is paid by Δ. Take the supremum over finite
selections. Thus

    Δ + Σ_{terminal q} b_q ≥ Σ_j w_j = 1,                          (4)

where b_q=lim log₂ q/a. Each missing or terminal rate is at
least the corresponding starting weight. This gives (1) since
none of the terminals is eligible for deletion and finitely many
deletions cannot reduce Δ. When Δ=0 every start must terminate
in a distinct prime.

## A quantitative witness

If T_k≤1−δ, the initial weights of terminal chains having
**every** realised vertex deleted sum to at least δ. Indeed
an undeleted vertex on any other terminal chain contributes
at least the initial weight independently of other chains,
while missing factors are paid by Δ. Fully deleted chains
have length at most k counting the first edge from 2.
The weights decrease, and the sum of any nonempty sublist
is at most 3/2 times its largest entry by the geometric series.
Thus one deleted terminal has rate at least 2δ/3. This proves
(2) by passing to a witnessing subsequence if necessary.
