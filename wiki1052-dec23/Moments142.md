# Separating groups with the same large lost prime

**Proposed elementary bound, independent of entropy equality.** For
a unitary perfect n let a=ν₂(n), T=τ(oddpart(a)), L=log T. Use
binary logs except for ln. Put Y=2^a+1, let S consist of its prime
divisors and write X_p for a full odd prime power of n. Set

    h(X)=oddpart(X+1),   V=(∏_{p in S} X_p)/Y,   H=∏_{q outside S, odd} h(X_q).

As T tends to infinity the draft gives

    log(VH) ≫ T L log L log log L,                               (1)
    log(n/8^a)+Σ_{p in S} ν₂(X_p+1) ≫ T L log L log log L.

The second follows from [ScaleDensity](ScaleDensity.md). This gains
a factor log log L over [ManySeed2](ManySeed2.md) without a
factorisation condition. If a=bc with c odd, τ(c)≥ηT and b≥T^ρ
for fixed η,ρ>0, the same method gives **log(VH) ≫ T L²** without
any restriction on the size of repeated primes of c. The constants
in this variant can depend on η and ρ. [Windows53](Windows53.md)
retains its stronger result under its additional hypothesis.

The point is that one large loss P can occur at many indices.
Rather than pay log P at each index, compare two groups at that
same P. If their smallest vertices are very large, prime powers
in the logarithmic series isolate enough distinct moments to
distinguish them. No bound on n or on the number of Mersenne primes
is assumed. The argument still allows large VH and says nothing
for bounded T.

## Setup

For (1) use the decomposition of ManySeed2 with b≥L^12 instead
of L^5. Move one half power at least L^12 if possible, otherwise
move 24 half powers at least √L each. The same counting proof
gives τ(c)≥2^(−24)T. In the variant take the given decomposition
and decrease ρ if necessary to at most 1/4.

Retain d|c with d≥√c and omit gains and first losses as in
ManySeed2. There are ≫T such groups. Recall the facts used below.

* F=Φ_(2d)(2^b), g=bd/rad(d), f=F/2^(bφ(d))=1+O(2^(−g)).
  Each group has roots with ord_p(2^b)=2d, thus p≥2d+1, and
  leaves the simple odd nonseed primes paid by the roots. Groups
  are disjoint. A leaf is strictly smaller than its root.
* The root product is F J/P, where J is the group's augmentation
  and P is 1 or a prime with P²|d and P|g. For each fixed P>1
  its losing indices have the form i(P) P^j with a single i(P)
  coprime to P. There are ≤L distinct lost primes.
* Put U equal to the product of root odd successor parts divided
  by the product of leaves, times the product of the leaf odd
  successor parts. Then Σ log(UJ)≤4 log(VH). For abundance A
  over the group, R=A f=2^t P U/J with integral t. This also
  holds after deleting the smallest vertices in increasing order,
  with A,t,U updated and J unchanged. Deleting a terminal X
  replaces U by U X/h(X). A nonempty deletion leaves in U a
  prime base from a deleted vertex of that group, by ManySeed2.
* Write z=log(X+1) and let m(B) count leaves with z<B. The
  sum of ln(1+1/X) over vertices with z≥B is
  O((1+log U+m(B))2^(−B)) for the original U. Leaves and
  childless roots with h>1 number at most log U. Those with h=1
  have distinct integer z, giving a geometric bound. Pair every
  other root with a distinct leaf. If that leaf has z≥B its
  log abundance dominates the root's. Otherwise count the root
  separately at cost O(2^(−B)) per smaller leaf.

Suppose the proposed assertion fails along a sequence. Write
M=L log L log log L for (1), or M=L² for the variant. Discard
o(T) groups to ensure log(UJ)=o(M) uniformly by Markov's inequality.

## Small losses

Take log P≤L³ in (1). Discard groups having a vertex with z≤L^8
and h<√T. There are O(L^8 √T)=o(T) by distinctness of the
pairs (ν₂(X+1),h). In a surviving group the number of vertices
with z≤L^8 is o(log L log log L), since each original terminal
in this range costs ≥L/2 bits in U and every other such root has
a distinct smaller leaf.

Apply the short proof in Windows53 with its upper scale replaced
by L^8 and lower scale by L^5. For clarity the starting rational
1/(Af) has log height O(L³), and the root and leaf coefficients
cost ≤log U. Throughout the dyadic window the abundance of the
prefix z<B times the starting rational is strictly below one.
Equality is excluded by the unchanged deletion and least-prime
argument of [LargeGroupCost](LargeGroupCost.md) with cost cap L³
and g≥L^12. Excess would be O(2^(−g)), impossible since the
log numerator is O(L³)+o(L^8 log L log log L)=o(g). The deficit
is at most O((1+L³)2^(−B)) by the tail estimate. Hence
[AdaptiveForest](AdaptiveForest.md), formula (5), with D=3 log L
requires ≫log L log log L vertices in this depth-one forest, a
contradiction. In the variant use the same polynomial window
[T^(ρ/2),T^(3ρ/4)] as Windows53 for log P≤L³. This applies
group by group since only the loss at the given index is used.

