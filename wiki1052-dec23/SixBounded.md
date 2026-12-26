# Six pure paths with bounded heads

Fix H. Only finitely many unitary perfect numbers have their odd
full powers partitioned into at most six paths of steps X′=2^u X−1,
u≥1, with all starting values at most H. There is no bound on
the lengths or the exponents. The proof uses finite calculations.

Consequently any infinite sequence with at most six paths has,
after extraction, **exactly one escaping head**. Its other five
heads are less than 2^52. This is a restriction on such a sequence,
not an assertion that one exists.

## Heights and the two recipients

Use the canonical partition of [FourPureGap](FourPureGap.md), which
can only remove heads from another partition. Assume an infinite
sequence with bounded heads. Pass to binary exponent a tending to
infinity and to fixed heads. By [FivePureFiniteness](FivePureFiniteness.md)
there are six. Call the odd primes dividing head successors recipients.
Each recipient is a top base, since an internal power is supplied in
full by its next row. The same holds for primes dividing 2^a+1.

Every fixed top base has bounded full power. Indeed ω(2^a+1)≤6 implies
ν_r(a)≤7 for each fixed odd r by [the layer argument](ThreeArms.md),
so the binary input is bounded by lifting. The remaining payments come
from the fixed heads. An entire path ending at a bounded power can be
fixed on a subsequence. If three or more tops stay bounded, remove
their fixed paths and apply [BoundedHeads](BoundedHeads.md).

The six-path enumeration below forces at least two recipients.
Consequently there are exactly two, denoted p,s, with bounded tops,
and the remaining four top bases tend to infinity. Every growing
top is paid solely by the binary row. With fixed odd D we have

    D P₁P₂P₃P₄ = 2^a+1,          supp(D) ⊆ {p,s}.

The gap after four paths bounds the fifth smallest head x. Indeed
the two largest heads contribute reciprocal sum at most 4/(x−1)
and must contribute more than (2^(−48)−2^(−a))/(1+2^(−48)).
Thus x<2^52 for a≥200, even without a bound on the sixth head.

Both p and s are below 2^132. If the last head exceeds 2^132, its
reciprocal sum is at most 2/(2^132−1). If the other five heads paid
at most one recipient, the five-path gap at precision 128 in
FivePureFiniteness would require this sum to exceed
(2^(−128)−2^(−a))/(1+2^(−128)). So in that case both recipients
are already paid by the first five. In all cases, the first head
with any odd payment is at most 33,612,572 by the search below.
Thus at least one recipient is at most 16,806,286.

## Binary index

D=1 is excluded by exactly the modulo 3 and 8 argument in BoundedHeads.
It needs only one growing top congruent to 2 modulo 3 when a is even,
which follows from the product for any number of tops. For D>1 write
a=bm with b a power of two and m odd. A divisor of D fixes b.
If m is composite infinitely often, take its least prime divisor l.
Both 2^(a/l)+1 and the complementary quotient grow. As in BoundedHeads,
any common prime must divide 2^b+1 and is bounded. Thus the first
factor takes one, two or three of the four growing powers in full.
Its remaining multiplier divides D and can be fixed on a subsequence.
The one-root argument in [FixedPowerArms](FixedPowerArms.md), the
two-root calculation there, and the three-root reduction in BoundedHeads
respectively exclude these options. For three roots the reduction
starts at the binary index step with a/l instead of a. Its uses of
binary supply require only that this factor divides the actual binary
successor, which holds here and at each subsequent reduction.

Thus m is eventually prime. Every growing base has order 2bm for 2,
so reducing modulo m gives D=2^b+1. The cases b=1,2 are excluded by
[FourAtFivePower](FourAtFivePower.md), since all four total costs
tend to infinity. Write F=2^b+1 with b≥4.

## Restricting the Fermat factor

If F is a prime power, it is prime. An odd divisor d>1 of its
exponent would give a nontrivial odd factor in the difference of
dth powers F−1. For an even exponent the two factors √F±1 would
be powers of two differing by two, forcing F=9. A prime F must
be below 2^132. Of b=4,8,16,32,64,128 only the first three give
primes, as the pair calculations below and the divisor
59649589127497217 of 2^128+1 show.

Otherwise F has exactly two distinct prime divisors. They are p,s.
One is at most 16,806,286. For each odd prime r through this bound,
test the successive residues of 2^b starting with b=1 by squaring
while 2b divides r−1. This is exhaustive since r dividing F implies
order 2b. In the composite case the only b surviving are

    32, 64, 512, 2048, 4096, 262144.

