# A finite search on the fixed odd blocks

Let n be unitary perfect, a=ν₂(n)>0 and Y=2^a+1. Use binary logs.
A seed is a prime dividing Y, X_p=p^ν_p(n) is a full block, and
h(X) is the odd part of X+1. Put

    V = (∏_{p seed} X_p)/Y,       H = ∏_{p odd nonseed} h(X_p).

**Computer-assisted claim.** In each of the following regimes,
eventually log(VH)>60.

* a is odd and its least prime factor tends to infinity. In
  particular this covers a tending to infinity through odd primes.
* ν₂(a) tends to infinity.

There is no bound assumed on the number of seeds or on n/8^a.
By the [size identity](ScaleDensity.md), log(n/8^a)+2ω(Y)>60
in the first case, and log(n/8^a)+ω(Y)>60 in the second. Thus
n≤8^a would require at least 31 and 61 seeds respectively.
The argument gives no effective threshold for a. It uses no
table of Mersenne primes.

## Passing to an infinite product

Suppose instead VH≤2^60 along a sequence in either regime.
An odd prime p dividing Y has ord_p(2)=2d with d|a and a/d
odd. In the first regime the only possible fixed seed is three,
and ν₃(Y)=1 eventually by lifting. In the second no fixed
prime can be a seed eventually, since ν₂(d)=ν₂(a).

Every fixed prime has bounded exponent. For three in the first
case this follows from V. For a nonseed use h(X_p)≤H and
h(X_p)≥X_p/(p+1). Pass to a diagonal subsequence fixing the
eventual exponent at each odd prime, allowing zero. Call the
positive powers obtained this way the fixed blocks.

Their abundance product is exactly two. Here are details of
the tail estimate, adapting [Gims53](Gims53.md) to all odd
blocks at once. The nonseed blocks with h>1 number at most
log H/log 3. Those with h=1 are distinct numbers 2^j−1, so
their reciprocals above B sum to O(1/B). In fact they must be
simple, as an even proper power has successor 2 modulo eight,
and an odd proper power gives a nontrivial odd cofactor by
factorisation.

Attach to each seed all simple odd nonseed primes dividing its
successor. These leaves are distinct by unitary perfection.
The odd successor parts of the odd blocks multiply to V times
the product of the nonseed blocks. After dividing the seed
successors' odd parts by the leaves, the remaining product is
at most VH². Indeed the remaining copies go to seeds or to
repeated nonseeds. For a repeated nonseed X=p^e, X≤h(X)² by
the even case h(X)=(X+1)/2 and the odd case p+1≤p^(3/2).
Thus there are boundedly many childless seeds, since a seed has
ν₂(X_p+1)≤2 and only X_p=3 could have h=1. The valuation bound
follows since a prime 7 modulo eight has odd order for two.

For each seed block above B with a leaf choose one such q.
The q≤√B account for at most √B/B in reciprocal weight.
For q>√B use X_p≥2q−1 and the nonseed tail already proved.
This bounds the total omitted odd log abundance uniformly by
O(1/√B). The binary block tends to infinity, so unitary
perfection gives the asserted limiting product.

Every finite selection of fixed blocks has abundance strictly
less than two, since it eventually occurs alongside the binary
block. In particular there are infinitely many fixed blocks.
For each fixed p, the copies of p paid by any finite selection
of fixed odd successors do not exceed its eventual exponent,
after also reserving one copy at three in the first regime.
This is the odd valuation identity, and in particular any prime
receiving a payment must occur. We allow slack for suppliers
which are not fixed.

## The finite search

[odd55.py](odd55.py) excludes even these relaxed necessary
conditions. Start with budget 2^60. In the first regime choose
X=3^e for every e≥1 with 3^(e−1) within budget and charge that
factor to V. Reserve one copy of three and enter all odd
payments from X+1. In the second regime start empty. In both
cases any further block x costs h(x) from H. Costs multiply,
so update the integer budget by floor division.

A state records the selected bases and exponents, the incoming
copy counts used so far, the quotient N/D of selected abundance
by two, the remaining budget b, and a lower bound on every
unselected base. Require N<D. If a positive incoming count t
is pending at an unselected p, try that base next, starting
at exponent t. Try all exponents e with h(p^e)≤b. This cost
increases with e. For the only less immediate step, from even
e to odd e+1, use

    2(p^(e+1)+1) ≥ (p+1)(p^e+1).

Reject any payment exceeding an assigned exponent or forcing
a missing base below the lower bound. Also reject if the
product of h(q^t) over all pending bases q with their required
counts t exceeds the remaining budget. A forced choice does
not change the lower bound.

With nothing pending choose the least unselected base p of
the hypothetical completion. Every further base must exceed p.
The remaining nonunit costs allow at most floor(log b) blocks
with h>1. Each contributes at most 1/p to the loss in the
reciprocal product. For h=1 the losses are distinct 2^(−j)
with 2^j≥p+1, totalling at most 2/p. Thus

    1−N/D ≤ (floor(log b)+2)/p.

The code safely adds one to the numerator on the right. This
gives a finite upper limit on p. For p²≤2b try all primes
in the permitted interval. For p²>2b only exponent one is
possible, since h(p^e)≥p²/2 for e≥2. Every odd factor of p+1
is smaller than p and so already selected. Consequently h(p)
must divide the product of the unused copies of selected bases.
Enumerating those divisors d≤b and p=d·2^j−1 for j≥1 covers
all remaining choices. After this free choice set the new lower
bound to p+1.

Every hypothetical completion gives an infinite branch because
every state on it has only finitely many assigned blocks and
one of the allowed next choices. The following complete finite
replay excludes such a branch.

## Replay

Run `python3 wiki1052-dec23/odd55.py` with SymPy installed.

| Regime | Visited states | Largest free upper limit |
|---|---:|---:|
| Odd with growing least prime | 164,358 | 183,628,770 |
| No fixed seed | 535,491 | 3,684,665,488 |

The free prime lists use an Eratosthenes sieve and trial division.
The code asserts that the sieve covers every requested interval
or trial bound. Forced factors use [costcalc54.py](costcalc54.py)
for integer product checks and recursive prime certificates.
For each claimed prime q>2 the witness has order q−1 modulo q,
using the certified factorisation of q−1. This implies primality.
All budget and abundance comparisons use integers. The replay
checks the finite calculation, while the limiting argument and
search coverage remain written proofs subject to review.
