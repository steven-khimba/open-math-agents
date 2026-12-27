# A local cost bound for groups with no small terminal

This is a quantitative refinement of the last part of
[Moments142](Moments142.md). It works **at one fixed lost prime**
without a global bound on the number of groups or on log(VH).
The new ingredients are an additive gap in the binary exponents
and a count of the groups using many pure powers of two in the
relevant intervals. The argument does not assume entropy equality.

## Statement

Use the groups of Moments142 for a fixed decomposition a=bc,
c odd. Fix any lost prime P and retain any subset of its groups
after removal of gains and first losses. Write z=log₂(X+1) for
the size of a vertex X. A terminal is a leaf or childless root.
The smallest vertex is a terminal. Write cost=log₂(UJ) as there.

For all sufficiently large integers M, put K=ceil(100 M log₂ M).
At most O(M K²) groups at P satisfy both

    cost ≤ M,       every terminal has z > 20000 M² K².          (1)

The constants are absolute. An empty group counts as having
no small terminal. In particular for any collection of D groups
at P, as D grows, either at least half contain a terminal with

    z ≤ D^(4/3)/(log₂ D)^(2/3),

or their combined cost is ≫ D^(4/3)/(log₂ D)^(2/3).
Indeed choose M=floor(c₀ D^(1/3)/(log₂ D)^(2/3)) with c₀
a sufficiently small absolute constant. Then the exceptional
count is at most D/4 and the cutoff in (1) is at most the
displayed size. At least D/4 groups must pay more than M if
the first alternative fails. The combined cost is ≤4 log₂(VH)
by the disjoint accounting in ManySeed2. The dichotomy does not
exclude many small terminals.

## Normalisation

Below, log means log₂ except in ln. Indices losing P have the
form i(P) P^j. Remove j<10K, costing at most 10K groups. Then
g≥P^(j−1), and roots have log size ≥10K log P. Let A be the
group abundance and f its normalised cyclotomic factor. Recall

    R=A f=2^t P U/J,     f=1+O(2^(−g)).

J is supported on the roots, all larger than P. Thus R≠1 by
oddness and P not dividing J. Since 1/2<R<4 eventually, the
reduced denominator is at most max(J,2PU)≤2^(M+1) P.
In particular the error in f is negligible relative to |R−1|,
uniformly even if P is small. Hence R>1 and A−1 is comparable
with R−1. This also excludes an empty group.

For groups satisfying (1) the tail bound of Moments142 at the
smallest vertex gives R−1≪(M+1)2^(−20000 M² K²). Consequently
log P≥20000 M² K²−O(M) and J=1. The ratio of any two R values
is a power of two times U₁/U₂. Orient it with nonnegative
exponent. Its distance from one is either zero or at least
2^(−M). Hence the groups share the same R. Set S=floor(−log(R−1)).
As each smallest vertex contributes at least 2^(−z) to A−1,

    10000 M² K² ≤ S ≤ log P+M+1,     min z=S+O(log M).

Roots have z≥5K S. For each leaf write X+1=h 2^t with h odd.
The product of all such h divides U. Thus every t≥S−2M and
some t lies within 2M of S, for all sufficiently large M.

## Count the interfering terms

Take the interval about S of radius 256 M². For each prime
k≤K and 1≤r<k take the interval about kS/r of radius
256 M² k/r. These intervals are disjoint. Indeed the centre
fractions are distinct in lowest terms, including 1/1, and
after multiplying by the two denominators the centre distance
is at least S while the sum of radii is at most 512 M² K².

There are O(M² K²) integer positions in their union. For a
fixed k the bound is O(M² k log k) by harmonic summation.
Sum over primes using π(K)≪K/log K. A leaf with h=1 at
position t is uniquely 2^t−1, available to only one group.
Discard groups with more than M such leaves in the union.
This costs O(M K²) groups. Each remaining group has at most
2M leaves there, including those with h>1 by the cost bound.

Take two remaining groups. Among the 4M+1 disjoint annuli

    B < |t−S| ≤ B+32M,       B=32M i,     1≤i≤4M+1,

one is empty in both lists, since B+32M≤256 M².
Let C₁,C₂ be the nonempty leaf lists with |t−S|≤B.
Discard a prime k when any leaf of either group meets one of
its noncentral intervals. At most 4M primes are lost since
each noncentral interval identifies a single k.

## Exact isolation of a power sum

Fix a remaining prime k. Subtract the natural logs of the
abundances. The difference is O(2^(−g₁)+2^(−g₂)) since R is
common. The roots contribute O((M+K S)2^(−5K S)) by the
tail bound, using at most 5K S+M leaves below 5K S.
For leaves expand

    ln(1+1/X) = Σ_{r≥1} 2^(−rt)/(r h^r).

All terms r>k have total magnitude O((M+1)2^(−(k+1)(S−2M)))
using geometric summation for h=1 and at most M other leaves
per group. For r≤k the only exponents rt within k(B+32M)
of kS are from r=k and the central lists. In particular r<k
cannot occur there by the excluded intervals.

Put Q=k!(U₁ U₂)^k, so log Q≤3kM eventually. Multiply the
signed sum by Q 2^(kS−16kM). All terms earlier than the
central interval become integers, clearing every denominator.
The scaled central contribution has absolute value at most
4M 2^(3kM+2kM−16kM)=o(1). It lies on the lattice

    2^(−k(B+16M)) ℤ.

Later terms with r≤k before scaling total at most
O(k(M+1)2^(−kS−k(B+32M))) by the same geometric summation.
After scaling this and all the approximation errors are little-oh
of the lattice spacing, uniformly for k≤K. Hence the earlier
integer is zero and then so is the central contribution. Thus

    Σ_{X in C₁} (X+1)^(−k) = Σ_{X in C₂} (X+1)^(−k).

There are more than 8M primes up to K for large M. For instance
the central binomial coefficient at 2n≤K is at least 4^n/(2n+1)
and divides lcm(1,…,2n) by the floor formula for valuations.
Taking n=floor(K/2) gives the needed lower bound. After exclusions
there are more than 4M exponents, contradicting the elementary
Rolle argument in Moments142 for at most 4M distinct exponentials
with nonzero coefficients. Therefore at most one group survives.

## Checks and limitations

Run `python3 check_local143.py` with SymPy. The [finite replay](local143.log)
tests the annulus count at its occupancy limit, disjoint rational
intervals, sample prime counts and exact denominator clearing.
The proof is informal and relies on the earlier group allocation
and tail bounds. In particular (1) says nothing about a single
group at each lost prime, or about groups with a small terminal.
