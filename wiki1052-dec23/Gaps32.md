# Large gaps require two distinct heads with composite payments

Use the maximal odd chains of [lania980 with OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
For a unitary perfect n let a=ν₂(n), K=Ω(n)−2ω(n)+3,
q=Ω(2^a+1), b the number of such chains, and let

    u = number of odd chain heads x for which (x+1)/2 is composite.

All logarithms are binary. Write log* for the number of iterations
until the result is at most 1. Unconditionally,

    2 log* n ≤ u + O(log* (K+2)) ≤ K−q + O(log* (K+2)),
    K ≥ 2 log* n − O(log* (2+log* n)).                         (1)

This counts distinct heads regardless of the multiplicity in any one
payment. The second bound doubles the leading coefficient in
[HalfTower31](HalfTower31.md). It follows since u≤K−q by
[Payments31](Payments31.md), treating K≥2 log* n separately.

## Large gaps give exact products

Include 2^a as a singleton. Order the B=b+1 chains by increasing
head x_i, let L_i=log x_i, and write y_i=1+2^(h_i)(x_i−1)
for the last block. The ratio is

    A_i = 2^(h_i)(x_i+1)/y_i = [(x_i+1)/(x_i−1)] (1−1/y_i).

Call the bracketed expression the limiting ratio. Put
M=K+B+10 and R=1000 M 2^B. Cut after each i<B such that

    L_{i+1} > R(1+L_i).

For each prefix i start a threshold T at 3A, A=10+M(1+L_i).
Scan the h values of that prefix in increasing order, adding each
to T while it is ≤T. Stop at the first failure. The resulting
T_i≤3·2^B A is nondecreasing with i, because inserting another
value and raising the initial threshold cannot prevent any old
acceptance. Replace exactly those ratios in the prefix with h>T_i
by their limiting ratios.

At a cut the resulting product is exactly 2. Indeed the actual
prefix differs from 2 by at most 4B·2^(−L_{i+1}) by the head
estimate of [Defect30](Defect30.md). The replacements multiply
it by at most exp(B·2^(−T_i)), changing it by at most 4B·2^(−T_i).
Its new denominator divides the product of x_j−1 on replaced rows
and y_j on all others, hence is at most 2^(B L_i + T_i − 3A).
The combined error is strictly smaller than the reciprocal of
this bound. This proves equality by rational spacing.

All replaced ends are odd primes. Indeed for y=p^e, e≥2,
lifting gives 2^h≤e(p+1), so h≤L_i+2 log e+2 by
[Payments31](Payments31.md). Here e≤K+1. Also each replaced prime
is larger than all the heads in that prefix.

## Comparing consecutive cuts

Fix a group of chains strictly after one cut and up to and including
the next cut. Exclude the one possible group containing the even
singleton. Every end p^e in the group has p larger than all heads
at the preceding cut and larger than 100, since log p≥L/(K+1)
where L is its head log. Each head 2p−1 with p prime in this group
corresponds to an end p^e with e≥2 in the same group. Indeed it
exists by the telescoped odd identity, e=1 is precluded by
maximality, and the two head logs cannot straddle a cut.
The head of p^e has log at most (K+1) log p, and at least
log p−log(K+1)−2 by lifting. The cut inequality excludes either
order of separation.

Let J be the set of old replacements which have ceased to be
replaced at the second cut. No old actual ratio becomes a limit.
Dividing the two exact products gives

    ∏ (actual or limiting ratios of the group) = ∏_{j∈J} y_j/(y_j−1).    (2)

In particular J is nonempty. Every odd prime factor of y_j−1 divides
the old x_j−1. Thus none of the large bases in the group or the
expired primes y_j can divide any of these denominators.

Call a head paid if (x+1)/2 is composite and free otherwise.
Every expired prime must divide some paid x+1 by cross multiplication
in (2), since a free payment is to a repeated end, never to an
expired simple prime. We claim at least two paid heads are needed.

Suppose there is just one, X. Each repeated end p^e in the group
requires p^(e−1) | X+1 by (2), as at most one free head pays p.
If X itself ends at p^e, reducing 1+2^h(X−1)=p^e modulo p^(e−1)
gives p^(e−1) | 2^(h+1)−1. This is impossible for e≥3 and p>100
since 2^(h+1)≤2e(p+1). For e=2 the oddness of X gives
2^h≤p+1 by lifting. The only possible odd multiple of p below
2p+2 is p, so X=2p−1, which is free. Thus X ends at a simple
prime.

If there are f free heads and r repeated ends then f≤r by the
distinct companions, and r≤f since X ends at a simple prime.
Equality would pair all repeated ends with free heads. For p>100
the head of p^e is strictly greater than 2p−1, as shown below.
Summing over the pairing makes equality impossible unless f=r=0.
Thus X is alone. If actual, its end is a prime ≥X that would
divide X+1 by (2), impossible. If replaced, put Y=∏ y_j and
V=∏ (y_j−1) over J. Then (X+1)/2=Y/(Y−V). With at least two
expired primes, Y−V>Y/min y_j, larger than every proper divisor
of Y. With just one, X=2y_j−1 contradicts maximality. This
proves the claim.

## Ordering the companions

If the head x of p^e is ≤2p−1, then

    1+p+⋯+p^(e−1) ≤ 2^(h+1) ≤ 2^ν₂(p^e−1) ≤ e(p+1).

For e≥3 and p>100 this fails. For e=2 we have 2^h≥(p+1)/2
and 2^h divides the one of p±1 divisible by four. Thus p=2^h±1
or p=2^(h+1)−1. The first minus case gives x=p, impossible.
The plus case forces h even and the companion 2p−1=2^(h+1)+1
a power of 3. Its exponent is even by reduction modulo 8, so
factoring the difference of squares forces 2^(h+1)=8.
The last case gives x=2p−1, excluded for p>100 by the elementary
[Mersenne calculation](LowPowerReturns.md#why-the-mersenne-list-stops)
applied to the chain from 2p−1 to p². This proves strict ordering
whenever the companion is present.

## From cuts to iterated logarithms

There are at most u/2+2 cuts by the claim. Within a group between
cuts, including initial and final groups, 1+L grows by at most
F=(1+R)^B in total. Across a cut the elementary bound h_i<x_i
from HalfTower31 and the head estimate give

    L_{i+1} ≤ B(L_i+2^(L_i)) + log(4B).

Thus if Z is 1 plus the last head log of a group, the next such
value satisfies Z'≤C·2^Z for C=10BF. Initially Z≤F(1+log(4B)).
Adding 2 log C to Z makes each transition at most one binary
exponential in the shifted variable. As B≤2K+2, log C=O((K+2)²).
The initial shifted variable has log* at most log* (K+2)+O(1).
Finally H≤L_B+2^(L_B) and log n≤B(1+H)H, costing only a constant
number of further iterations beyond the larger of B and Z.
This proves (1). It does not bound u or K uniformly.

[Finite checks](gaps32.py) and [output](gaps32.log) test the ordering
and divisibility exclusions for 100<p<10000 and 2≤e≤12, and the
singleton divisor inequality for sets of two to five odd primes below
80. The last line replays the weight and prefix tests in Weighted32.
These tests do not establish the asymptotic statements by themselves.
