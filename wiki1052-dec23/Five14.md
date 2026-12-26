# Five units of radical under tightness for powers of three

Under the conditional hypotheses of [OddChain13](OddChain13.md),
including Δ=0, one has

    R = lim log₂ rad(n)/a ≥ 5.                                       (1)

Here a=ν₂(n) is odd, ν₃(a)→∞, the least prime divisor of a
other than 3 tends to infinity if present, and R is bounded with
all its mass on primes of positive log rate. This includes the
tight case a=3^l. The proof uses the earlier external height and
field inputs and requires independent verification. It combines
[Audit14](Audit14.md) with the supplier bound of
[Supplier14](Supplier14.md). It does not exclude larger R.

Put w=2/3 and w_j=w/3^j. For start j write l_j for its number of
odd steps, q_j for the first even vertex and h_j for the 2-part of
its exponent. In its own variable Z=2^(a/3^(j+1)) it has the form

    q_j=(Z²−Z+C_j)/B_j,      P_j(Z)=(Z²−Z+C_j)^h_j+B_j^h_j.

Count all l_j+1 odd-chain marks through q_j. Count the full
first even shift P_j unless it splits over ℚ in its original
variable. By the disjointness argument in Audit14 only h_j=2
can split and l_j≥2 in that case. **Always keep P₀ in full**,
discarding all other split quartics. These marks are pairwise
disjoint on common subdivisions and reduced. Hence the marked
line gives their full combined degree rates for every finite
selection. Tightness permits charging their actual visible prime
divisors: each fixed mark has negligible repetition and no
diffuse weight.

Each j≥1 thus contributes at least 3w_j, together at least one.
We need 6w from j=0. Write q=q₀, h=h₀, l=l₀, B=B₀, C=C₀
in this note's indexing and W=X²−X+C with X=2^(a/3).

## Reducing to a missing unit w

The largest start gives (l+1+h)w. If l+1+h≥6 we are done.
If h=4 and l=0 then C=1. By [Thirds13](Thirds13.md) the
first even shift is irreducible on all subdivisions (its constant
test has numerator one). Thus it has a single visible child v
of rate 4w, given by a positive small scalar times W⁴+B⁴.
The shift v^H+1 for H the 2-part of the exponent at v adds at
least 4w even counting only this start. It is disjoint from W
and W⁴+B⁴, and reduced since at all finite critical points
of v its value is positive (W=0 or X=1/2). This gives 9w.

Otherwise h=2 and l≤2. When l=2 we already have 5w. When
l≤1 the nonsplit quartic gives a single child

    v=(W²+B²)/(2DB²)

by [Audit14](Audit14.md), of rate 2w. For H the 2-part at v
count the shift v^H+1. If H≥2, this start alone gives at least
7w by the same critical point argument. Add all other initial
marks of combined rate 1/3 to reach five. Indeed those roots
have absolute value one, and on that circle |W|≤2+C≤B.
At l=0 use B≥3. At l=1 the original denominator b≥3 gives
C=1+b and B≥2b. Equality in the triangle bound requires X=−1
where v is positive, so v^H+1 has no such root.

If H=1, use the additional mark v+1 of rate 2w jointly with
the previous marks. Its disjointness with smaller starts is
proved in [Audit14](Audit14.md#using-the-largest-start-under-tightness)
by the dyadic and 3-adic root comparisons. Thus l=1 already
suffices. For l=0 we have 5w again.

## Finding an additional supplier outside the count

In the two remaining cases (l=2 or l=0,H=1), use the extra
odd supplier u of q from Supplier14. Its base rate is at least
w. It is not the designated parent and cannot be any earlier
vertex of this start. Indeed each nonadjacent preceding prime
reduces modulo q to the negative of a sum of preceding denominator
ratios beginning with 1 and containing at least one more positive
integer. This follows by composing p+1=L p_next with L a small
positive integer. Such a number of negligible log size cannot
have a fixed positive power equal to −1 modulo q. The supplier
is not q itself. By the two exclusions in Supplier14, u is
neither in the first even shift nor, when counted here, in v+1.

No smaller start's odd-chain prime has enough rate to be u.
If u does not occur on any counted smaller even shift, add w
to finish. If it occurs on P_j, then h_j≥3^j. Its start gives
(l_j+1+h_j)w_j, so the surplus above 3w_j is enough whenever

    l_j+h_j−2 ≥ 3^j.

For j≥2 this holds: 3^j is odd and 3^j+1 cannot be a power
of two, being 2 modulo 8 for even j and 4 modulo 8 for odd j.
For j=1 only h₁=4 and l₁=0 remain.

In that case the same irreducibility as for h=4 above gives
a single visible prime, so u is a rational scalar multiple of

    (Y²−Y+1)⁴ + B₁⁴,      Y=2^(a/9),     X=Y³.

Modulo Q=Y⁶−Y³+C the coefficients of Y⁵ and Y⁴ in this last
polynomial are −15 and 15 by direct division. But u must be
a root of unity modulo Q as a polynomial, by (2) of Supplier14.
For even C only ±1 are possible, and for C=1 its representative
has all exponents in one class modulo three by that same lemma
with N=3, r=0. Neither allows both coefficients. This rules
out the final overlap and proves (1).

[Finite checks](check_five14.py) verify the symbolic remainder,
the inverse pairs used in the two-shift exclusion for sample
subdivisions and the surplus comparison through j=500.
[Output](five14.log). These do not certify the geometric proof.
