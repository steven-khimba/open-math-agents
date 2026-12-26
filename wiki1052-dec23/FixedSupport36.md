# The total log weight of a matching tends to infinity

Use the maximal odd chains of [Gaps32](Gaps32.md), from the
[chain decomposition of lania980 with OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
For a unitary perfect number n, write a=ν₂(n) and Y=2^a+1.
An odd chain starts at x and ends at

    y=p^e=1+2^h(x−1),

with each block the full power of a distinct prime. A head is
paid if (x+1)/2 is composite. Join each paid head x to every
odd prime q dividing x+1. Such a q is an end base by the
telescoped identity

    ∏_ends p^e = Y ∏_heads (x+1)_odd.                               (1)

Let W be the maximum of Σ log₂ q over matchings in this graph.

**Assuming rational abc, W tends to infinity as n tends to
infinity.** In fact the largest odd prime paid by a paid head
tends to infinity, counting the maximum as one for an empty
graph. Equivalently, any fixed finite support S for the odd
parts of the paid head successors permits only finitely many
solutions. This needs no tightness, primitive-root density or
geometric height input. It gives no positive fraction of the
end radical and no lower bound on matching cardinality.

Indeed a single edge is a matching, and conversely fixed support
bounds W by Σ_{q∈S} log₂ q. We prove the fixed-support assertion.
Take S to consist of odd primes, and allow 2 in addition for
full successors. All logs below
are binary.

## A local application of abc

We use the [rational abc input of ArtinForest](ArtinForest.md#inputs-and-provenance)
for every fixed positive error. For any positive A+B=C with
g=gcd(A,B), it gives

    log C ≤ log g + (1+ε) log rad(ABC) + O_ε(1).                   (2)

This follows by dividing through by g. There is no uniform
summation over chains in this argument.

**Every paid head ending at a repeated base has bounded end
size in terms of S.** Otherwise take such chains with e≥2
and y tending to infinity. Lifting at two gives

    2^h ≤ 2^ν₂(p^e−1) ≤ e(p+1),

since one of p−1 and p+1 has order one when e is even,
and the odd case uses just p−1. Apply (2) to

    p^e + (2^{h+1}−1) = 2^h(x+1).                                 (3)

If p stays bounded, then h=O(log(e+1)), the gcd is at most
2^{h+1}, and the log radical is O_S(1)+log p+h+1. This is
impossible as e grows. Thus p tends to infinity and eventually
lies outside S, so (3) is coprime. We have

    e log p ≤ (1+ε)(log p+h+O_S(1)) + O_ε(1).

First e is bounded by the lifting estimate, since log e=o(e).
Then h≤log p+O(1). Taking ε arbitrarily small forces e=2
eventually and h/log p tending to one.

For e=2 oddness of x implies 2^{h+1} divides p²−1. Therefore
2^h divides one of p−1,p+1. Write p=2^h d+σ for d positive
and σ=±1. Then log d=o(h) and

    x+1 = 2^h d² + 2(σd+1).                                       (4)

If σd+1 vanishes, then d=1 and σ=−1, giving x=p.
This cannot coexist with the distinct full block p². Otherwise
move the last term to the other side if negative and apply
(2) to (4). The gcd is at most 2(d+1), the radical of x+1
is bounded, and the other radicals have log O(log(d+1)).
The larger side has log at least h. This contradicts log d=o(h)
and proves the local claim.

## Only boundedly many chains can touch a split

Any bounded head gives a bounded end. Indeed if j is the order
of 2 modulo x, the term 1+2^j(x−1) would share a prime with x.
Hence h<j≤x.

Every unpaid head except 3 has form 2p−1 with p odd prime.
By (1) the base p occurs at an end, necessarily repeated since
a block p would be a predecessor of 2p−1. Call such a base
paired. Take the largest paired base p, if one exists. If
p>100 the [ordering lemma of Gaps32](Gaps32.md#ordering-the-companions)
gives x>2p−1 for the head of the chain ending at p^e.
This head cannot itself be 2r−1 for an odd prime r, since
r would be a larger paired base. Thus it is paid, so the
local claim bounds p. This bounds all unpaid heads and
their chains. All repeated ends are now bounded as well.

There are only boundedly many paid heads x with an odd factor
in x+1. Indeed every such payment uses at least one copy of a
prime of S, whose total multiplicity in (1) is bounded since
all repeated ends are bounded. This bounds the number of these
heads even though the two-parts of their successors may grow.

Set aside the unpaid chains, all chains ending in repeated
blocks, all chains with an odd factor in x+1 and all chains
ending at a prime in S. Their number is bounded in terms of S.
Every remaining chain has x=2^t−1 and ends at a simple prime
y. Its end has no odd-head supplier, since a paid supplier
would put y in S and a free supplier would make y a repeated
base. Thus y divides Y and its sole supplier is the binary row.
Following its odd payments stays in this chain. Indeed every
step down sends precisely twice the full preceding block, so
each recipient has no other supplier, and the head sends only
a power of two. This includes singleton chains.

Consequently the number of distinct seed primes touching a
split in the sense of [ClosedChains](ClosedChains.md) is bounded.
Seeds are end bases by (1), and only the set-aside chains can
contain such a seed. The elementary first bound of that note
therefore gives

    Ω(oddpart(a)) ≤ C_S.                                            (5)

## Compactness and the orders of the surviving ends

Suppose now that n tends to infinity. Then a tends to infinity.
In fact bounded a bounds Y, the ends of the remaining chains,
and each exceptional end by (1), since the total odd payments
from unpaid heads and from S are bounded. Bounded ends bound n.

Pass to a diagonal subsequence on which the presence of each
fixed chain stabilises. There are finitely many possible chains
with bounded heads by the order bound above. The total log
abundance from heads above M tends to zero uniformly as M
tends to infinity. Indeed a chain ratio is at most (x+1)/(x−1).
The bounded number of set-aside chains contribute O_S(1/M)
above M, and all other heads are distinct numbers 2^t−1,
so their contribution is O(1/M) by geometric summation.
The even singleton ratio tends to one.

It follows that the product of the abundances of the stabilised
present chains is exactly two. Infinitely many such chains must
be present. Otherwise their finite product equals two in every
sufficiently late solution, impossible since the even singleton
already adds a strictly positive log abundance. At most boundedly
many of these can be set aside, since membership in the set-aside
list is determined by the chain itself and S. Thus infinitely
many distinct fixed odd primes y divide 2^a+1 eventually, each
with its own threshold.

For each such y put d_y=ord_y(2). We have d_y dividing 2a
but not a, so ν₂(d_y)=1+ν₂(a). One fixed y thus fixes ν₂(a)
eventually. By (5), Ω(2a) is now bounded. The least common
multiple of any finite subset of the d_y divides 2a eventually,
so its Ω is bounded by the same constant. The increasing list
of successive least common multiples must stabilise, since
each strict enlargement raises Ω. All these primes y therefore
divide one fixed integer 2^D−1, where D is the stabilised least
common multiple. This contradiction proves the assertion.
