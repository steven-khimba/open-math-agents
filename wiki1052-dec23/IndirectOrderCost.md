# Orders on paths through simple primes

Let n be unitary perfect, e_b=ν_b(n), a=e₂, and use natural logs.
Draw b→r when r divides b^e_b+1. A simple prime here is an odd
prime of exponent one. Each simple prime has a unique supplier
by the unitary identity. Write ωₒ for the number of distinct odd
prime factors and τₒ for the divisor count of the odd part.

Consider an entire path

    b → r → … → p → q,                                            (1)

with r through p simple and b either 2 or repeated. We allow r=p,
q=2 and q=b. Call b the source of p and r the first simple prime.
Both are determined by p. Indeed following suppliers backwards
while they are simple strictly increases the prime, so must stop.
Write

    F(p)=exp((1/1000) √(log p/log log p)).

**Single repeated prime.** Outside a set of simple p≥T of reciprocal
sum O(1/log log T), uniformly in n, every return (1) with q=b has

    r/p ≥ F(p)     or     ωₒ(e_b) ≥ F(p).                         (2)

The second alternative forces both log e_b and log(a+1) ≫ F(p),
by the [primitive divisor argument](DirectOrderCost.md#from-the-exponent-to-the-binary-row).
The [direct estimate](DirectOrderCost.md) is stronger when r=p.
Here there is no bound on the number of intermediates.

**Several repeated primes.** With the same exceptional weight, on
every path (1) at least one of the following holds, where
X is the power of two with X≤p<2X and Y=X/q.

* r/p ≥ F(p).
* log b > Y^(1/4).
* ωₒ(e_b) ≥ F(p).
* There are at least F(p) distinct sources b′ of simple p′ in the
  same band paying q. These witnesses can all be required to have
  log b′≤Y^(1/4), ωₒ(e_b′)<F(p′) and r′/p′<F(p′), with r′ the
  first simple prime for p′.

In fact the exceptional set can exclude **all** paths of the
last type from any prescribed list of up to F(2X) eligible
sources per q and band. The lists may depend on the entire graph.
This permits choosing the most frequent sources first.

On a directed cycle apply (1) to each maximal run of simple primes,
taking p at its end. Outside the exceptional set every simple
p≥T has no simple successor, so is already at such an end on
every cycle containing it. In the last alternative all the other
witness paths need only end at q. If one restricts attention to
paths on cycles, the witnesses can be required to be on cycles
too, by choosing the lists within this family. This works even
when cycles overlap, with no bound on their lengths. We count
each p once in the exceptional sum.

## Discarding very large factors and simple successors

Put h=log X and L=log h. As in [DirectOrderCost](DirectOrderCost.md#counting-in-one-band),
the upper sieve for primes q and mq−1 discards O(X/(hL²)) primes
p with any q|p+1 above X exp(−h/L²). Thus for every remaining q,

    y=log Y ≥ h/L²,     S=√(y log y),     z=exp S,     M=exp(S/100).

Every simple successor q can be supplied by at most one simple p.
Discarding its suppliers costs at most X exp(−h/L²) more per band.
Here q=2 is always treated as a stopping point, even when a=1.
We have M/2>F(2X) for large X, uniformly in the remaining q.

## A bound for arbitrary families of sources

Fix q. Let B be **any** set of possible sources satisfying

    Σ_{b∈B} log b ≤ Y^(1/2),
    #{primes l>z dividing some e_b for b∈B} ≤ √z.                (3)

We claim that the number of p in the band satisfying (1) with
b∈B and r≤Mp/2 is O(Y exp(−S/25)). The second test counts the
union of prime divisors, even if the same ones recur often.

Compose the steps x=m x′−1 from r down to p, with each m even
and at least two. This gives

    r=A p−C,        0≤C<A,        1≤A≤M.

Indeed r>A(p−1), and for the empty chain take A=1,C=0. There
are at most M² pairs of integers (A,C), independently of the
number of ways to factor A. Fix one such pair. The half-order
d=ord_r(b)/2 divides e_b and r−1, and r divides b^d+1.

For d≤Y^(1/5), every such r divides the product over b∈B and
1≤i≤Y^(1/5) of b^i+1. Its log is O(Y^(2/5) Σ log b)=O(Y^0.9).
This bounds the number of r, each determining p for the fixed pair.

For any D|d write p=qk−1. We then have

    Aq k ≡ A+C+1 mod D.

Consequently gcd(Aq,D)≤2M whenever there is a solution. Since
k ranges over an interval of length Y, this gives at most

    2MY/D + 1                                                      (4)

choices for p. This also covers q dividing D or sharing a factor
with A. If d has a prime divisor l>z, use D=l and (3), obtaining
O(MY/√z+√z) possibilities.

Otherwise, for d>Y^(1/5), extract a divisor D by multiplying
prime factors with multiplicity up to the first crossing of Y^(1/5).
Then Y^(1/5)≤D≤Y^(1/5)z<Y and every prime factor of D is at
most z. Set s=log(y/S)/S. As in the [direct count](DirectOrderCost.md#counting-in-one-band),
the sum over all such integers satisfies

    Σ 1/D ≤ exp(−s y/5) ∏_{l≤z prime} (1−l^(s−1))^(−1)
           ≤ exp(−(y/S) log(y/S)/5 + O(log S+y/S))
           ≤ exp(−0.08 S).

Indeed s→0, z^s=y/S, and convexity gives
Σ_{l≤z} (l^s−1)/l ≤ (y/S−1) Σ_{l≤z} log l/(l log z)=O(y/S)
over primes, by Mertens. Also (y/S)log(y/S)∼S/2. Apply (4)
and sum over the pairs (A,C). The total is

    O(M²Y^0.9 + M³Y/√z + M²√z + M³Y exp(−0.08 S))
      ≪ Y exp(−S/25),

as claimed. In this part of the proof primality of the interior
vertices is immaterial. The affine relations and the primality of
r suffice.

## Applying the bound simultaneously

For each q choose up to floor(F(2X)) sources with log b≤Y^(1/4)
and ωₒ(e_b)<F(2X). They satisfy (3), since F(2X)≤M/2. Include
the list consisting only of q itself as a separate application
when ωₒ(e_q)<F(2X), using log q≤h≤Y^(1/4) for large X.
The total count over all q for these two applications is

    ≪ XL exp(−c √(h/L))

for some c>0, by Σ_{q≤X} 1/q ≪ L. Together with the first
discards, summing reciprocal weights over dyadic bands meeting
[T,∞) costs O(1/log log T). This proves (2).

To obtain the many-source assertion, form the set of sources in
the fourth alternative for each q, using only witnesses that
satisfy all three displayed restrictions there. Choose the most
frequent floor(F(2X)) sources, or all if fewer exist. A path
violating the first three alternatives and surviving the discard
has a source outside this list. Thus the original set has more
than floor(F(2X)) members. The same proof applies to any prescribed
subfamily of paths, in particular the paths lying on cycles.
Exceptional sets for a fixed finite number of choices can be united
at the cost of the same order of reciprocal weight. No simultaneous
claim over all possible lists is required.

## A polynomial variant

For any given q and band, one can instead allow a set B satisfying

    Σ_{b∈B} log b ≤ Y^0.1,       Σ_{b∈B} τₒ(e_b) ≤ Y^0.05.

Uniformly for these choices the number of p with r/p≤Y^0.05/2
is O(Y^0.9). Indeed take M=Y^0.05 in the affine count. For
d≤Y^0.35 the product argument costs O(M² Y^0.7 Y^0.1).
For larger d there are at most Y^0.05 possibilities for d,
since e_b/d is odd. Using D=d in (4) costs
O(M² Y^0.05 (M Y^0.65+1)). These estimates prove the assertion.

In particular, for any fixed K, outside the same order of
exceptional reciprocal weight every return to q=b with
e_q≤(p/q)^K has

    r/p ≫ (p/q)^0.05.

Use B={q}, log q≤h, the elementary divisor bound τ(e)=e^o(1)
and Y≤p/q<2Y. Summation over q again works since Y≥exp(h/L²).
The result constrains the expansion along the simple part of the
path. It allows a large first simple prime, as well as many
different repeated sources in the general case. It does not
give finiteness or exclude a limiting contribution from fixed
small powers.
