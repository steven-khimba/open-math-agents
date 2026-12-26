# A bound on the divisors of half the binary exponent

**Update.** [Replacement](Replacement.md) now excludes the entire 5 or 7 divisibility case under these hypotheses.

Suppose n is unitary perfect, v₃(n)=6 and only 3 and 5 may split.
Write a=v₂(n)=2m and f=v₅(n). By [SixBudget](SixBudget.md) and
[BinaryHalves](BinaryHalves.md), m is odd and coprime to 3, and the
only possible prime above 5 dividing 2^a+1 to odd valuation that is
2 modulo 3 is 29.

**For every ε>0, with L=log₂(min(a,f)+2),**

    Ω(m) ≪ L²,       τ(m) ≪_ε L^(2+ε).

Here Ω counts prime factors with multiplicity and τ counts divisors.
This improves the power of the logarithm in [DivisorBudget](DivisorBudget.md)
in this branch. The proof uses the bounded supply at 3 and a positive
proportion of indices for which a pure forest would require a Mersenne
prime at a composite index.

**If 5 divides m**, at least 2021 distinct primes above 300 divide m,
and

    min(a,f) > 2^(2^950).

The same follows if 7 divides m, by the parity relation in SixBudget.
The first conclusion about 2021 primes uses elementary arithmetic.
The double exponential and the asymptotic bounds use Matveev. These
are necessary conditions, not a contradiction.

## Forcing divisibility by lifting

If d|m, p>29 is prime, p≡2 mod 3 and v_p(4^d+1)=1, then the
exponent of p in n is 1+v_p(m/d) by lifting and unique supply.
It must be even, or p supplies a seventh copy of 3. Thus p|m/d.

Starting with 5|m take d=5 and p=41. Exponent two is impossible
since 41²+1=2·29² but 29 occurs only once. Hence 41³|m.
At d=41 take p=10169 and p=43249589. For 10169 write k for its
even exponent. The following cases would give a second supplier.

| k | Divisor of 10169^k+1 | Known supplier |
| --- | --- | --- |
| 2 mod 4 | 37 | 73 |
| 4 mod 8 | 73 | 3 |
| 8 mod 16 | 17 | 67 |

So 16|k and 10169^15 divides m. This gives a large family of usable d.

The [certificate](binary_lifts.txt) begins with an implicit list
containing 43249589. Each line gives t,i,j,h followed by distinct
zero-based indices into the current list. Form

    d=t·41^i·10169^j ∏(indexed primes),     p=4dh+1.

The [checker](check_binary_lifts.py) verifies t=1 or 5, i≤3, j≤15,
and the valuation test modulo p and p². Each new p is distinct, above
300 and 2 modulo 3. For each prime divisor q of p−1 the checker
finds a base whose order modulo every prime divisor of p contains
the full q-part of p−1. This proves primality, using the earlier
primes and trial division for the small factors. Therefore p|m by
induction. The list includes 2021 primes and the last 21 alone have
product exceeding 2^1100.

## A uniform bound on the number of separated groups

For any a=bc with c odd put F_d=Φ_(2d)(2^b), N=bφ(d) and
g=bd/rad(d) for d|c. Write S=2^37 L. Follow payments from the
binary row, stopping at 2, 3 or 5. Use the correction in
[DivisorBudget](DivisorBudget.md) for primes above 5 only. Each such
prime gets its whole power in its first group. A prime l|c can move
one copy from each later index i l^j to its first index i. Thus
at most Ω(c)+ω(c) groups change, where ω counts distinct factors,
and at most 2ω(c) squarefree groups change. Forests are disjoint by
unique supply. Discard changed groups and at most six groups paying
3, including any direct payments. For all remaining groups,

    A F_d = 2^T 5^K,       R=2^(T−N) 5^K,       A=R·2^N/F_d,

where A is the product of 1+1/X over the internal odd powers X and
1≤A<2. The outgoing payments include direct payments to 5.

