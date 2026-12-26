# A larger loss in the abundance window

All logs are natural. For a unitary perfect n let a=v₂(n),
X_p=p^v_p(n) for odd primes of n and s the number of simple
odd primes. Write A(T)=Σ_(X_p≥T) log(1+1/X_p). Uniformly
as T tends to infinity,

    A(T)−A(T²) ≤ log 2 − 1/500.                               (1)

This improves [WindowLoss](WindowLoss.md) by varying the
cutoff for the large prime factor of p+1. A consequence for
the least odd full prime power P is

    liminf log s / log P ≥ 2 exp(1/500)                        (2)

on any sequence with P→∞. In particular P≤a^(0.499000999…+o(1)).
These results are unconditional and use classical prime
distribution estimates.

## The varying cutoff

Let x range from T^(17/10) to T² and write t=log x/log T.
For fixed 1/2<θ<1 the logarithmic large-factor calculation
in [Zhao, Proposition 2.3](https://arxiv.org/html/2609.35610v1#S2.SS2)
gives

    #{p≤x prime : P⁺(p+1)>x^θ}
        ≥ (1/2+2 log(2−2θ)−o(1)) x/log x.

Here P⁺ is the greatest prime factor. The error is uniform
for θ in [1/2,10/17]. Indeed the underlying estimate in
Lemma 2.2 uses a cutoff Z just above √x and gives x/2+o(x)
in log weight. For Z<q≤x^θ the Brun–Titchmarsh cost in
log weight is at most

    2x Σ_(Z<q≤x^θ) log q / ((q−1)log(x/q))
       ≤ (−2 log(2−2θ)+o(1))x

uniformly by Mertens and partial summation, since log(x/q)
is bounded below by (7/17)log x. For x^θ<Z just retain
the entire reservoir. Divide by log(x+1) to count primes.

Take θ=1/t, so the required factor exceeds T. We next
discard primes with a factor above x^(1−ξ), ξ=1/100000.
The Selberg sieve calculation in [WindowLoss](WindowLoss.md)
applies with sieve primes through x^(2/25) and squarefree
moduli through x^(6/25). In the untruncated denominator
the mean log modulus is at most (4/25+o(1))log x, hence
at least 1/3−o(1) of its weight survives. The residue
error for each m in p=mq−1 is O(x^(24/25)), using the
same fourth-power bound on the modulus cutoff as in
WindowLoss. The main term is at most

    (3+o(1))(x+1)/φ(m) · (25/(2 log x))².

Summing over even m≤2x^ξ, and using Σ_(m≤y)1/φ(m)
≤3(1+log y), gives at most

    (9(25/2)² ξ+o(1)) x/log x ≤ 0.015 x/log x

for all sufficiently large x. Removing p≤x/(log x)²
costs o(x/log x). For the others x^(1−ξ)≤p^β with
β=1−1/110000, uniformly at large x.

Let F(x) count primes T≤p<x having a prime divisor q
of p+1 with T<q≤p^β. The preceding estimates give

    F(x) ≥ (0.485+2 log(2−2/t)−o(1)) x/log x.

Select one eligible q for each such p.

## Accounting for the missing primes

Summing the reciprocals of the p counted by F(T²), and
retaining just the integral term of partial summation
from T^(17/10) up to T², gives at least

    ∫_(17/10)^2 (0.485+2 log(2−2/t)) dt/t − o(1).

Set z=2/t−1, so the integral runs from 0 to 3/17 with
integrand (0.485+2 log(1−z))/(1+z). The numerator is
positive throughout, and log(1−z)≥−z−z²/(2(1−z)).
Using 1/(1+z)≥1−z gives the lower bound

    ∫_0^(3/17) (0.485−2.485z+z²) dz = 95757/1965200 > 0.0487.

Write D for the reciprocal sum of absent or nonsimple primes
in [T,T²). The p of this kind cost at most D. For simple p
and simple q at most one p can supply that q, so their cost
is at most Σ_(q≥T) q^(−1/β)=o(1). For a nonsimple or
absent q, the possible p satisfy q^(1/β)≤p<T²≤q².
As in WindowLoss, partial summation of Brun–Titchmarsh
bounds their reciprocal sum by

    (2 log(109999)+o(1))/q.

Thus (1+2 log(109999))D≥0.0487−o(1). Since the coefficient
is below 24.3, the loss exceeds 1/500 with slack. Mertens
and the O(T^(−1/2)) bound on higher powers prove (1).

## The number of simple primes

For s→∞, the [global bound in CommonSupply](CommonSupply.md#a-global-bound-using-only-primes-with-many-distinct-suppliers)
at M=s+1 has S(M)=0 and gives

    A(s+1) ≪ (1+log log(s+1))/log(s+1).

Alternatively the contribution of simple p≥s+1 is at
most the reciprocal sum of the first s primes above s.
By the prime number theorem these all lie below 3s log s
for large s. Mertens then gives o(1), and the higher
powers contribute o(1) as well.

Whenever T→∞ and A(T)≥δ>0, the number s tends to infinity,
since simple powers cost at most s/T and higher powers
cost o(1). Mertens between T and s+1 therefore yields

    liminf log s / log T ≥ exp(δ).

For P→∞, the total odd abundance in logs tends to log 2
and (1) gives A(P²)≥1/500−o(1). Apply the last estimate
with T=P² and any fixed δ<1/500, then let δ increase
to 1/500. This proves (2). The bound on P follows from
s≤a+1. The proof leaves open families with small P, and
places no upper bound on the number of simple primes.
