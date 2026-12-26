# Three returns per branch and a signed version of the binary block test

Use the notation of [TwoReturns](TwoReturns.md), marking up to the **three**
largest payments to 2 in every branch. Let F₃ be the sum of all
unmarked payments, so branches of size at most three contribute zero. Use binary logs.

For A≤a≤2A and L=log A, outside O(A/L) integer exponents we have

    F₃ + 2J ≫ a^(1/4)                                             (1)

for every unitary perfect n with v₂(n)=a and every spanning tree.
Outside the class a≡2 modulo 4 the exceptional count is O(A/L²).
In particular the latter bound applies to odd primes a. There is
also a pointwise test below for the remaining exponents. No abc
input is needed.

## Where the idea came from

[Left to Solve desk for OEIS A179113](https://lefttosolve.com/api/desk/board?problem=oeis-a179113),
LudovicTuncay note 896830, uses rotation of binary digits modulo
2^m−1 to test positive sums divisible by a geometric block.
The [wiki cyclic-sum lemma](https://wiki.lefttosolve.com/api/decl/2305334)
sums all rotations of one digit. Here the equation has a minus sign.
Instead of averaging digit counts we count runs of consecutive ones.
The [order-lifting lemma](https://wiki.lefttosolve.com/api/decl/970859)
suggested testing the next power of the modulus. The calculation
below works for a composite block by direct binomial expansion.
These are adaptations. The source subproblems need not be solved.

[Wiki search](branch_search.json), [desk responses](branch_desks.json)
and scripts [one](search_branch.py) and [two](fetch_branch_desks.py).
The counts refer to returned data, not a review of every proof.

## What survives when three payments are kept

In the proof of TwoReturns change the mark limit to three. Every
branch with WV>1 has at most 3+log V vertices. Its local estimate
(2) there with k=3 bounds the total marked weight of all such
branches by O(a^(3/4)(F₃+2J)). The branches with WV=1 have at
most three vertices. Singletons and pairs contribute O(a/log a)
as before. Write M_i=2^i−1. For a three-vertex branch there are
only two shapes, with P its root full power dividing 2^a+1.

    Fork     P=2^t M_i M_j−1,     i<j.
    Chain    P=2^t(2^s M_i−1)−1,  s≥1.

Here t≤2. Terminal full powers are Mersenne primes by TwoReturns,
so i,j are prime and are never reused in the tree. Each branch
contributes log P+O(1) bits by the abundance identity.

All three-vertex branches have weight O(a^(2/3)). Indeed apply
TwoReturns (2) selecting the two nonroot vertices, leaving 2^t≤4
in V. The same bound holds with a replaced by d=ord_P(2)/2,
since P divides 2^d+1 and the local proof uses only that divisibility
and the branch abundance. In particular d divides a with odd quotient.

Discard branches containing the prime 3, at most one. Every remaining
M_i is 1 modulo 3. Thus t=1 in a fork. In a chain, s is odd since
the middle power cannot be divisible by 3. It is then 1 modulo 3,
so again t=1. If s=1 then P=2^(i+2)−7, so i=O(√a) by the same
nearest-multiple argument as in TwoReturns with constant 7.
Distinct prime indices give total O(a/log a). If s≥3 then P≡5
modulo 8. Its prime base is 5 modulo 8 to an odd exponent, and 2
is a nonsquare modulo that base. Thus its order has 2-part exactly
4, forcing a≡2 modulo 4.

## Counting exceptional exponents

For either shape, a parameter pair determines P and hence d. In
D≤d<2D the parameter sum is O(D^(2/3)) by the local bound for
actual branches. We may overcount all parameters in that range
with the correct order. There are O(D^(4/3)/log²(2D)) pairs for
forks by the prime counting upper bound, and O(D^(4/3)/log(2D))
for chains since s need not be prime. Each pair can appear for
O(A/D) exponents and contributes O(D^(2/3)) at each. Count it
only once per a, as the same terminal prime cannot be reused.
Summing dyadically gives O(A²/L²) for forks and O(A²/L) for chains.
This uses the [SeedMass](SeedMass.md) count with the extra chain
case. The bounds hold simultaneously for every possible tree at an
exponent by counting the union of parameter pairs. Exclude exponents
where that union weighs at least A/3. The classification above leaves
only forks outside a≡2 modulo 4. Absorbing the o(a) terms proves (1).

## A pointwise test on the surviving pairs

Set m=hk with h≥1, k≥3 and B=(2^m−1)/(2^h−1). For each remaining
fork put (u,v)=(i,j). For each chain put (u,v)=(i,i+s−1).
For every such branch we have

    B | P−1   ⇒   u≡v≡1 mod m.                                   (2)
    B² | P−1  ⇒   u+v≡2 mod (m B/gcd(B,2^h−1)).                  (3)

Indeed P−1 is twice 2^(i+j)−2^i−2^j in a fork, and four times
2^(s−1+i)−2^(s−1)−1 in a chain. Both give
2^(−u)+2^(−v)≡1. Reduce −u,−v to x≤y in [0,m−1], reordering
if necessary. The integer z=2^x+2^y−1 lies in [1,2^m−1].
If B divides z, multiplication by 2^h fixes z modulo 2^m−1.
Except at the all-ones word this means its m-bit word is periodic
with period h. A nonconstant such word has at least k cyclic runs
of ones. But z has at most two, by subtracting one from the smaller
power before adding the larger (when x=y the result is 2^(x+1)−1).
Thus z=2^m−1, forcing x=y=m−1. This proves (2).

Now write u=1+mU, v=1+mV. Put w=2^h−1. Modulo B² the two
inverse powers, after doubling, are 1−wBU and 1−wBV. Hence
B divides w(U+V), proving (3).

If P=q^f with q∤a then 2d divides q−1, so any block dividing d
qualifies. In particular if a is divisible by B^j for j=1 or 2,
the corresponding test applies to all remaining pairs except for
total weight at most

    O(a^(2/3) log(2a)) + O(∑_{r prime dividing B} (a/r+1)).

There are at most log a bases dividing a. Otherwise failure of
B^j|d forces d|a/r for some r|B. The corresponding powers divide
2^(a/r)+1 and are pairwise coprime. This bound is useful when B
has few small prime factors. For instance B=127, m=7, h=1 gives
u,v≡1 modulo 7 and, at the square, u+v≡2 modulo 889. The possible
lost weight for that block is at most a/127+O(a^(2/3) log(2a)).
For chains the sum restriction reads 2i+s≡3 modulo 889.

[Lean](BlockReturns.lean) checks the two expansions and the square
lift for positive powers ([axioms](BlockReturns.log)).
[Finite controls](check_block_returns.py) check all reduced unordered
pairs for the indicated blocks through m=80 and a grid of lifts
([counts](block_returns.log)). The main argument is written mathematics.
The exceptional set might contain every relevant a, and the block
conditions do not by themselves exclude all surviving pairs.