## Large losses with a small vertex

Now log P>L³. We have J=1 since every root exceeds P. Discard
indices with j<10K where K=ceil(L²), costing O(KL)=o(T).
Then g≥P and roots have log size ≥10K log P. Discard groups
with a vertex of z≤T^(1/3) and h<√T, costing O(T^(5/6)).
The number of vertices up to that scale is o(L) per group
by the same terminal charge, in both versions.

Suppose a vertex has z≤T^(1/5). Choose a dyadic B between
T^(1/4) and T^(1/3) such that Σ_{z<B} z<B/10. Indeed summing
the ratio over all these scales costs ≤2 per vertex, and there
are order L scales. Delete the nonempty prefix z<B. The new
odd U' has log ≤log U+B/10<B/8, and

    R'=2^t' P U' = 1+O((1+L³)2^(−B)).

Here g≥P≫B. For fixed P,B all such U' are identical. In fact
the ratio of two R' is a power of two times U'₁/U'₂. Orient
it with nonnegative exponent. Unless it equals one its distance
from one is ≥2^(−B/8), a contradiction. Oddness then fixes U'.
The deleted prime base in U' is distinct across groups. Thus
there are at most B/8 such groups per P,B, costing o(T) in all.

## Large losses with no small vertex

For fixed P all remaining groups share the same R and U by the
same ratio argument without deletion, since every z>T^(1/5).
R differs from one by ≥1/(2PU), by clearing the power of two.
The error O(2^(−g)) is negligible compared with this gap, so
R>1. Put S₀=floor(−log(R−1)). The tail bound and the contribution
from the smallest vertex give

    T^(1/5)−O(log L) ≤ S₀ ≤ log P+L³+2,
    min z = S₀+O(log L).

The group is nonempty since f alone cannot give this gap.
All roots have z≥5K S₀ for large T. For a leaf write
X+1=h 2^t, with t integer. Then t≥S₀−2L³, and some such t is
within 2L³ of S₀.

For each P consider the intervals of radius T^(1/10) about

    S₀,      k S₀/r   (k prime ≤K, 1≤r<k).

Distinct centres are separated by ≥S₀/K². A noncentral
centre identifies k uniquely since the fraction is reduced.
Discard all groups having a leaf in these intervals (measured
by t) with h<√T. The total cost is O(L K² T^(1/10)√T)=o(T)
by distinctness of (t,h). Now every group has o(L) leaves
in the intervals since their h multiply to a divisor of U.

Suppose two groups remain for one P. Among powers of four
B in [L^10,T^(1/20)] choose one with neither group having
B<|t−S₀|≤4B. There are order L choices and o(L) obstructions.
In each group let C consist of leaves with |t−S₀|≤B.
Both lists are nonempty. Exclude primes k≤K whose noncentral
intervals meet either list of all leaves. This costs o(L)
primes. For each remaining prime k we claim

    Σ_{X in C₁} (X+1)^(−k) = Σ_{X in C₂} (X+1)^(−k).           (2)

Indeed ln A differs between the two groups by O(2^(−P)).
Removing roots changes this by O((1+L³+K S₀)2^(−5K S₀))
per group since m(5K S₀)≤5K S₀+L³ by distinct integer
indices for h=1. This polynomial factor is harmless.
Expand the remaining leaf logs as Σ_{r≥1} 2^(−rt)/(r h^r).
The tail r>K is O((1+L³)2^(−(K+1)(S₀−2L³))) by the minimum
t and the geometric sum over distinct t with h=1.

In the signed difference with r≤K, every term except r=k
from the two central lists has |rt−kS₀|>3kB. For r=k use
the empty annulus, for r<k the excluded satellite intervals,
and for r>k the minimum t. The terms later than this gap
have total magnitude O(K(1+L³)2^(−kS₀−3kB)), again by
distinct indices for h=1. Multiply by

    Q 2^(kS₀−2kB),    Q=K! (U₁ U₂)^K.

Earlier terms become integers, since Q clears all coefficient denominators.
As log Q=O(K L³)=o(B), the central terms contribute o(1)
after scaling. All later terms and
the preceding approximation errors contribute o(2^(−3kB)).
The earlier integer must vanish. The central sum is a
multiple of 2^(−3kB), so also vanishes, proving (2).

The two lists have disjoint positive values 1/(X+1). A nonzero
linear combination of m distinct positive exponentials x_i^s
has at most m−1 distinct real zeros, by dividing by the first
exponential, differentiating and applying Rolle's theorem
inductively. Here m=o(L), whereas the elementary prime count
π(K)≫K/log K leaves more than m exponents in (2). This is
impossible. At most one group survives per P, completing the
contradiction.

## Checks and limitations

Run `python3 check_moments142.py` with SymPy. The [checks](moments142.log)
test rational separation, a first-moment collision, exact cluster
isolation and sample moment matrices. They do not prove the
asymptotic estimates or the inherited forest and accounting lemmas.
This is a research draft for independent review.
