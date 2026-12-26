# An effective bound for repeated ends after a Mersenne head

**Result.** Let x=2^t−1 with t≥2. Suppose the h+1 terms
1+2^j(x−1), 0≤j≤h, are full powers of distinct odd primes,
and the last is p^e with e≥2. Then t,h,p,e are bounded by
effectively computable absolute constants.

Use the [chain decomposition of lania980 with OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
This replaces the appeal to Ridout in the local argument of
[Unconditional36](Unconditional36.md#the-power-of-two-exception)
by a fixed-exponent gap bound and a finite 2-adic expansion.
No abc, density or geometric height hypothesis is used.
Logs are binary and all implied constants below are effective.

## Bounding the exponent and the relative length

We have h<t, since the term at step t is divisible by x.
If h=0, p^e+1=2^t is impossible. For even e it is 2 modulo 8,
and for odd e the quotient by p+1 is an odd integer greater
than one. Put

    N=t+h,       L=h+1,       p^e=2^N−2^L+1,       1≤h<t.           (1)

We bound N absolutely. First, as in Unconditional36, write
N=eu+r, 0≤r<e, and apply
[Matveev's product bound, Theorem 2 as quoted by Bravo and Herrera](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
over the rationals to

    0 < |(p/2^u)^e 2^(−r)−1| < 2^(1−t).

The log heights are at most N/e and 1, and the exponents are
bounded by e. Omit the second factor if r=0. Thus
t−1 ≪ (N/e) log(2e). Since N<2t and t≥2, this bounds e
effectively by e ≪ log(2e).

Choose d=2 for even e and any prime divisor d of e otherwise.
Set P=p^(e/d), so P is odd and P^d=2^N−2^L+1. Apply
[Bugeaud, §2, (2.1) and (2.3)](https://arxiv.org/pdf/2604.27490#page=3)
with prime set {2}, fixed exponent d, smooth integer 2^N and
perfect power P^d. These estimates give an effectively computable
positive c_d such that, apart from effectively bounded N,

    L > log(2^L−1) ≥ c_d N.                                       (2)

Here 2^L−1≥3 and the base P is coprime to 2. The square case
uses (2.1), and the odd prime case uses (2.3). Only finitely
many d have to be considered by the preceding bound.

We also have L≤N/d+2. Indeed ν₂(P^d−1)=L by (1). For odd d this
is ν₂(P−1). For d=2 one of P±1 has order one and the other
is at most P+1. Use P<2^(N/d) in both cases.

## An exact truncation

Write Z=2^L. Choose an integer m in the closed interval

    [N/(dL)+1/2, N/(dL)+3/2].

This has length one and m is effectively bounded by (2). The
point of the choice is the margin

    min(N,mL) − max(N/d,(m−1)L) ≥ min(L/2,N/4−1).                  (3)

Indeed mL−N/d≥L/2, mL−(m−1)L=L and N−N/d≥N/2.
Finally (m−1)L≤N/d+L/2≤3N/4+1.

For each of the finitely many pairs (d,m) form the polynomial

    T(X) = Σ_{j=0}^{m−1} binom(1/d,j)(−X)^j ∈ ℚ[X].

By the formal binomial identity, T(X)^d−1+X is divisible by
X^m over ℚ. Thus

    ν₂(P^d−T(Z)^d) ≥ min(N,mL)−O_{d,m}(1),

where all denominator losses come from fixed rational polynomials.
For sufficiently large L, T(Z) is 1 modulo 4 in the 2-adic
integers. For odd d put σ=1. The factor of P^d−T(Z)^d left
after removing P−T(Z) is odd. For d=2 choose σ=±1 with
σP≡1 modulo 4. The factor σP+T(Z) has order exactly one. Hence

    ν₂(σP−T(Z)) ≥ min(N,mL)−O_{d,m}(1).

On the other hand, after multiplying σP−T(Z) by the fixed common
denominator of T, its ordinary absolute value is at most

    O_{d,m}(1) · 2^max(N/d,(m−1)L).

By (2) and (3), a nonzero integer cannot have these two bounds
once N exceeds an effective threshold. Thus σP=T(Z) exactly
above that threshold.

If m=1 this contradicts P>1. Otherwise let Q(X)=T(X)^d−1+X.
We need Q(2^L)=2^N. Unless d=m=2, the degree d(m−1) is at
least three, and the two highest coefficients of Q are nonzero.
They come from the highest coefficient of T raised to d and
from its (d−1)st power times d times the next coefficient.
No coefficient of the binomial truncation vanishes.

Choose a fixed positive denominator B clearing Q and write
B Q(X)=X^j A(X) with A integral and A(0)≠0. The polynomial A
is nonconstant by the two coefficients just identified. Now

    A(2^L)=B 2^(N−jL).

For L>ν₂(A(0)) the left side has 2-order exactly ν₂(A(0)).
Thus N−jL is fixed, making the right side constant. This
effectively bounds L by an ordinary polynomial root bound,
and (2) bounds N. In the exceptional case d=m=2,
T(X)=1−X/2 and Q(X)=X²/4, so N=2L−2=2h and t=h, impossible.

This proves the stated effective local bound. No numerical
cutoff has been computed.
