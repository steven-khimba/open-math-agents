# A valuation for every mixed divisor and a product bound for 1052

Let p>1 be odd. For each odd d with at least two distinct prime
factors put

    C_d = Φ_{2d}(p),   b = max(ν₂(p−1),ν₂(p+1)),
    H(d) = Σ_{r prime dividing d} ν₂(r−1).

Then, with no assumption about the factorisation of C_d,

    ν₂(C_d−1) = b−1+H(d) = k_d.                                (1)

In particular this number is unchanged when we raise the multiplicities
of primes already in d. Each such divisor of an odd exponent yields
a separate factor of p^e+1. This complements the
[increasing chain estimate](MixedExponent.md).

## Proof of (1)

First evaluate Φ_d(y) for y≡1 mod 4, y≠1, |y|>1. Write B=ν₂(y−1)
and z=log y in the 2-adics, so ν₂(z)=B by the logarithm series.
The cyclotomic product cancels the leading terms a z in exp(a z)−1
since Σ_{a|d} μ(d/a)=0 and ∏_{a|d} a^μ(d/a)=1. The latter follows
prime by prime by cancellation over a different prime of d.
Consequently

    log Φ_d(y) = Σ_{n≥1} c_n z^n Σ_{a|d} μ(d/a) a^n,
    Σ c_n X^n = log((exp X−1)/X).

Here c₁=1/2 and all higher odd coefficients vanish because replacing
X by −X multiplies the argument of log by exp(−X). Also
ν₂(c_n)≥−n−floor(log₂ n) by expanding log(1+u), since
ν₂((m+1)!)≤m and the outer denominator is at most n. These bounds
give convergence and justify the series composition at B≥2.

The inner sum is ∏_{r^j || d} r^((j−1)n)(r^n−1).
For n=1 its valuation is H(d). For even n each r+1 adds at least
one extra bit compared with n=1. Hence the linear term has valuation
B−1+H(d), whereas each even term has valuation at least

    n(B−1)−floor(log₂ n)+H(d)+2 > B−1+H(d).

To pass from log to the difference from one, Φ_d(1)=1 by the
same leading term cancellation, so Φ_d(y)≡1 mod 4. On this group
the valuation of the logarithm equals that of the difference from one.
For p≡3 mod 4 take y=−p, since Φ_{2d}(p)=Φ_d(−p). For p≡1 mod 4
use Φ_{2d}(p)=Φ_d(p²)/Φ_d(p), whose numerator has one more bit
of agreement with one than its denominator. This proves (1).

## Forcing a factor with a small power of two in its successor

For odd e and d|e as above, at least one prime q|C_d has
ν₂(q+1)≤k_d. Otherwise the product with multiplicities would be
±1 modulo 2^(k_d+1), contradicting (1) since k_d≥3.

Discard d if some q|C_d divides 2d. There are at most Ω(e) such
discards per p, counting prime factors with multiplicity. Indeed
C_d is odd. For q odd write 2d=q^i m with q coprime to m.
If i>0 then Φ_{2d}(X) reduces modulo q to Φ_m(X)^φ(q^i)
by the quotient formula and Frobenius. The roots of Φ_m have
order m by separability. Thus q and i determine d uniquely.
When i=0 the same separability gives order 2d. In particular on
every retained d the chosen q is at least 2d+1 and

    oddpart(q+1) ≥ (2d+2)/2^k_d.                               (2)

This works for mixed factors even if none are Mersenne primes.

## A simultaneous bound in a unitary perfect number

Use [DiffuseBranches](DiffuseBranches.md) notation. For each odd
nonseed p with odd exponent e_p take every retained d|e_p above.
Then

    Z W ≥ ∏_{p,d} max(1, min(√(2d+1), (2d+2)/2^k_d)).          (3)

Indeed choose one q per pair as above. The selected copies divide
the product of the odd outputs of nonseeds since the C_d are factors
in the exact cyclotomic product. Outside R the copies divide Z.
In R a simple q can occur only once and pays (2) through W.
For a repeated q of exponent f the odd part of q^f+1 is at least
q^(f/2). For even f use (q^f+1)/2. For odd f≥3 use q^f/(q+1)
and q^(3/2)≥q+1. Thus W covers up to f selected copies with
√q per copy. This proves (3) without assuming independence.

For example, if p≡3 or 5 mod 8 and 15^j divides e_p, all j²
divisors 3^u 5^v with 1≤u,v≤j have k_d=4. At most 2j of these
can be discarded since only 3 and 5 can be responsible. For
u,v≥ceil(j/2) and j sufficiently large each surviving factor in
(3) is at least 15^(j/4). Thus log₂(ZW) is at least a constant
times j³ from this one base, and the bounds add across such bases.
In the near equality regime log₂ n=3a+T_R+o(a) of DiffuseBranches
the sum of j³ over such bases with j above a fixed sufficiently
large threshold is o(a), using the exact ledger and ω(n)=o(a).

## Adding pairs of prime-power divisors

For each odd r^J exactly dividing e_p, put h=ν₂(r−1), K=b+2h−1.
In (3) one may additionally multiply, for i=1,3,5,... with i+1≤J,
by

    max(1, min(√(2r^i+1), (2r^i+2)/2^K)).

Indeed write A_i=Φ_{2r^i}(p)=F_r(p^(r^(i−1))). Remove one copy
of r from every A_i if r divides p+1. These are exactly the
imprimitive factors by the order argument above and odd-prime
lifting, which gives valuation one. Write L_i for what remains.

Then ν₂(L_{i+1}−L_i)=K. To see this, consecutive inputs X,Y of
F_r have ν₂(X−Y)=b+h by squaring. For p≡1 mod 4 use the divided
difference in [MixedExponent](MixedExponent.md). For p≡3 mod 4
expand F_r(−1+u)=Σ_{m=0}^{r−1} (−1)^m binom(r,m+1) u^m.
The linear coefficient has valuation h−1. For m≥2 the contribution
to the divided difference has valuation at least

    h−ν₂(m(m+1)) + 2(m−1) > h−1,

by factoring r(r−1)/(m(m+1)) out of the binomial coefficient
and using 4|u. Here ν₂(m(m+1))≤floor(log₂(m+1)).
Removing the same odd factor from both values preserves the result.

The two L values agree modulo four. If all their prime factors
were −1 modulo 2^(K+1), they would both equal the same sign
modulo 2^(K+1), contradicting that exact valuation. Hence one
prime q in the pair satisfies ν₂(q+1)≤K and q≥2r^i+1 by its order.
All pairs are disjoint and use factors outside the mixed divisors,
so the same counting argument applies simultaneously. For fixed r
and bounded b this contributes order J² to the logarithmic lower
bound as J grows.

The bounds can be weak for large b and still miss prime exponents.
They do not settle finiteness. The argument is written
and has not been independently reviewed or formalised.
[Exact valuation checks](check_cyclotomic_mixed.py) and
[results](cyclotomic_mixed.log).
