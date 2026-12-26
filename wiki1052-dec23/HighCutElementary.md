# Transfers among large exponents with one possible supplier per prime

Let G be any finite set of distinct primes. Attach a positive integer
e_p to each p in G. Use natural logs and put

    H_p = e_p log p,      E = Σ_{p∈G} H_p,
    M_ps = ν_s(p^e_p+1) log s,      I = Σ_{p,s∈G} M_ps.

Consider E tending to infinity. In all statements one may exempt
any fixed finite set of bases from the lower bound on e_p, including
2, 3, 5 and 7. There is no restriction on the number of other bases.
The following first two results are elementary.

1. For fixed 1/2 < β < 1 suppose e_p ≥ p^β. Then

       I − Σ_{s∈G} max_{p∈G} M_ps = o(E).                          (1)

   Thus after retaining just the largest supplier at each receiving
   prime, the total discarded internal log weight is negligible.
   A supplier may still be retained at many different primes.

2. Suppose e_p ≥ p f(p) for any prescribed positive function f
   tending to infinity. Then

       I = o(E).                                                   (2)

   More generally, if e_p ≥ c p for a fixed c > 0, then

       I ≤ (1/2+o(1)) Σ_{s∈G} s log s + o(E)
         ≤ (1/(2c)+o(1)) E.                                      (3)

A further **unconditional** version of (2) uses Stewart's classical
p-adic estimate. It suffices that, for some fixed C > 52 and all
sufficiently large p,

    e_p ≥ p exp(−log p/(C log log p)).                            (4)

The one-supplier conclusion (1) also holds at the smaller threshold

    e_p ≥ √p τ(p−1) exp(10 (log log(3p))²).                       (5)

These arguments avoid the abc input of [HighCut](HighCut.md).
That note gives (2) under a weaker exponent condition using abc.
The distinction is the possible single large valuation in (1).

## Remove small orders and lifting contributions

First work under the hypothesis of (1). We use τ(e)=e^o(1) for
the divisor function. Indeed for any fixed δ>0, at large primes l
one has j+1≤2^j≤l^(δj), and at the finitely many smaller primes
the ratios (j+1)/l^(δj) are bounded.

Any error o(H_p) uniformly as e_p grows sums to o(E), since bounded
e_p allows only finitely many bounded bases. This also applies to
O(log(2p)+log e_p). Payments to 2 are negligible by this rule.
For odd p, even e_p gives valuation one and odd e_p gives ν₂(p+1).

Choose fixed θ and η with

    1/2 < θ < β(1−η) < β,       η > 0.

For odd s dividing p^e+1 with e=e_p let d=ord_s(p)/2. Then
d divides e, e/d is odd and s≡1 mod 2d. Lifting gives

    ν_s(p^e+1) = j_ps + ν_s(e/d),       j_ps = ν_s(p^d+1).

The second terms cost at most log e in total log weight at p.
Discard also all d<e^(1−η). The sum of j_ps log s at each such d
is at most log(p^d+1), so the total discarded is at most
τ(e)(e^(1−η) log p + log 2)=o(H_p). This includes all copies,
regardless of multiplicity.

Every retained incidence satisfies

    d ≥ e^(1−η),    d ≤ (s−1)/2,    p ≤ d^(1/(β(1−η))) < s²,     (6)

where the last two bounds on p apply outside the fixed exemptions.
For those exemptions p<s eventually as s grows. For each bounded s,
(6) bounds e and hence all retained contributions by a constant.

## Any bounded number of copies costs little

Fix a positive integer J. We claim the sum of min(J,j_ps) log s
over retained incidences is o(E). For d≤s^θ, (6) gives p<s for
large s. At fixed s and d the primes p are distinct roots of
X^d+1 modulo s, so there are at most d of them. There are at most
τ(s−1) possible d. Thus the bound at s is

    J s^θ τ(s−1) log s = o(s^β log s).

This sums to o(E) by the lower bound on e_s and boundedness at
fixed s. For d>s^θ instead count at the source p. For fixed d
the primes s are below d^(1/θ) and are 1 modulo 2d. This costs
at most

    O_θ(J τ(e) e^(1/θ−1) log(2e)) = o(H_p)

after summing over d dividing e, since 1/θ−1<1. The claim follows.

## All but one high valuation at a receiving prime

Fix an odd receiving prime s large enough for p<s² in (6).
Whenever j_ps ≥ j, the corresponding p satisfies

    p^(s−1) ≡ 1 mod s^j.

The group of units modulo s^j is cyclic, so there are exactly
s−1 roots of this equation. Products of such roots are again
roots. This is the product argument of [Capacity](Capacity.md)
applied with the same exponent s−1 across *different* orders d.

Take a fixed integer l with 1/l < β−1/2. If t primes have
j_ps ≥ 2l then all products of exactly l of them, allowing
repetitions, are distinct by unique factorisation and below s^(2l).
Consequently

    binom(t+l−1,l) ≤ s−1,      t = O_l(s^(1/l)).

