# A uniform finite cost bound for all large binary exponents

Let n be unitary perfect, a=ν₂(n), Y=2^a+1, s=ω(Y), R=n/8^a.
Write m=oddpart(a), K=20,996,011 and take binary logs. Let
X_p=p^ν_p(n), h(X)=oddpart(X+1), V=(∏_{p|Y} X_p)/Y and
H=∏ h(X_q) over odd prime bases q outside Y. Write W=log(VH).

**Proposed computer-assisted result.** For every a≥2·42,000,001²,

    odd a:    log R+2s > W ≥ log(7·9^10) > 34.50,
    even a:   log R+s > W > 43.

For a≥(K+100)³, if Ω(m)≠2 (counting multiplicity), then **W>60**.
No size assumption on n is used. Under n≤8^a this gives

    odd a:   s≥23, rising to ≥31 when the stronger bound applies,
    even a:  s≥44, rising to ≥61 when the stronger bound applies.

For a twice odd the earlier [four-group result](EffectiveFour55.md)
and [prime odd part search](Fermat55.md) already give ≥61 seeds
under the size cap at the first threshold, and ≥176 for composite m.
The claims rely on the [GIMPS list](https://www.mersenne.org/primes/)
through rank 40 and on the finite searches indicated below. They
are written proofs for review. In particular a growing number of
seed primes or large R is still allowed.

## Reduction and the factor split

The [exact size identity](ScaleDensity.md) gives
log R+Σ_{p|Y} ν₂(X_p+1)>W. Each summand is ≤2, and is one
for even a, since a seed has even order for two and this order
is divisible by four when a is even. A prime 7 modulo eight
has odd order for two.

Assume W≤60 throughout the proof of the restrictions below.
By [Fermat55](Fermat55.md), m has at least two prime factors
with multiplicity, and the smallest, p, is ≤2^38. Put
Y_d=2^d+1. Split first into the two raw factors

    Y_(a/p),    Y_a/Y_(a/p).

Their only possible common prime is p by the alternating quotient
identity. When present it occurs once in the quotient by lifting.
Allocate that copy to the first group. For odd a the overlap can
only be three. Indeed ord_p(2)=2d with d|a/p and d<p forces
d=1 by minimality of p.

If Ω(m)≥3 and a≥(K+100)³ we instead need three groups.
Let q be the next smallest odd prime factor, allowing q=p, and
b=a/(pq)≥a^(1/3). Usually take

    Y_b,   Y_(bq)/Y_b,   Y_a/Y_(bq).                             (1)

The only extra possible overlap is q in the middle factor
if q|Y_b. It occurs just once there. Allocate every duplicated
copy to the earliest group carrying the prime. This also covers
p=q, with two successive one-copy transfers when applicable.
If p≠q and p divides Y_(bq), then p divides Y_b since
ord_p(2) divides 2bq and is less than q, and q is odd.

When q>2^38 and q|Y_b, avoid the large transfer by splitting
the **upper** factor instead. Take

    Y_(bq),    Y_(bp)/Y_b,    (Y_a/Y_(bq))/(Y_(bp)/Y_b).        (2)

The last factor is integral. With z=2^b this is Φ_(2pq)(z)
since p,q are distinct odd primes. The middle and last factors
can share only q, as they divide Y_(bp) and Y_a/Y_(bp)
respectively. But the middle factor is p modulo q since q|Y_b.
Thus the only possible transfer is the original p. At either
split, the raw factors F_i are divided by the transferred-out
parts P_i to get disjoint prime supports. Set J_i equal to
the product of full root blocks on that support divided by
F_i/P_i. Then

    ∏ J_i=V∏ P_i,    gcd(P_i,J_i)=1.

The product of P_i is ≤2^38 for two groups (≤3 if a odd)
and ≤2^76 for three.

## Exact prefixes, including the last one

Write f_i=F_i divided by the leading power of two. In the first
split a/p≥√a. In the three-way split b≥K+100. Thus for each
factor, with the appropriate g≥K+100, x=2^(−g), we have
|1/f_i−1|≤2x. The pure Y factors have f_i>1, and so does
the last factor of (2) since (1+x)(1+x^(pq)) exceeds
(1+x^p)(1+x^q) for x=2^(−b). Every f_i<1 is of the form
(1+x^l)/(1+x) for an odd prime l≥3.

Attach to each root its simple odd nonseed primes dividing
its successor, called leaves. Put

    u_p=h(X_p)/∏_{attached q} q,   D_q=h(q),
    U_i=∏_{roots}u_p ∏_{leaves}D_q,     ∏ U_i≤VH².

The bound follows as in [Gims53](Gims53.md) by counting the
remaining copies into seeds and repeated nonseeds, using X≤h(X)²
for every repeated odd prime power X. Every leaf has exactly one
supplier. For group abundance A we have Af=2^t PU/J by cancellation.
All groups are nonempty since F_i/P_i≥2^(g−77).

Use the [finite prefix argument](EffectiveFour55.md) with the
following checks. Initially equality Af=1 is only possible for
a quotient with f<1 and implies P=1, U=J. Here A=1/f=(1+x)/(1+x^l)<1+x, so every vertex X satisfies
1+1/X≤A and X>1/x. A least prime r of J has log r≤136 and
r>3. Indeed three occurs only for odd a, and then all its copies
are allocated to the first, pure Y group where f>1. At even
exponent its odd output or a leaf output is too large for U≤2^120
by the square criterion. At odd exponent h(r)>1 since a Mersenne
prime above three has odd order for two. Every prime of h(r)
is smaller than r and too small to be a leaf, so divides U=J.
This is impossible. With U=J=1 every root has a leaf and only
ordinary leaves q=2^j−1 occur. Every index exceeds g since
1/f≤1+x. Pairing each root with a distinct leaf gives
ln A≤1.51(2/3−1/32)x<0.97x as in EffectiveFour55, whereas
ln(1/f)≥0.99x. After removing any completed prefix equality for
the remainder is excluded by a removed root's entire power, or by
a removed leaf when no root was removed, exactly as there.

## Reaching the cutoff

Write r_i for the number of exceptional leaves (D_q>1), b_i for
the number of childless roots, and w=1 for even a, 2 for odd a.
Process leaves by z=log(q+1), including roots as soon as all
their leaves are included. Give group i initial capacity

    C_i=log(P_i U_i J_i)+w b_i+2+w+log(2r_i+5).

Then until capacity reaches K,

    z+w ≤ C_i+Σ_previous(z_q+w),

where z is capped at K and set to K upon exhaustion. Indeed
the common denominator in EffectiveFour55 has log at most
log(P_i U_i J_i)+2+w b_i+Σ_previous(z_q+w), since the
processed roots have binary valuation ≤w and number at most
b_i plus the number of processed leaves. It is below K in log,
so the discrepancy must be positive by spacing. Its upper
bound (2r_i+5)2^(−z) follows by the same pairing and f error
estimate. This proves the inequality and forces every group to
reach K. Each exceptional step at most doubles capacity, and
an ordinary step at index j adds at most j+2.

In total Σ b_i≤1+120/log 3<77 since only X=3 can have unit
odd output among the childless roots. For two groups assume
r=Σ r_i≤10. Then Σ ceil(C_i)≤300. For even a the individual
contributions to the sum are bounded by 120+76 for the log
products, 76 for childless roots and 2(3+log 25)+2 for the
rest. For odd a they are bounded by 120+2 log 3, 152 and
2(4+log 25)+2. Both fit.

The [two-group replay](uniform56.py) starts at every unordered
positive integer pair summing to 300. For each of the 39 GIMPS
indices below K skip or assign to either group, doubling only
when required. Deferring a surplus doubling past an addition
can only help. At equal doubling count discard pairs dominated
in both coordinates by another sorted pair. Even with ten
doublings in total both capacities cannot reach K. Hence r≥11.

For three groups assume r≤21. The initial sum is at most
120+152+152+3(4+log 47)<456. The first 12 ordinary indices
add at most 505 together. At most 27+21=48 doublings remain
if every other ordinary step is allowed to double. With n_i
such steps per group, allowing the early additions before all
doublings gives 456+505≥K Σ 2^(−n_i)≥3K/2^16 by convexity,
false. Thus r≥22.

## Charging the exceptional leaves

Select one prime factor from each D_q>1. Each selected p pays
p there and an additional h(p) at a nonseed receiver or p at
a seed, with multiplicity. Indeed h(p^j)≥h(p)^j by convexity
and ν₂(p^j+1)≤ν₂(p+1). The receiver cannot itself be a leaf,
which receives its unique copy from a seed. At three and seven
one can instead use h(3^e)≥3^e/4 and h(7^f)≥7^f/8.
Thus three contributes ≥9^k/4 for k choices, or ≥9^k if
a is odd. Seven contributes ≥(7/9)9^l for l choices, by
using just seven at l=1 and 49^l/8 for l≥2. Every other
prime contributes ≥15. Consequently

    VH ≥ (7/36)9^r.

At r≥22 this contradicts W≤60. For odd a we already have
VH≥(7/9)9^r≥7·9^10.

For the odd seed count let c count seed successors with binary
valuation two. Except at base three each of these must contain
an odd factor other than simple nonseed Mersenne primes. Otherwise
X+1=4Q with Q≡1 modulo three since three is a seed, so 3|X.
At most r of these roots can use exceptional leaves. Each of the
other ≥max(0,c−1−r) payments goes into a seed or repeated
nonseed, separate from the copies paid by selected leaves. Each
earns an additional factor three. At a repeated nonseed p≥5
with exponent e≥2, h(p^e)≥3^e. For p≥11 use p^e/(p+1)≥3^e
at e≥2, for five use (5^e+1)/2, and for seven use 25 at
e=2 and 7^e/8 at e≥3. At a repeated nonseed use this three-per-copy estimate for
both streams together. In detail, for j selected leaf payments
and k other root payments, j+k≤e by incoming multiplicity.
The leaf outputs and the receiver then give at least
p^j 3^(j+k) ≥ 15^j 3^k. This replaces the earlier estimate
at this receiver and avoids charging its output twice. It follows that

    log R+s > W−c ≥ r(log 9−1)−1−log(9/7) > 22.50.

When W>60 and R≤1 we already have s≥31. Thus s≥23 in
all odd cases with R≤1.

## The even refinement

The twice-odd case is covered by the earlier bounds. For 4|a,
three, five and seven are nonseeds. Select 11 exceptional
leaves and use [Binary55's payment calculation](Binary55.md)
at W≤43. For clarity write e,b,f for the exponents of 3,5,7.
If five is itself a selected leaf, set b=0 in this calculation
since its output three is already selected. There are then
no incoming copies at five from nonseeds, and its sole
incoming seed copy does not need accounting. Neither three
nor seven can be a selected leaf.

Include B=h(3^e)h(5^b)h(7^f) in H and count all its payments.
At 3,5,7 reserve these copies from the available exponents.
At every p≥11 charge h(p) per copy as above. These latter
targets cannot be selected leaves. Fill the remaining slots
at 3,5,7 with the selected primes, cheapest first, charging
3,5,7 respectively from D_q. Every leftover selection costs
at least 31 since p h(p)≥31 for p≥11. The exponent cutoffs
follow from p^e/(p+1)≤H. The [exact minimum](uniform56.log)
is 8,842,837,625,685, above 2^43. Thus W>43 as claimed.
