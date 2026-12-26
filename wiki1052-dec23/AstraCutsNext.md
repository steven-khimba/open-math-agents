# A sign-free test for two irregular stretches of a chain

Use the prime-power Z and single odd prime-power Q of
[PrimeSignedCut](PrimeSignedCut.md). In particular Q divides Z+1,
Z divides V(2^a+1), log V=o(a), a tends to infinity and log Z/a→z>0.
Logs are binary. A small rational has numerator and denominator of
log size o(a). This written deduction depends on the earlier strip,
genus and fixed-curve drafts. No bound on log n is imposed.

## The exceptional seed

Call the following event an exception, allowing passage to a subsequence.
For some **fixed** d₀ and fixed residue s of a modulo d₀, there is an
irreducible nonbinomial rational factor g of 1+2^s X^d₀ such that

    Z = C g(2^floor(a/d₀)),       C a small rational.              (1)

This forces z=deg(g)/d₀. It cannot happen if a has no bounded odd
prime divisor and a≢2 modulo 4, by [TwinStrip](TwinStrip.md).
It also cannot happen when z=1, since a full-degree factor is the
original binomial up to scale.

## Two stretches

Suppose Q=F_U(F_W(y)) in the notation of [AstraCuts](AstraCuts.md).
Here y≥3 has log y=o(a), and the sums of the letters in U,W are
h,k respectively, each comparable to a. For each of the two words
independently, let b be the integer whose one-bits are its proper
prefix sums and L the sum of its letters. Suppose there is a small
rational c of odd denominator such that

    c ≡ −b modulo 2^L.

Only a congruence is required. There is no bound on the number of
steps and no assumption that the words are repetitions. Write c₁,c₂
for these rationals and put

    e₁=(c₁+b_U)/2^h,          e₂=(c₂+b_W)/2^k.

They are small rationals because the congruences cancel the powers of
two from the denominators and b<2^L. For the argument below assume
y≠e₂, which is automatic eventually since e₂≤1+o(1).

**Test.** Apart from (1), strict failure of

    h+k ≤ (z(1−z)+o(1))a                                          (2)

requires c₁>0, and either c₂=e₁ or, on a subsequence, **both**

    h/a, k/a → 1/d for the same fixed positive integer d,
    2^(h−k) (c₂−e₁)² / (c₁ (y−e₂)) ∈ {1,2,3}.                   (3)

The last assertion is exact, with no error term. In particular with
c₂≠e₁, unequal positive limiting lengths exclude strict failure.
Even at equal limiting lengths the second test can fail. For example,
it fails when h≤k, 1/2≤c₁≤1 and 0<c₂≤1: then 0<e₁,e₂≤1,
|c₂−e₁|<1 and c₁(y−e₂)≥1. For c₁<0 the bound follows for all a
even in case (1), by PrimeSignedCut.

Indeed the exact expression is

    Q = c₁ + 2^h(c₂−e₁) + 2^(h+k)(y−e₂).                         (4)

Oddness of Q makes c₁ nonzero. Its height gives log Q=h+k+o(a).
This reduces the test to the next assertion.

## A sign-free circle constraint

Take any Q as above having the signed sparse ratio representation
of AstraCuts, with positive limiting log size divided by a. If the
bound log Q ≤ (z(1−z)+o(1))a fails strictly, its collected weights
are rational by the initial strip comparison. Take d their least
common denominator and T=2^floor(a/d). **Outside (1), the ratios
of any two roots of the collected polynomial Q(T) are d-th roots
of unity.** In particular its roots have common modulus. Its low
coefficient is positive by PrimeSignedCut, so after scaling by the
common radius its coefficients read the same in either direction.

Here are the changes to the earlier proofs. With no sign assumption,
the initial descent still applies, since the positive root was first
used after the jet comparison. In the moving case write f for the
monic irreducible factor carrying the seed and use the notation m,j
from [Genus3](Genus3.md). If m=1 then Z is a small scalar times f,
since j=1. A nonbinomial f gives (1). For a binomial f, Q divides
f−w and its roots have ratios of order dividing deg f, which divides
d. The constant term of Q is nonzero throughout.