Also at most one supplier has j_ps ≥ 4 floor(√s). Otherwise for
two of them p,q the products p^i q^k with 0≤i,k≤floor(√s)
are distinct, below s^(4 floor(√s)), and number more than s−1.
Thus after removing a supplier with largest j_ps, the sum of
j_ps log s on the remaining incidences with j_ps ≥ 2l is

    O_l(s^(1/2+1/l) log s) = o(s^β log s).

The bounded-copy estimate with J=2l handles the rest. Restoring
all discarded errors proves (1), since deleting a largest actual
payment saves at least as much as deleting the selected j_ps log s.

## Controlling the largest supplier

For (3) use the proof above with any fixed η in (0,1/4),
taking β for instance equal to 3/4. The stronger
hypothesis gives p≤e/c≤s^(1/(1−η))/c outside the exemptions.
Hence even the largest retained valuation satisfies

    j_ps log s ≤ log(p^d+1)
               ≤ (s/2)(log s/(1−η)+O_c(1)) + log 2.

This also holds for the fixed exemptions for sufficiently large s.
Sum over s and let η decrease to zero after taking the limit.
More precisely the upper limit of
(I−(1/2)Σ s log s)/E is at most zero, since
Σ s log s ≤ E/c+O(1). This gives (3). For (2) any fixed c is
available on enlarging the finite exemptions, so let c grow.

For (4) apply [Stewart, On divisors of Lucas and Lehmer numbers,
the integer valuation theorem and its p−1 special case](https://projecteuclid.org/journals/acta-mathematica/volume-211/issue-2/On-divisors-of-Lucas-and-Lehmer-numbers/10.1007/s11511-013-0105-y.pdf#page=5).
For all sufficiently large s the bound is uniform in prime p≠s,
because the two integers in Stewart's theorem are p and 1 and
their product has one distinct prime factor. Thus

    j_ps ≤ ν_s(p^(s−1)−1)
         < s exp(−log s/(52 log log s)) log p.

By (6), log p ≤ 2 log s for large s. Under (4) the last bound is
o(e_s), since C>52. This gives (2) on summing the largest retained
payments. Condition (4) implies the hypothesis of (1) for any
fixed β<1 after finitely many exemptions.

## One supplier at the square-root threshold

Under (5) the first-copy argument in [HighCut, sections on the
source and receiving end](HighCut.md#a-uniform-estimate-on-one-source)
already gives o(E) for the total internal weight of distinct
incidences, before invoking abc. Consequently the same holds for
any fixed number of copies per incidence. We can use fixed
exemptions here too. Each exempt prime either meets (5) or has
bounded height. As a source the latter has bounded output, and as
a target it contributes at most one copy per source to that
first-copy estimate, hence o(E) by the factorial bound.

For the high valuations we still need the order cutoff, now
with V=exp((log log e)²) for sufficiently large e. The reciprocal
divisor estimate there gives Σ_{g|e, g>V} 1/g=o(1). Since the
full j_ps log s at d=e/g sum to at most 2d log p, we can discard
d<e/V even with all their multiplicities. As before the lifting
terms cost at most log e per row. On what remains p<s² for large s.
Indeed e/V>√p for large p, immediately if e≥p, and by (5) and
log log e≤log log(3p) otherwise. Bounded e gives only bounded
bases and bounded total output.

The second largest j_ps at s is still O(√s). The third largest
is O(s^(1/3)) by taking products of powers of three distinct
suppliers, with each exponent from 0 to floor(s^(1/3)). Indeed
if all three valuations were at least 6 floor(s^(1/3)), this
would yield more than s−1 distinct roots modulo that power of s.
There are O(s^(1/6)) suppliers with j_ps≥12 by the products of
exactly six primes. After the largest valuation is removed, these
high valuations therefore sum to O(√s+s^(1/3+1/6))=O(√s).
Multiplying by log s and using (5) at s gives o(E) in aggregate.
The first-copy estimate covers the remaining bounded valuations.
This proves (1) also under (5).

## Consequences for unitary perfect numbers

If σ*(n)=2n and G is a subset of its prime divisors with their
actual exponents, the incoming log weight of G equals E plus
log 2 if 2 belongs to G. All rows outside G have combined output
at most log n−E+log 2 by the abundance identity. Thus always

    log n ≥ 2E−I−log 2.

Whenever (2) holds, both incoming and outgoing log weight across
the cut are E+o(E), so log n ≥ (2−o(1))E. Under the hypothesis
of (3) we get log n ≥ (2−1/(2c)−o(1))E. In each regime giving
I=o(E), the full [two-step inequality](TwoStepCut.md) holds
with the same coefficients there, since its only use of abc for
moving primes was to prove this internal bound.

Even under the weaker hypothesis of (1), any fixed positive
shortfall below 2E forces a positive fraction of E on a set
of internal edges with at most one incoming edge per vertex.
Those edges may be required to have multiplicities tending to
infinity, by the bounded-copy estimate and diagonal selection.
This still allows cycles and gives no bound on E itself.