For the last four, take the first listed small divisor r in the
[log](six_fermat.log). It occurs to the first power and Q=F/r exceeds
2^132. The other base would be below 2^132 and congruent to 1 modulo
4b by the quadratic character of 2. Thus Q would be a proper power,
with exponent at most b/log₂(4b). For every prime l through that
bound the calculation finds a prime v=hl+1 with Q^h neither zero
nor one modulo v, excluding an lth power. This leaves only the
pairs {641,6700417} and {274177,67280421310721}, both excluded by
the pair search below.

## A repeated Fermat prime

Now p=F is 17, 257 or 65537. Its top X=p^e receives one binary copy
and at least one head payment, so e≥2. The odd part of X+1 is a
single prime power. Indeed it either gives the preceding row or,
if X is a head, can use only s. It is not one since X≡1 modulo 4.
Writing e=2^k f with f odd and z=p^(2^k), the odd divisor of z+1
forces (z^f+1)/(z+1)≤f by lifting as in FixedPowerArms. Hence f=1.

For 1≤k≤6 the [integer checks](check_six_fermat.py) try V=(X+1)/2.
A proper prime divisor of valuation one rules out a prime power.
The only cases not rejected at once are

    (p,k) = (17,2), (257,5), (65537,4).

For each, (V+1)/2 has a proper prime divisor of valuation one, and p
does not divide V+1. If V were a row, its successor's odd part would
be either a single full power or supported only on s. This is impossible.
Thus X is a head and V must be a power of s. In the last two cases
V>2^132 and the same finite-field test rules out every proper power.
For (17,2) we have V=41761 prime, leaving the pair {17,41761}, again
excluded below.

## Excluding all k≥7

Now X>2^512. The first 24 units of reverse cost cannot reach a head.
Indeed if they do, write X=2^t Y−V with Y the head, 0≤t≤24 and
0≤V<2^t. Then Y>2^488, so all other heads are below 2^52.
Any p-power paid by Y divides both X and 2^t(Y+1) and thus divides
2^t+V<2^25. Even including the binary copy and all other head payments,
X≤p·2^25·2^260<2^512, impossible.

Take q=11 for p=17,257 and q=13 for p=65537. In each case 2 generates
the nonzero residues modulo q and p has order with an odd factor
greater than one. Thus X is not 1 modulo q. The valuation of X−1
is b+k by lifting, so the first q−1 reverse steps are units
(b+k≥q). Their vertices are 1+(X−1)/2^j. For some 1≤j≤q−1 this is
divisible by q and hence is a full power of q exceeding 2^500.

Its exponent must be a power 2^i by the same lifting argument,
since q+1 has an odd factor and the vertex has a predecessor.
It has i≥3 by size. At least min(i+1,q−1) reverse unit steps follow,
as the valuation of its difference from one is at least i+2 and
we still have 12 units of cost available. For i≥q−2 the step at
the order of 2 repeats the base q. For smaller i the even-power
test of [ThreeSmallPower](ThreeSmallPower.md) finds a proper prime
divisor of valuation one among the first i+1 reverse vertices.
This proves the contradiction for every k.

## Enumeration and reproduction

Both prefix searches use exactly the gap rule in FourPureGap with
target 2/(1+2^(−200)) and six head slots. They use no binary residue
condition. In [the first](check_six_one.py), before any head pays an
odd prime, try all odd prime powers through the cutoff when a head
slot remains. Afterwards heads are of the form 2^t r^j−1 for the
single allowed recipient r, including j=0. Always try all pure
extensions of the available tops. The [run](six_one.log) checks
4,135,841 prefixes and never reaches the target below two. Its
largest cutoff with a head slot and an empty ledger is 33,612,572.
This also bounds the first paying head in an unrestricted six-path
solution with a≥200, since the identical search reaches the prefix
just before that head and the cutoff does not assume what it pays.

The [pair search](check_six_pairs.py) instead allows every head
2^t p^i s^j−1 with i,j≥0 for each of the three specified pairs.
The [run](six_pairs.log) checks 44,510, 832 and 644 prefixes
respectively and finds no qualifying cover. In all searches the
depth and integer-size guards are checked, with no pending cases.

Run with Python 3 and SymPy, assertions enabled, from this directory.

    python3 check_six_one.py 6 55 34000000
    python3 check_six_fermat.py
    python3 check_six_pairs.py

The discrete checks support a written argument. This is not a
formal proof. The unrestricted sixth head is still open, as are
larger numbers of heads.
