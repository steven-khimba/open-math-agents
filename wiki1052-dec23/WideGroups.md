# A growing number of simultaneous destinations

Use the notation of [PowerPaths](PowerPaths.md). The following strengthens
its application to a band containing many simple primes. It uses the updated
[valuation bound](PowerPaths.md#large-powers-of-two-by-detecting-the-exponent)
without any hypothesis on the size of the exponents.

Fix 0<ε<1. Suppose t→∞, log X≥t^(1+2ε), and the number N of simple
primes of n in [X,2X) satisfies

    N ≥ X / ((log X) t^(1+ε/4)).

Put

    M=X^(1/t^(1+ε)),     α=ε²/1000,     m=floor(α log t).

Then at least floor(M) disjoint groups exist in this band, each with
m different q and m different paired r, all ≥M. Each group can be
assigned floor(X^(1−3/log t)) simple primes supplying every one of its
q, with all vertices disjoint across roles and groups. Any prescribed
set of at most M primes may be avoided. We may additionally exclude a
set of middle primes of reciprocal sum o(log t).

## Proof

Use the construction in Sections 3 and 4 of PowerPaths with these changes.
Use this M, Y=M^32 and U=X^(1/(log t)²). Then

    H=∑_{Y≤q≤U prime} 1/q
      =(1+ε)log t − 2 log log t − log 32 + o(1).

In particular Y<U and H≤2 log t for large t. Take a maximal collection
of disjoint groups of middle and final vertices requiring at least
X^(1−2/log t) common simple suppliers per group, before choosing disjoint
suppliers. If its size is below floor(M), the used vertices and excluded
small or prescribed primes number O(M log t). Omit the additional forbidden
middle primes separately, without forbidding them as destinations.
The assignment and saturation argument therefore needs at most M²
exceptional destinations. Its failed middle primes cost O(1) reciprocal
weight by (1) of PowerPaths. The primes in [Y,U] outside the
auxiliary sieve set now cost o(log t), including the extra exclusions.

For the first sieve, d≤U^m≤X^(1/log t) and m/Y=o(1), so the constant
in the bound per subset remains absolute. The extra residue classes
give the factor exp(−H+o(log t))=t^(−1−ε+o(1)). The sum over subsets
multiplies this by at most

    ∑_{i<m} H^i/i! ≤ (m+1)(2e log t/m)^m
       ≤ t^(ε/4+o(1)),

by the factorial inequality, since α log(2e/α)<ε/4. The latter follows
from ε log(1/ε)≤1/e and log(2000e)<9. The sieve remainders together
are O(X^(1/2+1/log t)). Thus the number of simple suppliers in the band
with fewer than m assigned hits is o(N).

The collision term is O(XH/(M log X))=o(N), and subsets with too few
common suppliers cost at most X^(1−1/log t)=o(N). A surviving supplier
contradicts maximality. Finally the forbidden vertices and already chosen
suppliers cost O(M(m+X^(1−3/log t)))=o(X^(1−2/log t)) per group.
This proves the assertion. The estimates use the explicit assumption
on log X. In particular log M≥t^ε, so M/(t^3 log t) tends to
infinity and the collision estimate is uniform.

## Application even when the tail tends to zero

Let δ=δ(T) tend to zero with δ≥(log T)^(−1/(1+3ε)). Suppose A(T)≥δ.
There exists a band as above with at least

    floor(exp(c_ε δ^(1+ε) log T)) disjoint groups,

each having at least floor(α log(1/δ)) middle primes and as many paired
final primes. The lower bound inside the floor on group count is also
a lower bound on every middle and final prime. The simple suppliers in
each group still number at least floor(X^(1−3/log t)).

To prove this choose in each band X=T·2^j

    u=log(log X/log T),      t=(1+u)²/δ.

Then t→∞ uniformly and log X=e^u log T≥t^(1+2ε) for all large T.
Indeed their ratio is at least δ^(−ε) e^u/(1+u)^(2+4ε), with the
factor after δ^(−ε) bounded below by a positive constant. Similarly

    log M ≥ c_ε δ^(1+ε) log T,  c_ε=inf_{u≥0} e^u/(1+u)^(2+2ε)>0.

If every band misses the required density, their total simple
reciprocal sum is at most

    δ^(1+ε/4) ∑_{j≥0} 1/((log X)(1+u)^(2+ε/2)) ≪ δ^(1+ε/4)=o(δ).

The sum is bounded by the first term plus the integral using
du=(log 2) dj/log X. The cost O(1/√T) of higher powers is also o(δ),
a contradiction. This proves the claim without requiring a positive
limiting amount of abundance.

## When the least split prime grows

Let P be the least split prime and suppose P→∞. Write L=log P and
V as in [Cumulative](Cumulative.md) with its T=P. Then V∼C/log P
with C<3/4. The same proof as there gives a qualifying band here with

    t=log(log X/log P) ≫ log P.

For clarity, replace the density threshold in that proof by
X/((log X)t^(1+ε/4)) for t≥V^(−1/2). The early part still costs
O(√V). All later bands missing the threshold have combined reciprocal
weight O_ε(V^(ε/8)) by integration. Up to the last qualifying band
use the same cumulative product inequality (4) there. Such a band
must exist since the whole-power gap gives a fixed positive tail.
At its parameter t we obtain Vt≥2/(2−g)−1−o(1), with the gaps g from
[WholeGap](WholeGap.md). In particular t>(4/45)log P eventually for
odd a, since C<3/4. We also have log X=e^t log P.

In this band one may further require all middle q to be outside the
class 1 modulo 2J and all final r to be in that class, where
J=2^floor(L^0.25). Indeed the [local exceptional-prime estimate](Routing.md#why-most-receiving-bases-require-a-large-power-of-two-in-their-exponent)
excludes q≡1 modulo 2J and q with J not dividing e_q at a total cost
O(L^(−0.45) log t)=o(log t) on [Y,U]. Its local hypothesis holds since
each prime below P has at most one supplier, and log Y≫L^5. Count only
present middle primes in this exclusion. The order of q modulo its paired
r is 2k where J divides k, giving the claimed residue. This application
does not impose a growth condition on a.

This gives many large groups in the same band. Even their total number of
simple vertices can fit in the a+1 valuation budget. No contradiction to
unbounded a has yet been obtained.