For g≥2S put x=2^g. The Möbius product has one factor 1+1/x to
exponent μ(rad(d)), and the remaining factors have indices at least
three, each used at most once. Their total absolute logarithm is at
most x^(−3)/(1−1/x). Hence |A−R|≤4/x and 1/2<R<4.
Also K≤f and K≤a+1 by A F_d<2(2^a+1), and |T−N|≤3K+2.
For R≠1 apply [Matveev's real product bound, Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
to 2 and 5 with height parameters 2 and exponent bound B=4(min(a,f)+2).
Zero exponents may be omitted. Since 1+ln B≤4L,

    −ln |R−1| < 1.4·30^5·2^4.5·4·4L < 2^36 L.

Thus |R−1|>2^(−S), and A−1>2^(−S−1).

Link each nonterminal to one child to partition the forest into
chains. Above a terminal X the excess over one at least doubles,
so its chain contributes at most 2/(X−1)≤4/(X+1) to ln A.
Each terminal has X+1=2^t 5^j with t≥1, j≥0, and terminal values
are distinct across all groups. If all successors exceed 2^(4S),
then summing the chain bounds gives

    ln A ≤ 4·2^(−2S) ∑_{t≥1,j≥0} 2^(−t/2) 5^(−j/2) < 18·2^(−2S).

This contradicts ln A≥(A−1)/2. Thus each group with g≥2S and R≠1
uses a different terminal with log₂(X+1)≤4S. There are at most
(4S)² such groups in any one decomposition.

## The finite bound

When 5|m, choose c as the product of the first 2000 list entries.
If min(a,f)≤2^(2^950), then L≤2^951, S≤2^988 and b>2^1100.
Every d|c with an even number of prime factors has F_d>2^N
by the sign of the first Möbius factor. Therefore R>1 in all such
surviving groups. The group count requires

    2^1999 ≤ 4000+6+(4S)²,

which is false.

## Handling groups with R=1

For the divisor bound, consider any surviving group with g≥2S
and g≡2 mod 3. The index g is even. We claim R=1 is impossible.
Indeed R=1 would give K=0 and A=2^N/F_d. The positive Möbius
sign is impossible, and the negative sign gives

    A=(1+1/x)(1+O(x^(−3))).

So every row X in the forest exceeds x−1, since 1+1/(x−1)
already exceeds A. Terminals have X+1=2^t. Such X must be prime:
an even exponent gives X≡1 mod 8, and a proper odd exponent
gives an odd cofactor in X+1. Hence t is prime. It exceeds g,
and g+1 is composite since it is divisible by 3. Thus t≥g+3
and t is odd. The chain bound gives

    ln A ≤ ∑_{j≥0} 2/(2^(g+3+2j)−2) ≤ 1/(3x(1−1/(4x))),

contrary to ln A=(1+o(1))/x. The explicit Möbius error above
suffices already for x≥16.

## Counting the indices

Choose b=2u and c=m/u. Build u from the prime factors of m with
multiplicity, taking primes 1 modulo 3 singly and primes 2 modulo
3 in pairs. Stop at b≥2S. If the blocks run out first, only one
unpaired prime can remain and τ(m)≪_ε S^ε by the elementary divisor
bound. Otherwise u≡1 mod 3 and τ(u)≪_ε S^ε since the last block
increases the divisor count by at most four and the preceding
product was below S.

All squarefree d|c have g=b≡2 mod 3. Hence

    2^ω(c) ≤ (4S)²+6+2ω(c),

so ω(m)=O(log S), including the contributions to u.

For the multiplicities use the original decomposition b=2, c=m.
At prime-power index d=l^j with j odd we have g=2l^(j−1)≡2
mod 3. At most O(ω(m) log S) such indices have g<2S. No such
index loses a copy in the correction, since that would require
l|2²+1 and we leave 5 untouched. At most ω(m) indices gain
copies. The rest are bounded by (4S)²+6. This gives Ω(m)=O(S²)
since at least half the exponents j at each prime are odd.

Return to the grouped decomposition b=2u. At least half the
divisors d|c have g≡2 mod 3. At a prime 2 modulo 3 with
multiplicity h in c, the exponents 0 and all odd j≤h contribute
sign +1 to d/rad(d) modulo 3, while positive even j contribute
−1. The positive count dominates at each prime, so also in the
product. At primes 1 modulo 3 every sign is positive. Consequently

    τ(c)/2 ≤ (4S)²+6+Ω(c)+ω(c) = O(S²).

Multiplying by the bound on τ(u) proves the stated estimate.

## Verification

Run the earlier SixBudget and BinaryHalves checks and then
`python3 check_binary_lifts.py`. [Finite results](binary_lifts.log).
[Lean](BinaryLifts.lean) checks only the local arithmetic, parity
counts and final integer gap. [Axiom output](BinaryLifts.log).
The general proof and combination of the checks are written mathematics.
