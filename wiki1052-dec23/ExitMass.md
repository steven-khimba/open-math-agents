# How much must leave after removing self-returns

Use binary logs. Let n be unitary perfect, a=ν₂(n), t=log log a,
and G the divisor factor of [DoubleLabels](DoubleLabels.md). Select
paths from 2 back to 2 with nonempty odd interiors, distinct within
and across interiors, and full prime payments. Write h for the final
binary valuation, J for the sum of logs of full interior powers divided
by their incoming payments, B=a+1−Σh+2J.

**Result.** For any fixed C, assume B≤C G√(at). For each repeated
odd prime q let k be the largest power of two dividing e_q=ν_q(n).
Put

    K=2^ceil(log log t),     L=floor(log t/(2 log log t)).

Thus log t≤K<2 log t. Fix any set S of at most L odd primes.
Take the factors of q^k+1, which divides q^e_q+1. If k<K continue
at every simple odd child x (exponent one in n), replacing x by
the factors of x+1 until only 2 and repeated primes remain. If
k≥K use q^k+1 directly. Call the final product F_q. Define

    U_q = part of F_q away from 2, q and S,
    W_q = min(q,U_q).

These are actual payments. The expansion at q uses only the copies
in q^k+1, which need not exhaust the first payment. In particular
**none of the returns to q counts towards W_q**. For k<K every
factor of U_q goes to another repeated prime. For k≥K every
prime in U_q is 1 modulo 2K by the order of q there.

There are ≫_C G√(a/t) selected paths of simple primes whose last
prime has successor 2^h u with u odd, log u=O_C(t), and

    Σ_{q|u prime} log W_q ≥ (1−o(1)) t.                           (1)

All q|u have ≥√a/(log a)^M distinct simple terminal suppliers for
a constant M=M(C). Each q counts **once** in (1). For a single
path the product of U_q over these q divides n, even if several
outputs go to the same target. This follows by the valuation
identity since simple interior rows have unique suppliers and
different repeated roots cannot use the same simple interior.
The bound must not be summed over paths without accounting for
shared q.

The paths may be required to work simultaneously for all S of
size ≤L drawn from primes ≤2^(t/log t). In particular either some
onward payment outside the self-returns reaches a prime above
that cutoff, or there are more than L different such destinations
for **each** retained path. One further fixed S with arbitrarily large
elements can also be tested at the same time.

Under the tighter hypothesis B≤(3/√5−ε)G√(at) of
[SeparatedSupply](SeparatedSupply.md), retain its internal payment
conclusion and log u≤1.55t. Then for any prescribed list T of at
most t^(11/4) primes we can also require on the same paths

    Σ_{q|u, q>t², q outside T} log W_q ≥ 0.03 t,
    Σ_{q|u, q>t²} log W_q ≥ 0.44 t.                               (2)

These strengthen [ExitSupply](ExitSupply.md), which allowed the
selected exit to return to q and measured incoming payments.

## A bound for the cost of specifying q

Work in a band 2^j≤q<2^(j+1), j≥1. Put m=L+1. We show uniformly

    Σ_{repeated q in band} 1/W_q
       ≪ (K(j+2))^4 binom(4K(j+2)+m,m).                          (3)

Roots with W_q=q cost at most one together. First consider k<K.
Let b be the number of simple rows expanded. Their abundance A is
less than two by unitary perfection. Thus

    F_q=(q^k+1)A < 2(q^k+1),     2^(b+1) divides F_q.

In particular b≤2K(j+2). Each simple row has only one supplier,
and after the first step sizes strictly decrease.

If there is a leaf whose successor Y is not divisible by q, use
one such Y, including Y=q^k+1 for a root with no simple child.
These Y are distinct across roots by uniqueness of suppliers and
unique factorisation, as in ExitSupply. Write Y=V w with V
supported on {2}∪S. Then w divides U_q and Y≤F_q. For each V,
summing 1/W_q=1/U_q≤1/w over the possible w costs O(K(j+2))
by the harmonic sum.

Otherwise every leaf pays q. Every simple row is at least q since
each leads down to such a leaf. Write F_q=q^i V U_q with V
supported on 2 and S excluding q. Here b≥1 so 4 divides F_q.
Consequently i<k, since 4q^k>2(q^k+1). Put d=k−i. Then

    q^d < V U_q ≤ (q+4(b+1))^d.                                  (4)

Indeed A≤exp(b/q) and A<2 imply A≤1+2b/q (use the chord up to
one, then the bound two). Thus (1+q^(−k))A≤1+4(b+1)/q.
Use d≥1 to get (4). For fixed d,V,U_q only O(K(j+2)) integers
q are possible by the interval width. Sum 1/U_q for U_q<2^(j+1)
and allow d≤K. In both cases log V≤4K(j+2), giving at most the
binomial coefficient in (3) by counting nonnegative exponent
vectors of bounded sum. This proves the small-k contribution.

