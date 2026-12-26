# A simultaneous size bound with no sieve on the exponent

For any odd integer p>1 and e>1 write

    U(p,e)=∏_{q odd prime} oddpart(q+1)^ν_q(p^e+1).

This notation includes the whole row, unlike the primitive part
in [PrimeExponentCost](PrimeExponentCost.md). In a unitary perfect
number n with a=ν₂(n) and e_p=ν_p(n), let T consist of odd primes
of n not dividing 2^a+1. The [convexity argument](PrimeExponentCost.md#paying-for-every-copy)
gives ∏_{p in T, e_p>1} U(p,e_p) ≤ ZW.

**Even e.** We have U(p,e) ≥ ((p^e+1)/2)^(2/3).
Every odd prime q dividing p^e+1 is 1 modulo four since −1 is
a square. Hence oddpart(q+1)=(q+1)/2≥q^(2/3) for q≥5, by
expansion or monotonicity of (q+1)/q^(2/3). Multiply over copies.

**Odd e.** Put b=max(ν₂(p−1),ν₂(p+1)), B=2^(b−1), and write
s for the least prime divisor of e. A prime r dividing e gets the
direct estimate if any of the following hold:

* r≡1 modulo four,
* p≡1 modulo four and r does not divide p+1,
* p≡3 modulo four and r divides p+1.

For every r^J exactly dividing e with r>s or with the direct
estimate, include the factor

    ∏_{i=1}^J max(1,r^i/B).                                      (1)

For s^J exactly dividing e without the direct estimate, include

    ∏_{i=J−1,J−3,..., i≥1} max(1,s^i/(2B)).                     (2)

Then U(p,e) is at least the product of all included factors.
In particular, writing Ω for the count with multiplicity,

    U(p,e) ≥ e / (s · B^Ω(e)).                                  (3)

Indeed the indices in (2) sum to floor(J²/4)≥J−1 and
(2B)^floor(J/2)≤B^J since B≥2. The factor s can be dropped
if it has the direct estimate. All these statements are elementary
and apply inside the exceptional set of [IteratedCost](IteratedCost.md).
For a single prime without the direct estimate (2) is empty.

## A uniform consequence for composite exponents

For fixed p and any ε>0 there is a constant c(b,ε)>0 such that
for every odd e>1,

    U(p,e) ≥ c(b,ε) e^(1−ε)/s.

Indeed for each r>B^(1/ε) the factor B^J in the proof of (3)
costs at most r^(εJ). For the finitely many smaller primes the
ratios of (1) to r^J and (2) to r^(J−1) tend to infinity as J
grows by the quadratic index sums. Their positive minima, capped
at one and multiplied, give the constant. In particular every
composite e has U(p,e)≥c(b,ε)e^(1/2−ε), including even e by
reducing the constant if necessary. The constants are uniform
over all bases with bounded b, for example p≡3 or 5 modulo eight.
For odd e with s direct the denominator s can be removed entirely.

In a unitary perfect number these bounds multiply over nonseeds.
For example in a family with bounded b and composite exponents
growing uniformly, Σ log e_p ≤ (2+o(1))log(ZW) over those bases.
No restriction on prime divisors of the exponents is required.

## Valuation facts

Write F_r(x)=(x^r+1)/(x+1), h=ν₂(r−1). For i≥1 use x=p^(r^(i−1))
or an odd power thereof. Put c=r if r divides x+1 and 1 otherwise.
The integer L=F_r(x)/c exceeds one. Every q|L has order 2r for x
since a common factor with x+1 must be r and lifting gives just
one copy of r in that case. Consequently r^i divides q−1.

For x≡1 modulo four,

    ν₂(F_r(x)−1)=b+h−1,   ν₂(F_r(x)−r)=h.

The first follows by squaring in x(x^(r−1)−1)/(x+1), and the
second by subtraction. For x≡3 modulo four the two values are
h and b+h−1 respectively. The former follows from the same
identity. For the latter expand F_r(−1+u) at u=x+1. The linear
coefficient is −r(r−1)/2 and the coefficient at degree m≥2 is
(−1)^m binom(r,m+1), of valuation at least h−ν₂(m(m+1)).
The higher terms have strictly greater valuation than the linear
one since b≥2. Also when r≡3 modulo four the divided difference
of F_r at any distinct odd arguments is odd by reducing modulo two.

If a positive odd product has valuation K≥2 after subtracting one,
some prime q in it has t=ν₂(q+1)≤K. Otherwise the product would
be ±1 modulo 2^(K+1), impossible. The same selection works for
two products agreeing modulo four with difference of valuation K:
if every factor had t>K the signs would have to agree.

## Recovering the part lost to h

If q=1+2k r^i with k≥1 and t≤b+h−1, put l=min(t−1,h).
Since r≡1 modulo 2^l and 2^(t−1) divides kr^i+1, we have
2^l dividing k+1. Thus k≥2^(l−1), also for l=0. It follows that

    oddpart(q+1)=(kr^i+1)/2^(t−1) ≥ r^i/2^(t−l) ≥ r^i/B.

In the last inequality t−l≤b−1. For a direct prime the valuation
of L−1 is between 2 and b+h−1 by the preceding formulas. Taking
x=p^(r^(i−1)) proves (1) with a copy from Φ_{2r^i}(p).

## Using the smallest prime to cover every other prime

Suppose r>s does not have the direct estimate. In particular
r≡3 modulo four. With x=p^(r^(i−1)) use the additional factor

    G=F_r(x^s)/F_r(x)=Φ_{2sr^i}(p).

The odd divided difference gives ν₂(G−1)=ν₂(x^s−x)=b+ν₂(s−1).
If r does not divide G, every q|G has order 2sr^i for p.
Indeed a prime of G divides F_r(x^s), hence if different from r
its order contains r^i, ruling out s since s<r. Separability
of the cyclotomic factorisation away from 2sr then gives the order.
Select q with t≤b+ν₂(s−1). Its oddpart(q+1) is at least

    2sr^i/2^(b+ν₂(s−1)) ≥ r^i/B.

If r divides G then r divides x^s+1 but not x+1, since both
F values have at most one copy of r. Thus p≡3 modulo four by
failure of the direct estimate. For L=F_r(x^s)/r we now have
ν₂(L−1)=b. Every prime of L still has q≡1 modulo 2r^i, and
the selection with t≤b gives at least r^i/B.

The two possible cyclotomic indices used here are r^i and sr^i
after dropping the common factor 2. They are distinct across the
different choices (r,i), since s is the fixed smallest prime.
They are also separate from powers of s.

## The remaining powers of s

When s lacks the direct estimate, s≡3 modulo four. For adjacent
indices i,i+1 compare F_s(x) and F_s(x^s) at x=p^(s^(i−1)).
Both have the same r-removal convention above with r=s, since
x^s≡x modulo s. Divide both by that same c. Their difference
has valuation b+1 by the odd divided difference and squaring.
So some q in the two reduced factors has t≤b+1 and q≥2s^i+1.
It contributes at least s^i/(2B). Pairing downwards from J
proves (2). All selected copies lie in disjoint cyclotomic
factors of p^e+1, which suffices even when a prime recurs.

## Scope

[Integer replay](check_all_exponent.py) and [output](all_exponent.log)
check the selections and final inequality against exact small
factorisations, including the case r|G. These checks do not prove
the general result. The estimate can be weak when b is large
or e is an exceptional single prime. It controls logarithms of
exponents and does not give a fixed fraction of e log p for odd e.
