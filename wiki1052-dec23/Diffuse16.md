# A gap for the diffuse radical without assuming tightness

Use the sequence, conditional geometric inputs and bounded radical
of [OddChain13](OddChain13.md), allowing any diffuse rate Δ. Write
R=lim log₂ rad(n)/a and w_j=2/3^(j+1). Let c(d) be the largest
sum of a subset of the w_j not exceeding d. It exists by compactness.

    R ≥ 4 − 3c(Δ)                                      always,
    R ≥ 16/3 − 3c(Δ)                                   if Δ < 2/3.

In particular **R < 13/3 forces Δ ≥ 2/3**. Even R < 5 forces
Δ ≥ 2/9, since below that cutoff c(Δ)≤1/9. This extends
[Matching15](Matching15.md) to limits with positive diffuse mass.

Follow each odd chain until a missing mark or the first even
vertex as in OddChain13. A missing mark means no visible prime
divisor in the initial field K. Call the index bad if there is
such a failure. Also declare it bad when there are zero odd
steps, h=2 at the first even vertex and its first shift is missing.
That shift is a persistent quartic by [Audit14](Audit14.md).

The selected missing marks are reduced and jointly disjoint by
OddChain13 and Audit14. The simultaneous charge of
[Thirds13](Thirds13.md) and [Diffuse10](Diffuse10.md) gives

    Σ_bad w_j ≤ Σ_missing mark rates ≤ Δ.

The second kind of failure costs 2w_j. Count the initial
mark for each bad index, contributing w_j regardless of visibility.

For every good index count the odd chain through its first even
prime and the first even shift. At splits keep the noncube
Gaussian pair, or use the selection in Matching15 when keeping
both pairs at zero. Thus a split contributes at least 4w_j.
Nonsplit shifts also reach 4w_j except at zero preceding odd
steps and h=2. In that case the first shift is realised by
goodness, giving a prime of rate 2w_j by persistence. Include
its next shift, of rate at least 2w_j, as in the simultaneous
second shifts of Audit14. Its degree counts even if none of
its divisors are visible. All these counts are joint, including
the initial marks of bad indices. This gives 4−3c(Δ).

## Recovering the extra two units at the largest start

If Δ<w=w₀ then zero is good. Furthermore every visible prime
of rate at least w detecting K lies in K by B₀≤Δ in
[Mixed9](Mixed9.md), since the external radical is zero.

Keep the full first shift at zero. With l preceding odd steps
and first even exponent part h, we need 6w from this start.
For l+1+h≥6 this is immediate. For h=4 and l=0 the persistent
shift cannot be missing since it would cost 4w in Δ. Its next
shift gives 9w in total even ignoring all other starts, more
than 16/3. For h=2 and l≤1 the first quartic likewise cannot
be missing, and we include its child's shift jointly as above.
The two cases still short by w are l=2,h=2 and l=0,h=2 with
odd child exponent.

Use the additional supplier u of [Five14](Five14.md). Its rate
is at least w by [Supplier14](Supplier14.md), which does not
require tightness for that bound. If u divides a counted mark
it detects K and hence belongs to K by the preceding argument.
Thus the two no-return arguments of Supplier14 apply verbatim
to that proposed overlap. They only need membership for u,
since the complementary factor is then in K as well. If u
does not divide a counted mark, add its rate separately.

For an overlap at a smaller good start the surplus computation
in [Audit15](Audit15.md) applies unchanged. In particular its
order-eight exclusion uses membership of the supplier and the
factor degree comparison, not membership of all prime divisors.
A bad start only counts its initial mark, too small to contain u.
Hence in all cases we gain the extra 2w above the first count.
All arguments use finite selections before taking suprema.

## Restart at the first successful index

In fact the following holds for all Δ, with c=c(Δ):

    R ≥ 4 − 3c + 2 max{w_j : j omitted from the expansion of c},
    R ≥ (16/3) (1−c) + c.

Use zero for the maximum of an empty set. Subset expansions are
unique since each w_j exceeds the entire subsequent tail.
The first bound implies the two opening estimates.

**Return lemma.** Let q be a realised quadratic chain prime and
let u be any odd supplier of q. If u divides a counted polynomial
value on a binary subdivision, then u belongs to K, regardless
of Δ. Its positive rate and fixed exponent e follow from
Supplier14. Suppose it is transcendental over K. On a common
binary line T mark the axes, the polynomial witnessing u and
the polynomial witnessing q, taking the reduced union and
removing axes. Both primes still occur since the coefficients
and the exceptional primes from reduction cost o(a) bits.
On the independent line u mark its axes and u^e+1.

Apply the same product inequality as in Supplier14. The T axes
cost o(a). The non-axis T marks cost at most their combined
degree times the height of T, up to o(a). The u axes add no
positive rate since u is already counted, and the last mark
costs at most e log₂ u minus log₂ q up to o(a), since q is
already counted too. This contradicts the truncated lower bound
by the positive rate of q. The divisors are a product arrangement
of simple points after reduction, and independence over the
small field follows from T in K and u transcendental over K.
Relative algebraic closedness gives the claim.

**Earlier starts cannot pay back.** An earlier initial mark is
Φ₆(x^s), s a positive power of three greater than one, with x
the variable at q. If u divides it, the return lemma and
persistence of the earlier initial polynomial force
u=Φ₆(x^s)/b with b a small positive integer. At a root α of
X²−X+C for q, we have (Φ₆(α^s)/b)^e=−1 by Supplier14, or by
taking a resultant since the common prime q has positive rate.
For C=1, α^s=−1 makes the quotient positive. For C even,
ℚ(α) is imaginary quadratic split at two, so its only roots of
unity are ±1. But Φ₆(α^s) is nonreal. Indeed α^s cannot be
real since α and its conjugate have different orders at a
place above two. Its trace cannot equal one either. The trace
after the first cubing is 1−3C and divides all subsequent traces
by Tr(z³)=Tr(z)(Tr(z)²−3Nm(z)). This proves the exclusion.

**Accounting.** Enlarge the bad set by also declaring a missing
first shift bad at l=1,h=2 and at l=0,h=4. Both are persistent
by Audit14 and Thirds13. The same simultaneous charge gives
T=Σ_bad w_j ≤ c. If every index is bad, R≥1 suffices. Otherwise
let i be the first good index. Count just initial marks before
i, and repeat the largest-start proof above at i with w_i
replacing w. All required children exist by the new definition.
The return lemma replaces the Δ cutoff and the earlier-start
exclusion covers all new possible supplier overlaps. Comparisons
with smaller starts depend only on the relative index j−i.

In the h=4,l=0 case the 9w_i count alone covers 6w_i plus
4Σ_{j>i} w_j=2w_i. It is disjoint from earlier initial marks:
they have unit-circle roots, where |X²−X+1|≤3≤B with equality
only possible at X=−1, and |((X²−X+1)^4+B^4)/(2DB^4)|≤1
with equality again possible only there. At −1 the child is
positive, excluding a zero of its shift. Thus

    R ≥ 4−3T + 2w_i.

The right side decreases weakly as the bad subset sum increases,
because the largest omitted weight cannot increase in lexicographic
order of the digit strings (at the first difference the larger
sum contains that weight). This gives the first bound. The
largest omitted weight is at least two thirds of the omitted
total by geometric summation, giving the second.