When m≥2, all the numerical, discriminant and cover restrictions in
(1) of AstraCuts hold. Its binomial cover argument eliminates two or
more occupied levels without using a sign. For the nonbinomial case
the elimination of two or more groups in CompositeStrip also works.
In its quadratic restart with T'=T^e the two uses of a positive root
can be bypassed. Degree one for the new minimal relation would give
degree one over the original larger field too. A fixed parameter
would make the monic restarted Q fixed and hence the original monic
Q fixed, impossible for a divisor of f^j−w with w moving. Thus only
one group remains. All roots in it have the same l-th power with
l dividing d, as required.

In the fixed case, the monic normalisation of Q is fixed. The
[fixed-curve argument](DigitStripBound.md#the-remaining-fixed-curve)
through its polynomial remainder comparison uses no sign. It gives,
on a subsequence, a fixed integer e≥1, fixed A>0 rational and

    X=2^floor(a/(de)),      T=A X^e,      Z=g(X),

where the fixed rational polynomial g divides 1+2^s X^(de),
s=a mod de fixed. The fixed monic normalisation of Q evaluated at
A X^e divides g(X)+1 as polynomials. To justify that comparison with
the original small scalar present, clear its numerator and denominator:
a nonzero remainder loses at least one full degree, exceeding that
cost in the evaluation comparison.

The polynomial g is irreducible up to a scalar. It is squarefree,
and any two nonconstant coprime factors would evaluate to integers
up to fixed denominators, both of exponential size with bounded gcd
by Bézout. This contradicts Z being a prime power. Nonbinomial g
therefore gives (1). For binomial g, deg g divides de by the ratios
of the roots of g. All roots of Q(A X^e) have ratios of order
dividing de since they are roots of g+1. Raising the ratios to e
proves the assertion for Q. This finishes the circle constraint.

In (4) with nonzero middle term the collected trinomial must now
have equally spaced exponents by reciprocity. Write its support as
0,j,2j in the T-coordinate. Its roots are invariant under rotations
of order j, so j divides d. Minimality of d gives j=1. For a quadratic
with roots α,β the middle coefficient squared divided by the product
of the outer coefficients is 2+α/β+β/α. This is a rational algebraic
integer in [0,4], with zero excluded by the middle term. A repeated
root is impossible in the moving case by squarefreeness, and in the
fixed case by the binomial g+1 with nonzero constant term. Thus only
1,2,3 remain, giving exactly (3) after restoring the coefficients.

## Arbitrary chains, with no hypothesis on their words

Take **any** word as above of total length in bits S with S/a→τ>0,
ending at y≥3 with log y=o(a). Use the actual S bits of b in order
from low to high, including trailing zeros. For a substring with
integer value B and length L define its rational reconstruction cost

    R = min log max(1, |A|, D)
        over odd D>0 and integers A with A+D B≡0 mod 2^L.

Extract simultaneous limits of R/a for all windows with rational
endpoints interior to (0,τ), multiplying endpoints by a and rounding
down. This is possible since R≤L. Call a point of (0,τ) exceptional
if **every** such window containing it in its interior has positive
limiting cost.

**Dichotomy.** Under strict failure τ>z(1−z), outside (1), either

* for every fixed m there are m pairwise disjoint interior windows
  each of cost Ω(a), or
* the exceptional points are finite. Together with 0 and τ they
  belong to one rational grid and are invariant under x↦τ−x.
  If there are no exceptional points then τ=1/d for some integer
  d. If there is exactly one, it is the midpoint and τ=2/d.

Thus irrational τ forces the first alternative, even in case (1):
rationality already comes from the initial strip comparison. Also,
outside (1), for τ not
the reciprocal of an integer, **any** fixed finite partition with
no internal pair summing to τ (including a point paired with itself)
has at least one piece of cost Ω(a), in the sense that the maximum
over pieces has that lower bound. This applies to arbitrary chains,
without assuming any representation, sign or periodicity. The first
alternative is a restriction on local digit complexity, not a proof
that such chains cannot occur.

### Why the windows glue

For B=B₀+2^j B₁ and a rational c≡−B mod 2^L of odd denominator,
the state (c+B₀)/2^j is an odd-denominator rational matching −B₁.
Its numerator in absolute value is at most the sum of the old
numerator magnitude and denominator, since 0≤B₀<2^j. Restriction
to a substring therefore increases cost by at most one. Two small
rational matches on the same interval of length comparable to a
agree exactly: their difference has small numerator divisible by
2 to the interval length. Thus two windows of limiting cost zero
overlapping in an interval of positive limiting length give a single
match on their union. Propagate the first rational to the beginning
of the second window and use uniqueness there.

The first alternative holds if there are infinitely many exceptional
points, by choosing disjoint windows about any m. Otherwise list
the exceptional points between 0 and τ. Every compact subinterval
of each resulting open interval is covered by finitely many
zero-cost windows. A connected subcover with overlapping interiors
gives a single small rational on the compact subinterval. By taking
the trim distance to zero sufficiently slowly, obtain one such match
per interval, leaving gaps of length o(a) at the exceptional points
and ends. To spell out the diagonal step, for each fixed trim 1/j
wait until all the finitely many trimmed costs divided by a are
below 1/j, and then increase j only when the next bounds hold.
Take rational trimmed endpoints within 2/j of each boundary.

Each matched piece of L bits, with low match c and final state
e=(c+B)/2^L, acts on the remaining chain value x as

    x ↦ 2^L(x−e)+c.

The uncovered gaps act as x↦2^g x−B_g, with g=o(a). Composing
gives precisely a signed sparse expression supported at 0, τ and
the exceptional points. Both endpoint terms survive by oddness of
Q and log Q=S+o(a). At an interior gap the collected coefficient
up to a power of two is

    2^g c_right − B_g − e_left.

If it vanished, the left state would propagate across the gap to
the right match, giving one small rational on the entire union.
This contradicts exceptionality. Consequently the support is
exactly the indicated set. The initial strip comparison gives
rationality for every a and the circle constraint adds reflection
outside (1). For empty interior support, the binomial exponents
0,j have j dividing d by the rotations and gcd(j,d)=1, so j=1.
For one point use the trinomial argument above. Finally, if all
pieces of a fixed partition have cost o(a), only the cut locations
can be exceptional, by restriction. Failure of the claimed Ω(a)
bound would allow just such a subsequence.

## Small reconstruction cost need not mean short repeating words

For a synthetic bit string take c=1/D with D=3^u, u=ceil(√a),
and B≡−c modulo 2^L with L comparable to a. Its cost is o(a).
After each j bits the propagated numerator

    A_j = (1+D(B mod 2^j))/2^j

lies in [1,D] and is 2^(−j) modulo D. If two substrings of length
greater than log D agree, their initial A_j agree by reduction
modulo 2 to that length. Their starting positions differ by a
multiple of ord_D(2)=2·3^(u−1), by elementary lifting, impossible
for distinct positions for large a. Thus there are no such repeated
substrings whatsoever. Gaps between one-bits are O(log D) since
an all-zero block divides A_j by the corresponding power of two.
This verifies that the hypothesis on digits genuinely allows
irregular words. It makes no claim that the resulting rows are
prime powers.


**Checks.** Exact rational arithmetic verified (4) and the overlap
congruence for 2,187 combinations with h,k from 5 through 13,
c₁ in {1/3,−1/5,3/13}, c₂ in {1/7,5/11,1/3} and y in {3,7,31}.
At u=5 through 30 and L=a=u² the length-(floor(log D)+1) blocks
were distinct and nonzero. These checks cover arithmetic only.
