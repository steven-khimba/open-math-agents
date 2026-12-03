# Five bounded ordinary leaves for the pure Fermat 3^11 branch

Let a=2^t, with t≥94, and take a putative unitary perfect
balance with repeated part 3^11. The ordinary Fermat packet
has gain

    G = R/(1+2^(-2^t)),   R=6561/4096.

The known fixed core is {7,17,67,83,331,661}, and none of
these primes occurs in the Fermat packet. Ordinary 5 and 11
are mandatory leaves, 19 is the unique supplier of 5, and
the packet has eight units of 3-charge. The terminal charge
is exactly one and its supplier exceeds 2^95. See the
existing forced-prime and terminal-charge reductions in
[charge bounds](q3-charge-bounds.md) and [reserved cuts](../scouting/fermat-e11-reserved-cuts.md).

The charged terminal prime is congruent to 1 modulo 4, so
its shift has one factor of 2. If it were a leaf, its shift
would be 2·3, giving the prime 5, below the terminal lower
bound. Hence the charged terminal is internal, and at most
five charged leaves can occur apart from 5 and 11. The
terminal's charge also leaves at most seven units below 10^14.

Every such packet has at least five ordinary leaves.
Ordered increasingly, the third is below 154, the fourth
is below 1223, and the fifth is at most 2^44. These bounds
do not assume that the Fermat seed is prime.

## A four-leaf numerical gap

The certificate proves a gap [R−2^(-39),R) for finite,
downward-closed ordinary forests with the following
properties, all inherited by a genuine packet or the
deletion used below.

- The forest excludes 3 and the fixed core, includes the
  leaves 5 and 11, and contains 19 supplying 5.
- At most five other charged leaves occur.
- Ordinary 3-charge at primes up through 10^14 is at most
  seven.
- At most four leaves occur in total.

For p≥3 let G_p=(p+1)/p and C(p)=(p+1)/(p−1). An upward
path starting at p has gain at most C(p), using the
telescoping inequality G_p≤C(p)/C(parent). Each prime lies
on a path from a leaf. Counting shared vertices on two
paths only overestimates the gain. Since 5 is already
supplied and 7 is unavailable, every mixed parent of a
specified child p is at least 22p−1. For a unary parent
below that threshold the possible shift multipliers are
exactly among 2,4,6,8,12,16,18. If f_0(p)=C(p), a bound
f_{k+1}(p) takes G_p times the maximum of C(22p−1) and
f_k(ap−1) over that list of multipliers a for which ap−1 is
prime and outside the fixed core. This covers the case of
no parent as well.

Applying depth two to the forced leaf paths gives

    G_5 f_2(19) f_2(11) = 3/2.

For example, the first parent of 19 is 37 or at least 113,
and a parent of 37 is at least 73. The first parent of 11
is 43 or at least 131, and a parent of 43 is at least 257.
The exact rational and small primality checks are in the
replay. A third leaf alone contributes at most 18/17.
For 23 use f_1(23), for 31 use f_2(31), and for all larger
possibilities use C(37). Thus even three leaves give
at most 27/17, below the gap interval.

If every additional leaf is at least X≥128, the neutral
ones have Mersenne exponents at least 13, since exponent
11 gives 2047=23·89. Their collective path gain is at most

    E_13 = 1/(1−8/[3(2^13−2)]).

The charged ones contribute at most C(X)^5. With X=154,
the product (3/2) C(X)^5 E_13 is below R−2^(-39).
The same bound for all leaves beyond the third, at X=1223,
gives (27/17) C(X)^5 E_13 below the gap. This proves the
third and fourth cutoffs, including for actual packets
with arbitrarily many leaves.

For exactly four leaves both extra leaves are therefore
below 1223. Each is of the form 2^b3^j−1. Test the finite
prime list against the depth-three path cap for each
pair. The only possible pair is (23,31). The prefix
through 31 is then exactly {5,11,19,23,31}. Its open
ordinary primes are (11,19,23,31), and there are at most
four unspent units of charge below 10^14.

## Exact replay of the remaining pair

At every prefix, all possible next vertices below the
cutoff are obtained as 2^b3^j times a nonempty subproduct
of the open primes, minus 1. There are no additional
leaves in this case. A retained parent consumes those
open slots, opens its own prime, and multiplies gain by
G_p. Charge is decremented by j. The recursion tries
all such next primes in increasing order.

Any future continuation can be covered by an upward path
from each open prime. If its next hypothetical vertex is
at least N, each path has remaining gain at most C(N).
If no future vertex is below the cutoff, use the cutoff
plus one for N. For a further per-slot bound, the first
parent of a held child either uses currently open ordinary
children, has an as-yet-unseen child (and is therefore at
least twice the held child times the next possible odd
integer, minus 1), or exceeds the cutoff. The replay
takes the minimum of these three possibilities, so it
allows a later sibling to enter before a held slot is
consumed. Tails may use arbitrary charge after the cutoff.
If a prefix already has gain at least R, it cannot belong
to a forest in the gap.

All gains and comparisons are exact fractions. Primality
pruning uses trial division or strong compositeness
witnesses. Probable primes are retained, so no assumption
about their primality is needed for exclusion. The replay

    python3 check_fermat_four_leaves.py 100000000000000 39

visits 3851 nodes, with zero unresolved tails.

## Bounding the fifth leaf

The full Fermat packet falls in the numerical gain gap,
so it has at least five leaves. Suppose its fifth leaf
p_5 exceeds 2^44. Delete the union of upward paths from
every leaf other than the four smallest. This deletion
leaves a downward-closed forest with four leaves, retains
5, 11, and 19, and does not increase charge at any cutoff.
All removed paths begin at primes at least p_5. The lost
gain satisfies

    G−G_retained ≤ 2 log(G/G_retained)
                ≤ (20+16/3)/(p_5−1) < 26/(p_5−1).

The first bound uses G≤2. The second uses at most five
charged removed leaves and the geometric path sum over
neutral Mersenne leaves. Since p_5−1≥2^44, this loss is at
most (26/32)2^(-39). The exact Fermat gain differs from R
by less than 2^(-128), so the retained gain is also in
the excluded numerical gap. This bounds p_5 by 2^44.

The argument leaves forests with at least five ordinary
leaves possible and does not settle the pure Fermat
branch.
