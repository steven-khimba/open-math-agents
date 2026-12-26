# A linear shifted-product bound outside primes and prime squares

Take any odd integer p>1 and any exponent e>1. Define

    U(p,e)=∏_{q odd prime} oddpart(q+1)^ν_q(p^e+1),
    b=max(ν₂(p−1),ν₂(p+1)),     B=2^(b−1).

**Theorem.** Unless e is a prime or a prime square,

    U(p,e) ≥ e/C_b,    C_b=(2B)^(2b+5) · 4B · B^(b(4B+b²+1)).

There is no sieve or assumption about the size of p. In particular
the constant is absolute for all p≡3 or 5 modulo eight. Its size
is deliberately conservative. The proof uses the elementary
valuation facts and disjoint factor selections in [AllExponent](AllExponent.md).
It does not use any conjecture on primes.

For a unitary perfect n choose any k odd nonseed bases p with
b≤b₀ and exponents covered by the theorem. The simultaneous
[convexity bound](PrimeExponentCost.md#paying-for-every-copy) gives

    ∏ e_p ≤ C_{b₀}^k ZW.

For exponents tending uniformly to infinity this implies
Σ log e_p ≤ (1+o(1))log(ZW). This controls the logarithms of
these exponents. The heights e_p log p are much larger.

## A spare factor from every pair

For an odd integer A write u(A)=∏_{q|A} oddpart(q+1)^ν_q(A)
over odd primes q, so u is completely multiplicative.
Write C_d=Φ_{2d}(p). For odd primes s<r put G=C_{sr},
h_v=ν₂(v−1). Then

    u(G) ≥ s/(2B).                                              (1)

Indeed G=F_r(p^s)/F_r(p), where F_r(X)=(X^r+1)/(X+1).
The divided difference on two inputs congruent to p modulo four
has valuation h_r−1, by the [calculation at 1](MixedExponent.md)
or [expansion at −1](CyclotomicMixed.md#adding-pairs-of-prime-power-divisors).
Thus ν₂(G−1)=K=b−1+h_r+h_s. Choose q|G with
t=ν₂(q+1)≤K, as in AllExponent. Except possibly q=r,
every such q equals 1+2krs with k≥1 by the order argument there.

In that case l=min(h_r,h_s,t−1) gives 2^l dividing k+1,
so oddpart(q+1)≥rs/2^(t−l)≥s/B since
t−l≤b−1+max(h_s,h_r) and 2^max(h_s,h_r)<r.
If q=r then r divides p^s+1 but not p+1 and r=1+2ks.
For r≡1 modulo four, t=1 suffices. Otherwise h_r=1 and
t≤b+h_s. Taking l=min(h_s,t−1) gives t−l≤b,
hence oddpart(r+1)≥s/(2B). This proves (1).

## Paying for both primes at once

If s≡3 modulo four then

    u(C_r G) ≥ rs/(4B²).                                       (2)

When r≡1 modulo four, use the direct r/B bound on C_r
and (1). When r≡3 modulo four, K=b+1. If r does not divide G
we already get rs/(2B) from the primitive q in G.
Suppose r|G. Then r occurs once, by lifting. Write t_r=ν₂(r+1).
If t_r>b+1, the quotient G/r satisfies ν₂(G/r+1)=b+1
since G+r=(G−1)+(r+1). The sign test now gives a primitive
q in G/r with t≤b+1, again sufficient.

If t_r≤b+1 the copy of r in G pays at least s/(2B) by (1)'s
calculation for q=r. For p≡1 modulo four, C_r has no factor r
and ν₂(C_r−1)=b. This gives another prime with cost ≥r/B.
For p≡3 modulo four use instead F_r(p^s)/r=C_r G/r, whose
difference from one has valuation b. Its primes are 1 modulo
2r and distinct from r, giving the same extra cost. This proves
(2) even when the two estimates would otherwise select the same
prime. The only factors used are C_r and C_{sr}.

## The smallest prime power

Let e be odd, s its smallest prime factor and s^J its exact
s-part. Use only factors C_{s^i} with 1≤i≤J here. Put
D=(2B)^(2b+5). Their combined cost is at least s^(J−1)/D,
and at least s^J/D if s has the direct estimate of AllExponent
or J≥3.

For direct estimates each index i pays max(1,s^i/B), at least
s for i>b and at least s/B otherwise. In the other case s≡3
modulo four. Use [the adjacent pairs](AllExponent.md#the-remaining-powers-of-s)
at indices i=J−1,J−3,... down to 1 or 2. They pay
max(1,s^i/(2B)) each. Truncate each weight i to min(i,3).
For i≥b+3 there is no loss relative to s^min(i,3), and there
are at most b+2 smaller indices. The truncated weights sum to
at least J−1, and to at least J for J≥4. For the latter, check
J=4,5 and increase J by two, gaining three.

For J=3 put L_i=F_s(p^(s^(i−1)))/c with c=s if s|p+1 and
1 otherwise. In either nondirect case L_i≡−1 modulo four.
If ν₂(s+1)≠b, the valuation facts for F_s at ±1 give
ν₂(L_i+1)=min(b,ν₂(s+1)) for every i. Otherwise each pair
of adjacent values differs with valuation b+1, and L₃−L₁
has valuation b+ν₂(s²−1)=2b+1 by the odd divided difference
and lifting. Thus at least two of the three L_i have
ν₂(L_i+1)≤2b+1. Each of those has a prime q with
ν₂(q+1)≤2b+1 and q≥2s^i+1. The two payments together are
at least s³/2^(4b), which is at least s³/D.

## Combining without accumulating a loss per prime

For each r>s with r^I exactly dividing e take the bundles
C_{r^i} C_{sr^i}, 1≤i≤I. Each pays at least max(1,r^i/B)
by AllExponent. Hence the total per r is at least r^I/B^b,
since i>b costs no loss compared to r. If the smallest prime
power only gave s^(J−1)/D, use (2) in one of these bundles
at i=1 instead of the r/B estimate, gaining s/(4B).
This is available whenever needed since the isolated prime and
prime square were excluded.

Finally every pair s<u<r of primes dividing e gives a further
unused C_{ur}. For fixed r, if at least b² earlier primes u>s
satisfy u≥4B, (1) gives at least 2^(b²)≥B^b in total,
absorbing the entire loss for r. At most 4B+b²+1 primes r
fail this count. No pair is used for two different r. All the
cyclotomic factors used throughout are distinct factors of p^e+1.
This proves the stated constant. Even e follows from AllExponent
since ((3^e+1)/2)^(2/3)≥e for e≥2.

[PARI/GP checks](check_linear_cost.gp) cover pair estimates,
including cases with a common prime, and the cubic estimate
([log](linear_cost.log)). The argument has not been independently
reviewed or formally verified.

## The remaining squares are separated

For an odd prime s set G(p,s)=F_s(p^s). If

    U(p,s²) < s²/2^(2b),                                        (4)

then p≡s≡3 modulo four, s∤p+1, ν₂(s+1)=b, and

    2^K ≥ 2s³/(2^b U(p,s²)),       K=ν₂(G(p,s)+1).              (5)

Indeed a direct s already pays at least s³/B². In a nondirect
case with ν₂(s+1)≠b, both L_i from the cubic argument have
ν₂(L_i+1)≤b, also sufficient. When p≡1 modulo four, a
nondirect s divides p+1 and occurs at least twice in p^(s²)+1.
Those copies pay ((s+1)/2^b)² or more in the equal-valuation
case. Thus only the stated alternative remains. Now G(p,s)≡−1
modulo four, so its primes pay at least 2s²/2^K. By (4) we have
K>b+1, forcing ν₂(F_s(p)+1)=b+1 by the adjacent difference.
This gives a separate payment ≥s/2^b and proves (5).

For fixed p≡3 modulo four and distinct r,s≡3 modulo four,

    ν₂(G(p,r)−G(p,s))=ν₂(r−s).

To see this compare F_r(p^r) with F_r(p^s) first. Their difference
has valuation b+ν₂(r−s) by the odd divided difference. Changing
F_r to F_s at p^s gives valuation exactly ν₂(r−s) by subtracting
the two numerators, lifting and cancelling the denominator.
For fixed s≡3 modulo four and distinct x,y≡3 modulo four the
analogous valuation is ν₂(x−y), since powering by s is an odd
divided difference at odd inputs.

Consequently any two exceptions (4) at a fixed p with r<s
satisfy s−r≥2^(b+1)r by (5). For any fixed p and ε>0,
there are only O_{p,ε}(log log A) primes s≤A for which
U(p,s²)<s^(2−ε), since eventually consecutive exceptions satisfy
s>r^(1+ε/2). At a fixed s any two exceptional bases differ
by more than 8s. These are pointwise spacing results, leaving
possible isolated exceptions at arbitrarily large heights.

[Exact difference checks](check_square_cost.py) and [output](square_cost.log).
