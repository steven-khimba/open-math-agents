# A pointwise distribution bound for returns to an odd prime

Fix an odd prime r. Write N=b log r, L=log b with natural logs.
For distinct odd primes q dividing r^b+1 write q+1=m r^h
with r∤m, retaining h>0. Put H=h log r, V=log m.
For every fixed 0<θ<1, as b tends to infinity,

    Σ_{m≤b^θ} H ≤ [θ/(2(1−θ))+o(1)] N.                         (1)

Thus at least half the required copies must come from elsewhere
if the cutoff is √b. This applies even to the exceptional exponents
in [ShiftedDeterminant](ShiftedDeterminant.md).

A second consequence is an explicit gap in the two-prime cut.
For every unitary perfect n with a=v₂(n), b=v_r(n) even tending
to infinity and E=a log 2+N,

    log n ≥ 2E+(κ−o(1))√(N L),                                 (2)
    κ=atanh(c)−c=0.72758… ,     c=√(1−exp(−2)).

No restriction on any other prime or exponent is needed. The
argument sharpens [SelfSpacing](SelfSpacing.md) by working across
divisor layers and integrating the distribution of return sizes.

## One prime and two primes

Set d=ord_q(r)/2. Then d|b and q divides r^d+1. In fact

    H² ≤ (d log r) V.                                           (3)

Write d=ih+j, 0≤j<h. Multiplying r^d+1 by m^i modulo q
shows q divides r^j+m^i. Thus

    m^i ≥ m r^h−1−r^j ≥ r^h,

because m≥2 and r≥3. Now i≤d/h proves (3).

Fix a small ε>0. Discard d<b^(1−ε) at total H cost
O_r(b^(1−ε)τ(b))=o(N), by bounding products at each d by r^d+1
and using q≥r^h. For any two remaining primes with H_i≤H_j
we have g=gcd(d_i,d_j)≥b^(1−2ε). Since q_i,q_j are both 1
modulo g and r is prime to g (as r divides q_i+1), we have

    m_j r^(h_j−h_i) ≡ m_i mod g.

The integers are unequal. Whenever m_i,m_j<g the left one must
be at least g, whence

    H_j−H_i ≥ (1−2ε)L−V_j.                                    (4)

For (1) choose 2ε<1−θ. All the retained H under the cutoff are
at most √(θ N L) by (3), spaced by at least (1−2ε−θ)L.
Summing backwards from this maximum bounds their sum by
θ N/[2(1−2ε−θ)]+O(√(NL)). Let ε decrease to zero.

## Integrating the spacing

For any subset of the primes with Σ H=N+o(N), we claim

    Σ log(m/2) ≥ (κ−o(1))√(NL).                                (5)

Put u=H/√(NL), v=V/L, λ=√(L/N). By (3), v≥u².
Bound the positive savings

    s = max(0, c u−v+log(2)/L).

They require u≤c+o(1), v≤c²+o(1). Restrict first to the
undiscarded layers and take 1−2ε>c². By (4) the intervals
[u−λ(1−2ε−v),u] for positive savings are disjoint up to
endpoints. On this range

    s/(1−2ε−v) ≤ (c u−u²+log(2)/L)/(1−2ε−u²),

since the quotient decreases with v. The right side differs
uniformly by o(1) from a continuous function on a fixed
neighbourhood of [0,c]. Integrating over the disjoint intervals
of length at most λ, or using the uniform modulus of continuity,
gives

    λ Σ s ≤ ∫₀ᶜ (c u−u²)/(1−2ε−u²) du + o(1).

Discarded layers cost o(1) in this sum since s≤c u and
λu=H/N. Let ε decrease to zero. The integral becomes
−(c/2) log(1−c²)+c−atanh(c)=2c−atanh(c).
Since λΣu=1+o(1), subtraction proves (5).

## Exact accounting for (2)

It suffices to treat a subsequence with log n≤2E+O(√(NL)).
[TwoStepCut](TwoStepCut.md) with T={2} gives a log 2=o(E)
for even b, so E∼N. Write [x] for the part of x coprime to 2r.
The identity ∏(p^f+1)=2n over exact prime powers gives

    log n−2E = Σ_{p≠2,r} log [p^f+1] − v_r(2^a+1) log r
                − log 2 + O(1).

Indeed the 2-part of r^b+1 is exactly 2. The valuation loss
is O_r(log b) by lifting, so the sum is O(√(NL)).

Each odd q dividing r^b+1 is 1 modulo 4 and occurs in n to
exponent f at least its multiplicity in that output. For f≥2
apply the fixed-set payment bound (3) of
[SquareCascade](SquareCascade.md) for all these repeated rows:
their combined payment to 2,r is at most Σ log q+o(N), hence
at most half their total height plus o(N). This shows their
total height is o(N). For r≡3 mod 4 this is elementary: even f
pays only log 2, odd f pays at most log 2+log(q+1)+log f by
lifting. The errors sum to o(N) by the factorial bound on the
number of primes and concavity of log.

Thus the simple q have total log weight N+o(N). Their successors
have 2-part exactly 2. Their number is o(N) by the factorial
bound. Since their coprime parts together cost o(N), those with
h>0 have Σ H=N+o(N). They contribute exactly log(m/2) each
to the sum, so (5) proves (2).

## The binary cost can be added on the critical scale

For r≡3 mod 4 put A=a log 2, S=√(NL), Δ=log n−2E, and suppose A≤C S for
fixed C≥0. Then for some η_C>0 we have

    Δ ≥ A+η_C S

