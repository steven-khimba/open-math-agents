# Two paths at every large twice-odd level without a size bound

Assume [Scales47](Scales47.md) through its Exact orders section,
including all its geometric hypotheses. Let a=ν₂(n)=2u with u odd.
For every fixed bound B on the number b of active heads and every
sufficiently large m|u, two different active paths each contain
a prime of order 4m with log₂ p ≫_B m. For j separated growing
levels as in Scales47 this forces b≥2j+2. In particular b≤3 is
excluded for large a in this case. This is a conditional written
argument. No upper bound on n/8^a is used.

## Suppose just one path carries the level

Take a countersequence with m→∞ and second largest path maximum
of log₂ p/m at exact order 4m tending to zero (missing maxima
are zero). By Scales47, τ(u) is bounded. Pass to a subsequence
with m=M l, M odd fixed and every prime factor of l tending to
infinity. Then l→∞ and eventually gcd(M,l)=1. Use scale l and
an ultrafilter. Write K=k(U) as in [SpineFields](SpineFields.md).

Put C=Φ_{4M}(2^l). This divides 4^m+1. Its log is 2φ(M)l+O(1).
Every prime of exact order 4m divides C with its entire multiplicity
in 4^m+1 since 2^l has order 4M there. By lifting, the log weight
at exact order in 4^m+1 is 2φ(m)+O(log m)=2φ(M)l+o(l).
Thus C loses only o(l) bits outside that order. Repetitions cost
o(l) by abc and Mersenne paths cost o(l) by Scales47. On any active
path the log sum from the first exact-order position onwards is
O(1+log p) for that first base p, as in Scales47. Thus all but
o(l) bits of C lie on the one path.

From its first exact-order position the suffix is bounded in length
by Scales47. Fix the length, exact-order positions and all exponents
after the first. All suffix bases have positive log rate.
Consequently C=D ∏ p_i over the exact-order positions on this suffix
with D a positive integer of log o(l). There are at least two such
positions by [Signs47](Signs47.md), since each sign contributes
φ(m)+O(1) bits before the negligible losses.

## There can only be two positions

Write q for the last selected base. Each preceding base is a polynomial
in q over K by the backward recurrence

    p_(i−1) = 1 + (p_i^e_i − 1)/2^k_i.

Thus the product equation makes q algebraic over K, since C belongs
to K and the polynomial has positive degree. By PrefixTorus and the
[one-variable argument of Rotation9](Rotation9.md#why-a-single-variable-suffices)
all selected primes are polynomial factors of C up to small scalars.
Take a common finite Laurent lattice for the primes, their integer
cofactors in C and 2^l. Widths outside the direction of 2^l vanish
in the product. Opposite monomial units are small by the denominator
bound applied to both constant terms. The primitive coordinate differs
from 2^floor(l/N) by a small scalar for some fixed N. We may refine
N to be even. Fix r=l mod N, necessarily coprime to N, and write
X=2^floor(l/N). Independence of X over k gives a polynomial identity.

Every nonconstant rational factor of Φ_{4M}(2^r X^N) has degree
at least N φ(M). Indeed for any root α, ζ=2^r α^N is a primitive
4M-th root of unity. In Q(ζ) a prime over 2 has ramification
index 2 (the odd cyclotomic part is unramified and adjoining i
is ramified). Normalising the valuation there to have group Z,
α has valuation −2r/N. Hence its extension has ramification index
at least N/2. Multiply by [Q(ζ):Q]=2φ(M). The same degree bound
holds over k by specialising the fixed-degree factorisation to
rational sequences with nonzero leading coefficients.

The full degree is 2N φ(M). Hence exactly two selected primes occur,
one from each sign. Call them p earlier and q later.

## The odd part of q−1 rules out a shared path

Use the signed factors F_s of [Signs47](Signs47.md), adapted there
from [Hense §3](https://aixiv.online/pdf/2612.10758v1#page=2). Put

    C_s = ∏_{e|M} F_s(e l)^μ(M/e).

By the signed divisor identity this equals ∏_{v|l} A_s(Mv)
(use gcd(M,l)=1). Thus C_s are coprime integers multiplying to C,
with each exact-order prime on the same side as in F_s(m).
Write C_s=D_p p and C_{−s}=D_q q with odd D_p,D_q of log o(l).
Let G=φ(M)l and b₀=M/rad(M), with rad(1)=1. Expanding the fixed
product at infinity gives

    C_s = 2^G (1 + s μ(M/b₀) χ(b₀ l) 2^((1−b₀ l)/2)
                     + o(2^(−b₀ l/2))).

Indeed b₀ is the least e with nonzero Möbius coefficient. Expanding
instead at 2 gives ν₂(C_s−1)=(1+b₀ l)/2 for large l, as the same
unique term has least valuation, even for an inverse odd factor.

Write P for the product of the intervening exponents and J for
the sum of the intervening shifts. Iterating the backward recurrence
gives p=2^(−J) q^P (1+O(2^(−c l))) for some c>0, because each
predecessor grows exponentially and the number of steps is fixed.
Thus D_q^P/D_p equals 2^((P−1)G−J) times 1+O(2^(−c' l)).
The exponent is o(l) by taking logs. Two rationals of log height
o(l) agreeing to exponential precision must coincide by clearing
denominators. Oddness gives D_p=D_q^P. Since the two signs are
coprime this forces D_p=D_q=1.

At every step the odd part of the later base minus one divides
the earlier base minus one. Hence oddpart(q−1) divides p−1.
Their two-adic valuations coincide by the formula above, so
q−1 divides p−1. But p/q tends to one, so this forces p=q,
contradicting coprimality.

For separated levels terminal rates distinguish all the witnessing
paths, and their abundances tend to one. The two further paths
are required by Core40 exactly as in Scales47.

## If the comparable-scale refinement holds

This corollary additionally assumes the separate proposed
[repeated-position argument](Scales47.md#refinement-for-comparable-scales).
For j distinct levels tending to infinity simultaneously, let g
be the number of groups with comparable m, passing to a subsequence
where all ratios have limits in the extended reals. If group i
has j_i members, then

    b ≥ 2 + Σ_i max(2,j_i).

Different groups have disjoint witnessing paths by terminal
comparison. Within a group each level has two distinct witnessing
paths, and a path can witness at most two levels, since all but
its terminal position are repeated and differing orders require
different positions. Double counting gives the claim after adding
the abundance gap. No restriction on the exponent of the terminal
is needed. This last estimate is separate from the proof above.
