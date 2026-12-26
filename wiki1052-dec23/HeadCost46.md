# A cost in active heads for every divisor group

Use [Levels46](Levels46.md), binary logs and T=τ(oddpart(a)).
Let s count the distinct seed primes dividing Y=2^a+1.
Write F for the number of seed ends that are immediate followers
2^(t+1)−3 of Mersenne heads 2^t−1. Thus F=0 unless a is twice
odd. Write B for the number of **active heads whose chain ends
at a seed**. Set L=log T. As T grows,

    B+F+E ≫ T L log L.                                              (1)

The stronger bound ≫ T L² holds under the hypotheses of
[LargeGroupCost](LargeGroupCost.md). These are consequences
of the cited elementary layer estimates. They need no Artin
or abc input and allow arbitrary numbers of other active heads.

In particular for a odd or divisible by four and n=O(8^a),
all but o(s) seeds are ends of active chains, and at least
order T log T log log T such distinct chains are required.
When a is twice odd the exceptional pairs counted by F
can still absorb this bound. In that case [Levels46](Levels46.md)
still forces at least half the divisor count in active heads
when E=o(√a/log log a).

## A bound for the other seeds

Write J=∏_{p seed} X_p/Y and H=∏_{p odd nonseed} oddpart(X_p+1).
The [exact size identity](ScaleDensity.md#exact-size-identity-and-a-growth-alternative)
gives log(JH)≤E+2s since every seed has binary valuation at
most two in its successor. Put l=s−B−F. We claim

    l log(2+l) ≪ 1+log(JH).                                         (2)

Every seed is an end. Ignore the possible singleton 3. A free
singleton end x=2r−1 requires r to have exponent at least two
and receives the binary payment at its own base. If r is a
seed then r divides J by the additional payment from x.
Otherwise its full block has odd successor part at least
(r²+1)/(r+1)≥r−1 since its binary part is at most r+1.
Thus we can charge log(r−1) to J or H. These r are distinct.

Every other end counted in l has a penultimate block Z
congruent to 1 modulo four, by the cases in Levels46.
This block cannot be a seed, so (Z+1)/2 contributes to H.
The values Z are distinct. Within either collection of charges,
k entries cost ≫ k log(2+k) by distinctness and the factorial
bound. A nonseed can be used once in each collection, so
adding the costs loses at most a factor two. This proves (2).

It follows that s≪B+F+E+1. Indeed l≤s/2 gives this directly,
and otherwise s log(2+s)≪E+2s+1. Thus log(JH)≪B+F+E+1.
Now [ManySeed2](ManySeed2.md) gives (1), and LargeGroupCost
gives the stronger version. When E is bounded and s grows,
(2) also gives l=O(s/log s). More generally when T grows
and E=o(T L log L), we have s≫T L log L, so l=O(s/log s).

In fact apart from O((1+log(JH))/log(2+log(JH))) further
seeds all the active chains counted by B have at most one
step. Apply the same penultimate charge to all chains with
at least two steps.

**Singleton refinement.** If a is odd or divisible by four,
the very same bound holds for all nonsingleton seed chains.
Indeed a penultimate block Z≡3 mod 4 would give end 2Z−1≡5
mod 8, hence an odd power of a prime p≡5 mod 8. The order
of two there has two-part four, impossible for this a.
Thus all penultimate blocks are 1 mod 4. In (1) one can
therefore replace B by the number of active singleton seed
chains in these two cases, by including every nonsingleton
in the proof of (2).
