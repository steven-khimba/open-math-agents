# Counting first appearances of orders

Use [the chain notation](FixedSupport36.md) following
[lania980 and OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
All logs are binary and log* counts iterations to at most one. Let
Q be the largest odd prime dividing x+1 for any paid head x, or 1
if absent. Set J=Ω(oddpart(a)), where a=ν₂(n). Then unconditionally

    log* n ≤ J + log* (Q+2) + O(1),                         (1)
    J ≤ exp(exp(O(Q+1))).                                   (2)

Consequently Q ≫ log log (log* n) as n tends to infinity.
These are very slow growth estimates. [Effective37](Effective37.md)
gives the effective version of the Mersenne input. [Finite checks](check37.log)
cover the cubic identity and least common multiple updates on the five
known examples only.

## Bounding repeated ends

Write H for the maximum of 2 and the log of any repeated end p^e,
e≥2. First we show H ≤ exp(exp(O(Q+1))). At a paid head with x+1
a power of two this is [the absolute bound](Unconditional36.md#the-power-of-two-exception).
Otherwise h≤Q by [the order argument](Unconditional36.md#an-odd-divisor-bounds-the-length).
Write 2^h(x+1)=c v^3 with c cube-free. Then

    c v^3 − (2^(h+1)−1) = p^e.

The log of c is at most twice the sum of logs of primes up to
max(Q,2), hence O(Q+1) by Chebyshev. This cubic has three distinct
roots. Apply [Bérczes, Evertse and Győry, Theorems 2.1–2.3](https://publi.math.unideb.hu/paper/1797/download/10_5486_PMD_2013_5748.pdf#page=4)
over the rationals with b=1 and only the infinite place. Their
coefficient height is O(Q+1). Theorem 2.3 gives e≤exp(O(Q+1)).
Theorems 2.1 and 2.2 then give log p≤exp(O(e³+e²(Q+1))),
which suffices. No coprimality with c is needed.

For a free head other than 3 write x=2r−1. By maximality r is
a paired base, meaning its own end is repeated and 2r−1 is a head.
If the largest paired base exceeds 100, its own head is paid by
[the ordering argument](FixedSupport36.md#only-boundedly-many-chains-can-touch-a-split).
Hence every free head has log bounded by the same double exponential.
For any repeated end, lifting gives h≤log(p+1)+log e and
e log p≤h+log x, hence e log p≪1+log x by absorption.
This proves the assertion about H.

## Counting exceptional chains

Put D=2+Q+H. There are at most QH paid heads with an odd factor
in x+1 since each consumes a copy of some q≤Q, and each such q
has exponent at most H. Only absolutely many heads with x+1 a
power of two have a repeated end, by the local bound above.
Each free head except 3 follows a repeated end via the arrow to
2r−1. By [Spine33, equations (2)–(3)](Spine33.md#paths-and-their-total-size)
a path starting at a repeated end has O(1+log H) free successors,
and the cycles together have bounded size. This part of that note
uses only elementary lifting and ordering. Thus at most O(D³)
chains are free, have a repeated end, or have an odd payment.

A simple end not dividing Y=2^a+1 must receive an odd payment,
necessarily from a paid head, so there are at most Q of them.
Every remaining chain has a simple seed as end and x+1 a power
of two. Its seed receives just the binary payment, the internal
steps pay exactly the preceding full block, and nothing odd leaves
the head. Thus at most O(D³) seeds touch splits. The elementary
first estimate in [ClosedChains](ClosedChains.md) gives J≪D³,
proving (2).

## Pay for an order only when the least common multiple increases

Sort the odd chains by head, inserting 2^a as a singleton. Before
the singleton let L start at 1 and accumulate the least common
multiple of ord_p(2) for the simple seed ends seen so far. The
product of those ends divides 2^L−1. All other odd ends combined
have total log O(D⁴) by the preceding count and their individual
bounds H or log Q.

Before any next head x up to and including the singleton the prefix
abundance is strictly below two, with denominator dividing the
product of preceding ends. Its gap to two is at least 2^(−L−O(D⁴)).
On the other hand each remaining odd chain contributes log abundance
O(1/x_i) at head x_i≥x. The O(D³) exceptional chains contribute
O(D³/x) altogether and distinct heads 2^t−1 contribute O(1/x)
by geometric summation. The singleton costs O(1/x). Therefore

    log x ≤ L + O(D⁴).

For a simple seed with head x, the chain length is at most Q
for a paid head with odd payment, less than log(x+1) for a
Mersenne head, and less than x≤2^(H+2) for a free head.
Thus any strict update satisfies

    L_new ≤ L y ≤ 2^(C(L+2^(4D)))

for some absolute C, since the order divides y−1 at a prime y.
Every order divides 2a and has 2-part exactly 2^(1+ν₂(a)).
After the first update each strict enlargement consumes at least
one odd prime factor with multiplicity. There are at most J+1
updates. To see the coefficient one explicitly, take
U=4(C+1)(L+2^(4D)), enlarging C to at least 1. Then
U_new≤2^U. The initial log* U is at most log* (Q+2)+O(1)
by the bound on H.

At the singleton we have a≤L+O(D⁴). There are at most a+1
odd blocks by the binary valuation identity. Each end divides
Y if a simple seed and otherwise has log at most max(H,log Q).
Every block is at most its end. Hence log n≪(a+D+1)²,
which proves (1). No compactness or uniformity in a moving
finite set is needed in this last step.

