# Distinct prime recipients from cyclotomic factors

Write a=v₂(n), w=v₂(a). If w≥2, every prime dividing Y=2^a+1 (a seed) is 1 modulo 2^(w+2). Indeed the order of 2 has dyadic valuation w+1, so the prime is 1 modulo 8, making 2 a square and doubling the required divisibility of the prime minus one.

For an odd prime power p^e exactly dividing a unitary perfect n, write e=2^s u with u odd, x=p^(2^s), and B=v₂(x−1)−1 if x≡1 mod 4, B=v₂(x+1)−1 otherwise. For **each** d|u set

    L = B + v₂(φ(d)).

Skip d=1 when x≡3 mod 4. Every remaining d with L<w+2 forces a distinct odd prime q dividing n outside the seed, with

    ord_q(p)=2^(s+1)d,    v₂(q−1)≤L.

Distinctness is within one row p. There is a stronger test below which can work even when L is large. For example, if w≥2 and p≡3 mod 4 has odd exponent and sends all odd factors of p^e+1 to seeds, **every prime dividing e must be 1 modulo 2^(w+2)**. For each such prime ℓ, either ℓ divides p+1 and is a seed itself, or the stronger test for d=ℓ gives a recipient with v₂(q−1)≤v₂(ℓ−1). In the x≡1 case the d=1 test requires x≡1 mod 2^(w+3) for all recipients to be seeds.

## Exact calculation

Let G be the odd part of Φ_(2d)(x), and A=1 except when x≡3 mod 4 and d is a power of an odd prime ℓ, in which case A=ℓ. For all unskipped d,

    v₂(G−A) = L.

For d=1 this is immediate. Otherwise G is odd since Φ_d(1) is odd. Use the multiplicative Möbius formula, taking t|d with weight μ(d/t). If x≡1 mod 4, G is the weighted product of (x^t+1)/2. If x≡3 mod 4, put y=−x. Then G=Φ_d(y) and the weighted product of t is Φ_d(1)=A (by cancellation of prime valuations). Thus G/A is the weighted product of (y^t−1)/(t log y). Here log is the 2-adic logarithm.

In the first case set z=log x, in the second z=log y, so v₂(z)=B+1≥2. The two functions to multiply are respectively

    f(t)=(exp(tz)+1)/2,     f(t)=(exp(tz)−1)/(tz).

Both have constant term 1, linear coefficient z/2 and coefficient of t^j of valuation ≥jB by v₂(k!)≤k−1. Hence log f(t) has the same linear coefficient and its j-th coefficient has valuation ≥jB−floor(log₂ j), by expanding log(1+U). These estimates justify summation at odd t and regrouping by degree. Each f(t) is an odd 2-adic unit, constant modulo 4 across odd t, so G/A≡1 mod 4. The logarithm on 1+2ℤ₂ is additive by the convergent formal identity, and preserves valuation of the difference from 1 on 1+4ℤ₂.

Summing the series with Möbius weights multiplies degree j by

    J_j(d)=∏_{ℓ^k exactly dividing d} ℓ^((k−1)j)(ℓ^j−1).

This is divisible by φ(d), with J₁=φ(d). All terms after the first have valuation strictly above L, except for a possible tie at B=1,j=2. There J₂/φ(d) is even since d>1. This proves the calculation.

## Removing imprimitive factors

For odd q|G put h=ord_q(p). Then h divides M=2^(s+1)d. In Φ_M(p) a nonprimitive q occurs only when M/h=q^i with i≥1, and then just once. Indeed Möbius inversion of v_q(p^(ht)−1)=v_q(p^h−1)+v_q(t) gives this immediately. Hence q must be the largest prime ℓ of d, since h divides q−1. Write E for the imprimitive part, either 1 or ℓ, and R=G/E. Then

    v₂(R−1) = L if E=A, and v₂(ℓ−1) otherwise.

In the unequal case this follows by subtraction since L>v₂(ℓ−1). In particular R>1 and at least one of its prime factors has v₂(q−1) at most the displayed value. This proves the stronger test and the distinctness by exact order. All recipients divide n by the unitary perfect identity. The result gives no uniform bound on a. For instance u=1 gives at most one test per row and w can stay fixed as a grows.

[Integer controls](check_phase_layers.py) check the valuation formula and independently factor small layers to test the order assertion. This is a written proof, without Lean verification.