For k≥K and U_q<q adapt the exponent detection of
[PowerPaths](PowerPaths.md#large-powers-of-two-by-detecting-the-exponent).
Some odd prime r of q^k+1 satisfies

    1+log k ≤ ν₂(r−1) ≤ ν₂((q^k−1)/2) ≤ log k+2(j+1).

If r is outside S then r≤U_q<q, allowing O(j+1) choices for
log k. Otherwise each r in S gives O(j+1) choices. The part
on S exceeds q^(k−2) since the binary part is two. Thus S is
nonempty, and some prime in S contributes at least q^(k/(2L)).
For each k and chosen prime take its least power N reaching
2^(jk/(2L)). Let D be the least power of two ≥4L. Eventually
D divides k since K/L tends to infinity. Then q^(k/D)<N and
its D-th power is −1 modulo N. There are at most D residues
by cyclicity at odd prime powers. This gives O((L+1)^3(j+1))
roots, enough for (3).

## Passing the cost to the terminal label

Put δ=1/log log t. From (3),

    Σ_q q^(−δ)/W_q ≤ t^(1/2+o(1)),

over all repeated odd q. Indeed the binomial is at most
(C₀ K(j+2)/m)^m. Bound (j+2)^(m+4) 2^(−δj/2) by
(C₁(m+4)/δ)^(m+4) by differentiation, and sum the remaining
geometric progression. The log of the bound is at most
m log(K/δ)+O(m+log(Km/δ))=(1/2+o(1))log t.

For 0≤s<1 put λ=1−s. Since W_q≤q,

    q^(−s−δ) W_q^(−λ) ≤ q^(−δ)/W_q.

We may omit the W cost at a set of primes T' if
Σ_{q in T'} q^(−s−δ)=o(t δ²). To count u supported on repeated
odd primes weight it by u^(−s−δ) times the product of W_q^(−λ)
over distinct q|u outside T'. Its sum over u has log o(t δ).
Indeed each Euler factor is one plus the first-power weight
divided by 1−q^(−s−δ), whose denominator is ≫δ.

For log u≤Mt and with sum of log W outside T' at most Rt, the
number of labels is consequently at most

    2^(((s+δ)M + (1−s)R)t + o(t δ)).                             (5)

For (1) take T' empty, s=0 and R=1−(M+3)δ. For (2) take M=1.55
in (5). First use T' consisting of T and the primes ≤t²,
s=7/11, R=0.03. Then use only primes ≤t², s=1/2, R=0.44.
The leading coefficients are respectively 0.99727… and 0.995.
The omitted prime sums are o(t δ²) by comparison with the first
O(t^(11/4)) and O(t²) integers, using the extra δ in the exponent.
The number of simultaneous choices of S has log O(L t/log t)
=O(t δ). For a precise margin in (1), there are at most
(1+2^(t/log t))^L choices, with log ≤(1/2+o(1))t δ. Thus
all exceptional sets together have ≤2^((1−δ)t) labels eventually.

## Returning to the original paths

For general C use the divisor groups and shortened inputs from
[DoubleLabels](DoubleLabels.md), with Z=ad/v and d/v≥a^(−1/20).
Call a path cheap if its shortened log cost D is below
(C+1)h√(t/Z). The same collision gives h≫_C√(Z/t),
h≪_C√(Zt) and D≤M₀t for some fixed M₀. Discard small interior
bases and repeated powers as in DoubleLabels, losing o(ηZ)
in first bits per group. Now log u≤M₀t. Remove any path paying
a factor of u with fewer than √a/(log a)^(M₀+3) distinct simple
terminal suppliers. This removes at most √a/(log a)^3 paths
**globally**, costing O_C(t√a/(log a)^3) after weighting each
first log by √(t/Z), since each removed path costs O_C(t)
in that measure.
All remaining factors are repeated. Apply (5) with M=M₀.
There are O_C(√(Zt)/log a) classes per group and u identifies
a path in its class. Hence the exceptional labels cost
O_C(Zt 2^(−δt))=o(ηZ) first bits there.

Unused bits pay full cost, and noncheap paths cost at least
(C+1−o(1))√(t/Z) per first bit. Summing as in the final section
of SeparatedSupply leaves ≫_C G√(at) weighted first bits on
the survivors. Each contributes O_C(t), proving (1).
For (2) use precisely the cheap threshold and preliminary
discards of SeparatedSupply instead.

This does not prevent transfers between different roots, including
cycles of length greater than one. [Lean](ExitMass.lean) checks
local inequalities ([axioms](ExitMass.log)). The argument above
is written. [Exact tests](check_exit_mass.py) include synthetic
trees in which every leaf pays the starting prime ([output](exit_mass.log)).
