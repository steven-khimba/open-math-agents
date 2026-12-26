# A three-return obstruction inherited from smaller exponents

Let a=v₂(n) for a unitary perfect n. Fix any spanning tree directed
from 2 and put D=F₃+2J as in [BlockReturns](BlockReturns.md).
All logarithms are binary. Call b a predecessor of a if b divides a
and a/b is odd. The earlier almost-all result only tested a itself.

**Result.** There is an absolute exceptional set E, with
O(B/log B) elements in [B,2B] and O(B/log² B) there outside
the class 2 modulo 4, such that every predecessor b outside E gives

    D + log(a/b) ≫ b^(1/4).                                      (1)

Thus if D=o(a^δ) for fixed 0<δ<1/4, *every* predecessor b≥a^(4δ)
eventually has to belong to E. In particular for each fixed odd
multiplier r, a sequence a=rb with D=o(a^(1/4)) must eventually
have both a and b exceptional. This is a necessary condition, not
a better global count on E. A second test below gives additive
lower bounds with no exceptional set.

## Restricting a tree to a predecessor

Write Y_x=2^x+1. For q dividing Y_b put P=q^v_q(Y_b) and
Q=q^v_q(Y_a). Then P divides Q and
∑ log(Q/P)≤log(a/b) by lifting at the odd primes q. Keep just
the branches at children q of 2 with q dividing Y_b. Replace the
root payment Q by P, multiplying its missing input by Q/P.
All descendants, full powers and marks stay unchanged. This is a
bookkeeping restriction of the tree and does not posit a unitary
perfect number at b.

For a retained branch put W'=W Q/P, with W and V as in
[TwoReturns](TwoReturns.md). Let U' be the product of P over q
dividing Y_b that are not tree children of 2. Then

    log U' + ∑ log(W'V) ≤ D + log(a/b).

Indeed the unrestricted identity with three marks is
log U+∑log(WV)=D, and U' divides U. A branch with W'V>1 has
at most 3+log V vertices. The polynomial estimate in TwoReturns
at k=3 and starting exponent b gives

    log P ≤ T + log V ≪ b^(3/4) log(W'V),

where T is the sum of the three marked payments, or all if fewer.
The proof only needs P dividing Y_b and branch abundance below 2.
Consequently these branches and U' account for
O(b^(3/4)(D+log(a/b))) bits of Y_b.

The other branches have W'=V=1. The proof in BlockReturns bounds
their total weight by b/3+o(b) outside its exceptional set of
parameter pairs, with a replaced by b. Indeed their root power
is exactly P dividing Y_b, the terminal indices still cannot be
reused, and only one branch can contain 3. No other constraint on
the ambient exponent is used. Comparing with log Y_b proves (1).

## Which roots are forced to incur a cost?

For every q dividing Y_a let d_q=ord_q(2)/2, P_q=q^v_q(Y_{d_q})
and x_q=log P_q. Each d_q is a predecessor. Test P_q by recursively
taking the full odd prime powers in its successor and then in its
children's successors. Call the test failed if the tree so obtained
has more than three vertices including its root. Only two
factorisation levels and terminal power-of-two tests are needed.

Let R comprise the failures excluding the four bases 3,5,11,181.
Then, simultaneously across all the different d_q,

    D ≥ |R|,                 ∑_{q in R} x_q^4/d_q^3 ≪ D+log a.    (2)

The count is exact in the sense that the coefficient one is explicit.
It is a lower bound, not an assertion that equality is attained.

### Why increasing an exponent cannot repair these failures

Suppose a branch with WV=1 has root q^f for q outside the four
excluded bases. It has at most three vertices and q divides Y_a.
Write q^f+1=2^t Z with Z odd. Then t≤2 by the seed residue test.
A singleton must be 3. In a pair or chain Z is a single odd
prime power, and in a fork it is the product of two distinct
Mersenne primes. Terminal full powers are prime by TwoReturns.

If an odd prime l divides f put y=q^(f/l). Then
G=(y^l+1)/(y+1) is odd, exceeds l and divides Z. Indeed
G≥y^(l−2)(y−1)+1. Also (y+1)/2^t>1 since q>3.
If Z is a prime power, its prime must divide y+1 and G, so is
l by reduction modulo y+1. But v_l(G)=1 by lifting, impossible.
For a fork with t=1, y≡1 modulo 4 so G≡1 modulo 4, impossible
since it must be one Mersenne prime. For t=2 one child must
be 3, since otherwise q^f=4Z−1 is divisible by 3. As G>3, this
forces (y+1)/4=3, so q=11, excluded.

If f is even then q^f≡1 modulo 8, t=1 and Z≡1 modulo 4.
A Mersenne prime cannot divide q^f+1 since −1 is not a square
modulo a prime 3 modulo 4. Thus only a chain remains with
Z=2^s(2^i−1)−1. Necessarily s=1 by reduction modulo 4. Hence

    (q^(f/2))² + 7 = 2^(i+2).

The [Ramanujan–Nagell theorem](https://mathworld.wolfram.com/RamanujansSquareEquation.html)
leaves only 1,3,5,11,181 for the square root. This excludes every
remaining base. We conclude f=1, in which case P_q=q and its
test must pass. This proves the claimed persistence.

### Counting once per base

For each q in R not selected as a child of 2, U includes its full
binary payment. Otherwise its branch has WV≥2 by persistence.
These disjoint contributions prove D≥|R|. For the weighted bound
use a different clipped root P_q in each selected branch at d_q.
The total extra log cost is at most ∑_{q|Y_a} v_q(a) log q≤log a.
Put c=log(W'V)≥1 in such a branch. The local estimate now gives
x_q≪d_q^(3/4)c^(1/4)+c. If c≤d_q raise to the fourth power.
Otherwise use x_q≤2d_q. In either case x_q^4/d_q^3≪c.
For unselected roots this quantity is at most 8x_q and the sum
of their x_q is at most log U. This proves (2). In particular
one failed initial power with x_q≥η d_q forces D+log a≫η^4 d_q.

## Finite certificate

[PARI replay](check_inherited_returns.py) factors 2^b+1 through
b=250 and the successors needed for the test. PARI isprime checks
every listed factor, and integer products and order lifts are
checked independently. The [250 log](inherited_250.log) and
[root records](inherited_roots.json) give 663 distinct bases,
649 failures and 648 failures remaining after removing 181.
These are local exclusions, not exclusions of 648 unitary perfect
numbers. Rerun the factorisation script before the
[count script](check_inherited_counts.py). The [counts](inherited_counts.log)
give D≥10 whenever a is an odd multiple of 210, and D≥275 whenever
a is an odd multiple of the product of all positive odd integers
through 249. Tests at different d_q add because each base is
assigned only to its first index.

[Lean](InheritedReturns.lean) checks only the clipping identity and
the real inequality for fourth powers ([axioms](InheritedReturns.log)).
The counting and asymptotic arguments are written proofs. For a
prime exponent the predecessor test adds only b=1, and neither
estimate gives an absolute bound on a.
