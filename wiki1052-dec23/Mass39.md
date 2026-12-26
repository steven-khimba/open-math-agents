# Mersenne heads take a vanishing fraction of any binary successor

Use the [maximal chains of lania980 and OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
For any unitary perfect n let P be the product of the **ends** of
all odd chains starting at x=2^t−1 (including x=3). For every integer
b≥2 and ε>0, uniformly in n,

    log gcd(P,2^b+1) ≪_ε b/(log b)^(2−ε).                         (1)

Here and below logs are binary. We assume the [base-two Artin
density input](ArtinForest.md#inputs-and-provenance). The argument
uses no abc or geometric height conjecture. For bounded chain
lengths the estimate holds without Artin density. Uniformity in b
lets us treat other suppliers even when b is unrelated to a=ν₂(n).

## A sparse congruence and an index progression

Each t is prime by the factorisation in [Moving37](Moving37.md).
Also h<t for the number of steps since the block at index t
would share the base of x. Repeated ends are absolutely bounded
by [Unconditional36](Unconditional36.md#the-power-of-two-exception).
We can therefore take a simple end

    p = 2^(t+h)−C,        C=2^(h+1)−1,        p | 2^b+1.

The case h=0 forces t=2 by the order of two, so take h≥1.
Put d=ord_p(2)/2, an integer dividing b with b/d odd. Then

    t ≤ log p+1 ≪ √(dh).                                         (2)

Indeed p divides 2^d+1, so h<t≤d+1. Choose 1≤j≤J=⌈√(d/h)⌉
with |j(t+h)−2dk|≤2d/J for some integer k by pigeonholing.
Writing the signed remainder as r, we have C^j≡2^r mod p.
Clearing a power of two gives a nonzero difference because
C is odd and exceeds one. Hence log p≤j(h+1)+|r|+1, giving (2).

Let m be the odd part of d. From 2d | p−1=2^(h+1)(2^(t−1)−1)
we have ν₂(d)≤h and ord_m(2)|t−1, with order 1 for m=1.
There is an additional divisor of t−1,

    D_h = lcm{ℓ−1 : ℓ odd prime ≤h/2, 2 primitive modulo ℓ},

using 1 for an empty list. Otherwise some such ℓ would not
divide x−1. Two terms of 1+2^j(x−1), 0≤j≤h, would then vanish
modulo ℓ, impossible. Since x−1=2(2^(t−1)−1), the assertion follows.
Artin density gives τ(D_h)≫h/log h for large h. The elementary
divisor bound thus gives D_h≫_K h^K for every fixed K.

## Summation by the exact order

Write M=lcm(D_h,ord_m(2)). We have M≫log(2d), since either
h≥(log d)/2 or m≥√d and ord_m(2)≥log(m+1). For 0<η<1/2,

    φ(M) ≫_η M^(1−η/2) ≫_η h^4 (log(2d))^(1−η).                 (3)

Use D_h≫_η h^(8/η) for the last η/2 power. For bounded h the
same inequality holds with a constant depending on its bound
and without any density input.

Take X=C₀√(dh) large enough for (2). For M≤√X the
[Brun–Titchmarsh inequality](https://encyclopediaofmath.org/wiki/Brun-Titchmarsh_theorem)
bounds the number of prime t≤X congruent to 1 modulo M by
O(X/(φ(M) log(2d))). For M>√X, use at most X/M such indices
since 1 is excluded. In this case M≫h^4 (log(2d))² by taking
the geometric mean of D_h≫h^8 and √X. Thus the sum of log p at
fixed d,h is

    ≪_η X²/(h^4 (log(2d))^(2−η))
    ≪_η d/(h³ (log(2d))^(2−η)).

Each index determines its end uniquely for fixed h. Sum over h.
For d<√b use the trivial O(√b τ(b)) total since the primes of
each order divide 2^d+1. For larger d use Σ_{d|b} d ≪ b log log(4b)
by the usual divisor-sum bound. Choosing η<ε proves (1).

In particular, at b=a, the chains with non-Mersenne heads receive
all but O_ε(a/(log a)^(2−ε)) of the log of the binary payment,
counting the full valuations in 2^a+1.
