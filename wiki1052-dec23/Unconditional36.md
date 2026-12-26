# Fixed odd support suffices for finiteness without abc

Use the notation of [FixedSupport36](FixedSupport36.md) and the
[chain decomposition of lania980 with OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
Fix a finite set S of odd primes. Suppose every head x with (x+1)/2
composite has all odd prime factors of x+1 in S. Then only finitely
many unitary perfect numbers satisfy this condition. Thus the largest
such odd prime and the maximum matching weight W both tend to infinity
as n tends to infinity. This proposed unconditional proof is ineffective.

It suffices to bound the ends y=p^e, e≥2, of these heads in terms
of S. The [rest of the proof](FixedSupport36.md#only-boundedly-many-chains-can-touch-a-split)
then applies unchanged, including the elementary Ω bound of
[ClosedChains](ClosedChains.md). Here is the replacement local proof.
Logs are binary. Distinct blocks have distinct prime bases.

## An odd divisor bounds the length

If q is an odd prime dividing x+1, the block at index
j=ord_q(2)−1 would be

    1+2^j(x−1) ≡ 1−2^(j+1) ≡ 0 mod q.

By the telescoped odd identity q is an end base. Thus this block
cannot be internal. We get h≤j≤q−2 for the number of steps h.
When there is such a q, only finitely many positive differences occur in

    2^h(x+1) − p^e = 2^(h+1)−1.

For p outside S use [Bugeaud, Corollary 1.2](https://arxiv.org/pdf/2604.27490#page=2)
with prime set S∪{2}. It bounds both terms for each fixed difference
uniformly over e≥2. For p in S both terms are S∪{2}-units. The
consecutive smooth number gap theorem of Tijdeman recalled on page 1
of the same paper bounds them as well.

## The power-of-two exception

Let x=2^t−1 with t≥2. We have h<t since the term at index t
would be divisible by x. Suppose along a sequence that y tends to
infinity, hence t tends to infinity. Put N=t+h. Then

    p^e = 2^N − 2^(h+1) + 1,      0 < 1−p^e/2^N < 2^(1−t).

Write N=em+r with 0≤r<e. Apply
[Matveev's product bound, Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
to (p/2^m)^e 2^(−r)−1. The logarithmic heights are O(N/e)
and O(1), since log p≤N/e and N/e≥log 3. The exponent bound
is e. If r=0 omit the second factor. Consequently

    t−1 ≪ (N/e) log(2e).

As N<2t, e is bounded. Pass to fixed e and r. The reduced fractions
p/2^m satisfy

    0 < 2^(r/e) − p/2^m ≪ 2^(−t).

This follows by taking the e-th root near one.
For e≥3, m≤2t/3. For e=2 we show the same estimate up to O(1).
When h≥2, 2^(h+1) divides p²−1, so p=2^h d+σ for σ=±1 and d≥1.
Substitution gives

    2^t = 2^h d² + 2(σd+1).

The last summand cannot vanish since that would give p=x, using
the same base twice. As h<t it is divisible by 2^h, so d≥2^(h−1)−1.
Hence log p≥2h−O(1) and t+h≥4h−O(1), as required. Bounded h
also satisfies the estimate.

Thus the error is O((2^m)^(−3/2)) with m tending to infinity.
For r=0 this contradicts rational spacing at 1. Otherwise 2^(r/e)
is algebraic irrational, contradicting [Ridout's theorem](https://mathworld.wolfram.com/RidoutsTheorem.html)
with denominator support {2} and, for example, exponent 5/4.
This completes the proof.

A single edge could still carry a growing weight. This does not force
arbitrarily many disjoint edges or control their share of the radical.

