# A quadratic count on each side of the twice-odd factorisation

Write a=ν₂(n), Y=2^a+1 and s=ω(Y). Use binary logs.
Suppose along a family of unitary perfect numbers that s is bounded
and n/8^a is bounded above. When a=2m with m odd tending to infinity,
take the two coprime factors

    F_±=2^m+1 ± 2^((m+1)/2).

**For each sign separately** and every fixed 0<γ<1/2 there is
a prime p dividing that factor whose full block X_p has successor
divisible by ≫ (log a)² different simple Mersenne primes of n
of indices greater than a^γ. The two suppliers are distinct active
singleton heads, and the two sets of primes are disjoint. Together
with [Suppliers51](Suppliers51.md) this applies also with bounded
matching and bounded F in the notation of that note, in place of
bounded s. No density or geometric input is used.

There is a second application. Write a=2^v u with u odd. If
2^v≥a^δ for fixed δ>0, the conclusion holds for **every** d|u
with the supplier having ord_p(2)=2^(v+1)d, for any fixed
0<γ<δ/2. These suppliers and sets of primes are again disjoint.

## A group with a small relative error

Take F equal to either signed factor, or Φ_(2d)(2^(2^v))
in the second application. Write F=2^N f. For the signed cases
N=m and g=(m−1)/2, giving

    f=1 ± 2^(−g) + 2^(−2g−1).

In the second case N=2^v φ(d) and g=2^v d/rad(d). By the
Möbius product as in [ManySeed2](ManySeed2.md),

    f=(1+2^(−g))^μ(rad(d)) (1+O(2^(−3g))).

Select as roots the seed blocks on that sign, or those of the
specified exact order. For sufficiently large a the product of
the full root powers is F J/P, where J,P are positive odd integers
of log O(log a), P coprime to all the roots, and at every root
the valuation in J is strictly below the full one. In the signed
case P=1 by coprimality. In the cyclotomic case nonprimitive
copies cost at most log(2d) by lifting, and any extra copies at
primitive primes from Y beyond F have product dividing u/d by
lifting. In both cases the additional copies beyond Y have bounded
product by log(VH)≤log(n/8^a)+2s in [Active50](Active50.md).
In particular these groups are nonempty for large a.

Attach as leaves the simple odd nonseed primes dividing a root
successor. They have unique suppliers and cannot be shared.
Let U be the product of odd successor parts of the roots divided
by all attached primes, times the product of the odd successor
parts of the leaves. This is a bounded odd integer. Indeed unused
root payments go into V or into repeated nonseeds, whose full
powers have product ≤H³ by [ManySeed2 (5)](ManySeed2.md).
The leaf odd parts multiply to at most H.

Write A for the product of the abundance ratios of all these
vertices. Direct cancellation yields

    R=A f=2^t P U/J,       t=Σ ν₂(X+1)−N.

Thus R and its reciprocal have rational height O(log a) in bits
since 1≤A≤2. Delete vertices in increasing order of X. The same
formula holds on the remainder with J and P fixed and U updated
by replacing the deleted terminal's odd output h by X, exactly
as in [LargeGroupCost](LargeGroupCost.md).

## The exact crossing cannot occur

At no stage can the remaining abundance times f equal one.
After a deletion a removed root's entire power divides the
updated U, or if only leaves were deleted a removed leaf
divides U. In either case PU=J is impossible.

Initially only f<1 needs checking. Equality would imply
A−1=O(2^(−g)), so every vertex has log at least g−O(1).
If J>1, let p be its least prime factor. This is a root base
of log O(log a), with p>3 (three cannot divide Y for even a).
At even exponent, every prime dividing X_p+1 is 1 modulo four
apart from two, and any attached leaf q would contribute
(q+1)/2 to U, impossible. With no leaf (X_p+1)/2 already
contradicts bounded U. At odd exponent, the odd part of p+1
is nontrivial since p>3 dividing Y cannot be Mersenne.
Its prime factors are too small to be leaves, so they divide U,
contradicting minimality in PU=J.

If J=1, equality forces P=U=1. All leaves are then Mersenne
primes, each root has a leaf since its binary valuation in X+1
is at most two, and each leaf index is an odd prime. Put
x=2^(−g). Equality requires A−1=x+c x²+O(x³) with c=1/2 for
the signed case and c=0 for the cyclotomic case. A leaf of
index ≤g contributes at least x/(1−x) to A−1. For the case
c=0 note more precisely that the Möbius expansion with negative
linear term is f=(1+x)^(−1)(1+O(x³)), so A−1=x+O(x³)
in that case. Thus all indices exceed g. Each root can be paired
with a different leaf q and is at least 2q−1. As in ManySeed2,
the sum of 2^(−i) over odd prime indices i>g is at most
(2/3−1/32)x since one of the first three odd indices is divisible
by three. Hence ln A ≤ (3/2+o(1))(2/3−1/32)x, impossible.

## Stopping on either side of one

Start at 1/R for the original group and multiply by the abundance
of deleted vertices. The current rational is 1/(A_remaining f).
For f>1 this stays below one. For f<1 stop immediately on crossing
above one. This is legitimate even if the crossing were at the
start. Above one the excess is O(2^(−g)), forcing the logarithm
of the rational numerator to be at least g−O(1) by integer spacing.
Equality has just been excluded. Below one, if the next log(X+1)
is z then the deficit is at most K 2^(−min(z,g/2)) with K=O(a+1)
since the entire solution has at most a+1 odd bases. Use a final
sentinel at g/2, also when the list is exhausted.

First absorb all vertices with log(X+1)≤a^γ+1, stopping on a
crossing. Their total log is O(a^(2γ)+1) by distinct Mersenne
indices and boundedly many roots and non-Mersenne leaves (their
odd parts multiply to at most U). A crossing here is impossible
since this and log a are o(g). Now use the
[scale iteration](ScaleDensity.md#iterating-across-exceptional-rows)
with only roots and non-Mersenne leaves exceptional, all other
successors powers of two. Use the initial height O(a^(2γ)+log a).
Before a crossing every prefix has the required positive deficit.
If the crossing occurs before the sentinel, include that vertex
as the last vertex of its run. The iteration uses only prefixes
strictly before each processed vertex to bound its size.
At termination the log numerator plus log(2K) is at least
g/2−O(1), either by crossing or by spacing at the sentinel.
There are boundedly many runs. Thus if l ordinary vertices were
processed, the scale iteration gives

    log(g/(a^(2γ)+log a)) ≪ 1+√l.

The left side is ≫ log a by the hypotheses. Pigeonhole the
resulting leaves among the boundedly many roots. Two simple
prime factors of an odd successor part exclude a predecessor
and force an active head. A seed cannot have a follower.
This proves the claims subject to review of the written arguments.
