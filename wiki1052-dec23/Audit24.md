# A modular obstruction using 3 and 5

Use the hypotheses of [Neighbours23](Neighbours23.md) for its
fixed-power conclusion (1). Fix 0<θ≤1. Then (1) holds for all
sufficiently large a having an odd divisor G≥a^θ with

    2^v ≡ 15 mod G                                                 (1)

for some integer v of **arbitrary size**. In particular this
includes a=2^m−15. No restriction on the factorisation of the
order of 2 modulo G is required.

More generally put L=log₂ a and J=log* a. In (1) we may replace
15 by any positive reduced fraction B/D with odd numerator and
denominator such that

    2^v D ≡ B mod G,          15 | BD,
    H=log₂(BD) ≤ L / (J (log₂ log₂ L)^3).                           (2)

The fixed threshold and the lower-bound constant can depend on θ.
In fact a failure would force every such fraction, even without
the height restriction, to have

    H ≫_θ L / (J (log₂ log₂ L)^(1/0.49)).                           (3)

A negative sign on the right of (1) or (2) also works, by
squaring before applying (3). More generally it suffices to have
separate relations on the same G, one with 3 dividing the numerator
or denominator and one with 5 doing so. The proof uses only the
relation for the prime missed on the chosen half of the positions.

## A terminal cannot pay both small primes

Take the simple paths of [Binary21](Binary21.md), with a run of
at least ten ones. Every value in this run is 1 modulo both 3
and 5, since 2 generates the units at both primes and iterating
x↦2x−1 takes any other residue through zero. The primes in the
paths are all larger than 5.

Suppose 15|d. The terminal X=2^t d−1 is −1 modulo 15. To avoid
zero modulo 3 the first reverse step x↦2^r x−1 must have even r,
and its result is 1 modulo 3. Every further step must be odd and
preserves that residue. Modulo 5 the first step produces either
0 or 3. From 3 every odd step gives 0 or 3. Thus there is no way
to reach 1 modulo 5. This contradiction proves 15∤d. The same
argument needs only avoidance of 3 and 5 and a long run.

## Translate positions by the given exponent

Assume a failure at sufficiently small η,c in Neighbours23 (1).
By [Audit23](Audit23.md#a-small-index-and-a-short-period-simultaneously)
there is an odd divisor G₀ of a with a/G₀≤L^27 and

    ord_{G₀}(2) ≤ L^(C J).

Use the same set of integer positions u, retaining the representative
with shortest run at each position supporting at least three
lengths. We may first discard lengths below ten at cost O(ηa)+o(a)
by the fixed-word spacing in [Binary19](Binary19.md), and choose η
small. Write R=C₃√(aηL). The retained representatives satisfy

    0<u≤R,         N ≫ a/(JR),         b_u=A_u/d_u,
    2^u d_u ≡ A_u mod g_u,             a/g_u ≤ L^13,   g_u|a,
    log₂ A_u ≪ (log₂ log₂ L)^(1/0.49),      d_u≤a^η.

Here N counts distinct positions. The small numerator bound follows
from the two successive cluster gaps as in Audit23. On at least half
of these positions one fixed q∈{3,5} does not divide d_u. Therefore

    0 ≤ ν_q(b_u) < S,          S=⌈C₄ (log₂ log₂ L)^(1/0.49)⌉

for sufficiently large fixed C₄. By coprimality and 15|BD we
have |ν_q(B/D)|≥1. Also B,D are units modulo G by (2).

Set F=gcd(G,G₀), V=ord_F(2). Thus F≥a^θ/L^27 and V=o(R).
Reduce the selected positions modulo V, choosing one representative
per occupied residue. There are at least N/(2(1+R/V)) residues.
Consider the circle positions and labels

    u+iSv mod V,             b_u (B/D)^(iS),
    0≤i≤K=⌊θ L/(16 S H)⌋.

Their mutual circular separation is at least θ L/4. Indeed a
directed difference z with 0≤z<θ L/4 gives a congruence between
2^z times the first label and the second label after cross
multiplication modulo gcd(F,g_u,g_u')≥a^θ/L^53. No cancellation
of d_u or d_u' is needed. The two integers have binary logarithms
at most

    z + 2ηL + 2KSH < θ L/2

for sufficiently small η and large a. Equality follows. Oddness
forces z=0. Taking q-valuations forces i=i' because the initial
valuations lie in an interval of width less than S. The original
residues thus agree and their chosen representatives coincide.

Packing on the circle now gives

    (K+1) N/(2(1+R/V)) ≤ 4V/(θ L),
    K+1 ≪_θ R/(NL) ≪_θ J.

Since K+1>θ L/(16SH), this proves (3), contradicting (2) for
large a. This argument also works if the positions have different
output denominators divisible by primes of F.

## Audit of Neighbours23

The nearby-vector norm is exactly the logarithm of the product
of the reduced numerator and denominator. For the cancellation
step, prime by prime the valuation of gcd(F,k) is bounded by that
of A_u plus the valuation of gcd(F,d_u'), which equals that of
gcd(F,A_u'). This proves the required divisibility even in the
stronger path version. Its common modulus loses the two-part
only once by taking the gcd inside the odd part of a. The
determinant translates and the divisor estimates give the
claimed exponents in both counts. I reran
[check_neighbours23.py](check_neighbours23.py) and matched
[all six counts](neighbours23.log).

The new obstruction uses a relation involving both 3 and 5.
The period alone gives the ratio 1, which cannot separate these
translates. The proof leaves individual exponents with no such
small nontrivial relation unresolved.
