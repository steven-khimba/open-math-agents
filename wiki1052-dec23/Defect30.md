# An exponential height bound from the chain count

Let n be unitary perfect, a=ν₂(n) and H the largest binary logarithm
of any exact prime-power block, including the even one. Partition
the odd blocks into maximal chains x ↦ 2x−1, and write b for their
number. Use the defect K=Ω(n)−2ω(n)+3.

The starting point is [lania980 with OpenAI Codex, Unitary.md,
Sections 1–3, 25 December 2026](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
That note gives the chain count, the telescoping ratio and an
explicit iterated bound. We retain only the last block of each
chain in the abundance denominator, keep track of the numerator
of the deficit too, and use the base-2 Artin density input of
[ArtinForest](ArtinForest.md#inputs-and-provenance). This gives

    a ≤ H ≪ log(b+2) (13/4)^b,
    log n ≪ (log(b+2))² (13/4)^(2b).

In particular, writing Y=2^a+1, the reported chain count gives

    2K ≥ Ω(Y) + (log H − O(log log H))/log(13/4).

All logs are binary. Thus K ≥ (0.29404−o(1)) log a along any
unbounded family. The constant in the upper bound is not made
effective here. This does not impose an upper bound on K.

## Chain accounting and the length input

For clarity, the count b+Ω(Y)≤2K follows as in the cited note.
Write r=ω(n)−1. For odd blocks t, summing Ω(t+1)−2 gives
K−Ω(Y) by the unitary identity. This pays for all chain heads
except 3 and those of the form 2p−1 with p an odd prime. Such
p divide n and must occur to exponent ≥2 or the head has a
predecessor. These remaining heads cost at most K, since
K is the sum over odd blocks of the excess exponent and
ν₂(t+1)−1, with 3 contributing one to the latter.

Add 2^a as a singleton. Order the B=b+1 chains by increasing
first block x. For a chain of h+1 terms its last block is
y=1+2^h(x−1) and its abundance ratio is 2^h(x+1)/y.
We use uniformly

    h ≤ (log x)/0.53949 + O(1).

Indeed the proof of [AllRuns](AllRuns.md#uniform-modulus-by-excluding-two-squares)
applies directly to the terms 1+2^j(x−1), 1≤j≤h. For each
prime p≤h−⌈5 log(4h)⌉ with 2 primitive modulo p, either
p divides x−1 or one of the late terms is a power of p.
In the latter case the exponent is even since 2^j divides
p^e−1 and j>5 log(4h). There are at most two such squares.
Of three indices two would differ by 2u, giving squares
v²=1+2^(2u)(w²−1) with w the earlier square root. To ensure
w>2^u, note that lifting at two gives 2^j≤(p²−1)2e,
so e>2h for large h. Then v² lies strictly between
(2^u w−1)² and (2^u w)². Removing two primes costs only
O(log h) in log product. The density input and partial summation
give log x ≥ (Artin constant / ln 2 − o(1))h, as required.

## The numerator matters after a long chain

For each proper prefix let N/D be the product of its abundance
ratios with no cancellation after telescoping each chain, so D
is the product of its last blocks. Put g=2D−N>0, s=log D and
z=log(D/g). We have 0≤z≤s. Initially both are zero. With x
the next head, each remaining chain has ratio strictly below
(x+1)/(x−1). Thus Bernoulli's inequality yields

    1−2B/(x+1) ≤ (1−2/(x+1))^B < N/(2D).

Consequently log x≤z+log(4B). Upon adjoining this chain,

    s' = s+log y,
    g' = 2^h [g(x+1)−4D] + 2D.

The final g' may be zero. If 2^h>2D, however, the integer
in brackets must be nonnegative and g'≥2D. In that case
z'≤log y. Call this a long transition. For every other
transition h≤s+1, so s'≤2s+z+log(4B)+1.

Set c=1+1/0.53949 and take S=s+E, Z=z+E with
E=C log(B+2) for a sufficiently large absolute C absorbing
the length and head constants. The following componentwise
bounds hold, with 0≤Z≤S:

    long:      S'≤S+cZ,     Z'≤cZ,
    other:     S'≤2S+Z,     Z'≤2S+Z.

At the final transition only S' is needed and the transition
cannot be long. These bounds use log y≤log x+h throughout.

## Grouping transitions

Group each run of l≥0 long transitions with its following
ordinary transition. Starting at S≥Z, the resulting S is
at most F_l times its original value, where

    F_l = 2(1+c+⋯+c^l)+c^l.

With λ=13/4 we have F₀=3<λ and F₁=2+3c<λ².
Also F_{l+1}=cF_l+2 and (λ−c)F₁>2, so every F_l≤λ^(l+1).
This covers all B steps, proving log D_final ≤ E λ^B.
Since each chain's largest block is its last, H≤log D_final.
Each chain contributes at most (1+h)log y ≪ (log y)²
to log n, so summation proves the second bound. The lower
bound on 2K follows by inversion, considering separately
b≥log H and b<log H.

## Verification scope

[Exact checks](defect30.py) and [their output](defect30.log) cover
the five known examples, 663,210 integer tests of the long transition
and the rational induction constants. These checks do not replay
the external classification or establish the density input.