for large b. It suffices to treat Δ≤(C+1)S. Write T for the
sum of coprime-part logs in the accounting identity, so T=Δ+o(S).
Let P and B be the odd prime divisors other than r of r^b+1
and 2^a+1, respectively. Their union pays o(S) in binary logs.
Indeed B pays at most two copies each (2 has odd order at
primes 7 mod 8), and |B|=o(S) by the factorial bound.
Each prime in P pays one binary copy. Only
boundedly many repeated members can have coprime part ≤K
for fixed K, by the lifting bound above. Simple members with
this restriction have q+1=2z r^h with z≤K. For each z there
are O(√b) possibilities by (3), including h=0. All remaining
members cost at least log K in T. Let K→∞ after b→∞.

Let U consist of rows outside P,B,2,r. The product identity
restricted away from 2,r shows their full height is ≤T,
since the two seed products are supported on P∪B. They must
pay A−o(S) to 2. Hence T−A covers, up to o(S), both the
unused height in T outside U and the height of U less its
binary payment. Negative contributions from individual rows
are bounded in total by log 2 by abundance.

Take the simple q in P with h>0. They have Σ H=N+o(N).
Choose a fixed large J. Those with m>b^J have

    Σ H ≤ √(N/(J L)) Σ V ≤ (C+2)N/√J

by (3), since V=log(m/2)+log 2 and |P|=o(S).
Choose J so that this costs at most N/4. By (1) at θ=1/2,
the range √b<m≤b^J therefore carries at least N/5 for large b.
As H≤√J S there, the product of their z=m/2 has log at
least S/(12√J) for large b. This product divides exp(T)
and all its prime factors are ≤b^J.

Set δ=1/(4J), taking J≥2. Rows of U at p≤b^J return at
most (1−δ) of their height to 2 apart from o(S) total height.
Indeed repeated powers pay at most log(p+1) for odd exponent
≥3 and only log 2 for even exponent. Exceptional simple p
have p+1=w 2^k with w≤2 b^(Jδ), k=O_J(log b), thus cost
O_J(b^(1/4) log² b)=o(S). Consequently the entire small-prime
part of exp(T), whether used in U or outside it, costs at
least δ times its log in T−A up to o(S). This proves the
additive assertion for r≡3 mod 4 with η_C=δ/(24√J).

## A growing multiplier when the odd part has many prime factors

Put ρ=φ(2b)/b. If ρ→0 then for every fixed θ<1 the left
side of (1) is o(N). Moreover in (2) we have Δ/S→∞.

Indeed for any fixed G≥1 the layers d=b/g with g<G carry
o(N) in total. Primes of order 2d divide Φ_{2d}(r), whose
log is at most φ(2d) log(r+1) by its complex roots.
There are fewer than G such layers and φ(2d)≤φ(2b).
On all remaining layers (3) gives H²≤NV/G. The spacing
proof therefore divides the right side coefficient of (1)
by G. Letting G increase proves the first assertion.

If Δ/S stays bounded on a subsequence then as before simple
primes with h>0 carry N+o(N). Discard the first G layers and
m≤√b at negligible cost. On the remainder V≥L/2 and
V/H≥√(G L/(2N)). Summing log(m/2)≥(1−o(1))V gives
Δ/S≥√(G/2)−o(1) for every fixed G, a contradiction.

## An all-scale estimate at 3

For r=3 and b even, without any relation between a and b,

    Δ ≥ A − O(√E),        Δ ≫ S G(1/2,1/2; odd part of b),        (6)

with G from [DivisorReturns](DivisorReturns.md). To see the first
bound assume Δ<A, hence T=O(E) and log n=O(E). Use the same
P,B,U as above. Write z_q=[q^f+1] at each seed q in P∪B.
Each seed returns u=1 or 2 binary copies. Those with z_q=1
satisfy q^f+1=2^u 3^h. For each u the h are distinct, and
their sum is O(E) by the total height bound. Hence these
seeds cost O(√E) binary copies.

For every other seed mark one prime copy p in z_q. These
marks use distinct copies in exp(T), all p≥5. Reserve from
each copy of a U prime p of exponent f the amount
v₂(p^f+1) log 2 / f, thus funding the entire U binary payment.
All f copies are available since the seed products contain
no U primes. Unreserved copies outside U have value ≥log 5.
For f≥2 the remaining value per U copy is at least log 4
apart from finitely many pairs (p,f): use log p−log(p+1)/f
and then let f grow for the finitely many small p.
For simple U primes p+1=w 2^k with odd w≥5, the remaining
value is log(w−2^(−k))>log 4. Those with w=1,3 have
O(√E) copies by distinct k at each w and total height O(E).
Their negative values cost at most log 2 in total by abundance.
Thus except for O(√E) copies every mark covers its seed's
binary payment. The row at 3 pays one binary copy. This proves
A≤T+O(√E), giving the first inequality.

For the second bound, (2) and the first inequality imply
A=O(Δ), T=O(Δ). Select the immediate simple odd recipients
of 3 paying back to 3 in DivisorReturns (4). Their extra input
factor I is 1. The missing copies come from 2, repeated P
members and rows outside P. The binary row pays O(log(a+1))
bits to 3. Repeated P members have total height O(T+1) by
the lifting estimate above (the coprime part costs a fixed
fraction of height outside finitely many pairs). Rows outside
P other than 2 and 3 have height at most A+T+O(1) from the
binary seed product and exp(T). Thus the missing copies cost
O(Δ) bits. Applying (4) gives the second inequality of (6).

[Local tests](check_self_profile.py) and [output](self_profile.log)
cover the floor inequality, spacing, numerical integration and
square-seed divisibility. The asymptotic arguments are written proofs.
