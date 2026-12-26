# A squarefree Mersenne successor forces exponent one

**Theorem.** Let p>1 be any integer congruent to 1 modulo 4. If the odd part of p^e+1 is a product of distinct Mersenne primes, then e=1. Here e is a positive integer. No assumptions on size, abc, or primality of p are needed.

This strengthens [PureExponent](PureExponent.md). The proof below treats a single prime divisor of e, so the earlier composite-exponent elimination is unnecessary. The key is that the order bound on this divisor is too small to allow a change of even one binary place in a normalised product.

## Two disjoint sets of indices

The odd part exceeds one. Any Mersenne prime is 3 modulo 4, so e is odd (otherwise −1 would be a square modulo such a factor). Suppose an odd prime l divides e. Then p^l+1 divides p^e+1. Put

    t=v₂(p−1)−1 ≥ 1,      h=v₂(l−1),      H=2^h,
    F=(p^l+1)/(p+1).

There are disjoint sets I,J of Mersenne prime indices such that

    (p+1)/2=∏_{i∈I}(2^i−1),       F=∏_{j∈J}(2^j−1).

Both sets are nonempty. For any even number of distinct factors their product Z has v₂(Z−1) equal to the smallest index, by expanding ∏(1−2^j). Conversely a product congruent to 1 modulo 4 has even cardinality.

Now F−1=p(p^(l−1)−1)/(p+1), giving v₂(F−1)=t+h by repeated squaring since p≡1 mod 4. Thus J has even cardinality and minimum k=t+h. At q=2^k−1 the order of p is 2l, since q cannot divide p+1. Hence

    l | 2^(k−1)−1.

If t=1 this is impossible since l≥2^h+1. Thus t≥2 and I also has even cardinality and minimum t. In particular t and k are primes.

## A sharp upper bound for l

For t=2 we have l≤2^(h+1)−1 and l≡1 mod 2^h, so l=2^h+1. Since l divides 2^(h+1)−1 it divides 3. This gives (t,k,l)=(2,3,3).

For t≥3 the primes t and k are odd, so h is even and H≥4. Set D=(2^(k−1)−1)/l. We have D≡−1 mod H. If D≥2H−1 then

    l < 2^t H / (2(2H−1)) ≤ (2/7) 2^t.                        (1)

Otherwise D=H−1. Then h divides k−1. With r=(k−1)/h≥2,

    l=(H^r−1)/(H−1).

Primality makes r prime by geometric factorisation. For odd r, writing x=2^(h/2), the two factors (x^r−1)/(x−1) and (x^r+1)/(x+1) are integers greater than one, impossible. Hence r=2, l=2^h+1, t=h+1 and k=2h+1. Primality of l forces h=2^s for s≥1, since an odd divisor of h greater than one would give a factorisation. Primality of t and k then makes s and s+1 powers of two by the same argument. Thus s=1 and (t,k,l)=(3,5,5).

## No binary place is available

Put A=1+Σ_{i∈I}i, B=Σ_{j∈J}j, P=∏_{i∈I}(1−2^(−i)), Q=∏_{j∈J}(1−2^(−j)), and z=p/2^A=P−2^(−A). Exactly,

    F / 2^((l−1)A) = 2^(B−(l−1)A) Q.                          (2)

The left side is less than z^(l−1) because F<p^(l−1). All J indices are odd and ≥k≥t+1. Thus

    Q ≥ 1−(4/3)2^(−k) > 1−2^(−t) ≥ z.

The left side of (2) is also strictly greater than z^l/P since F>p^l/(p+1). We show z^l>P Q/2 in all cases.

* Under (1), the I indices are odd and A≥2t+3. Hence 1−z≤(4/3)2^(−t)+2^(−A)<(3/2)2^(−t). Bernoulli gives z^l≥1−l(1−z)>1/2.
* For (3,5,5), I omits 5, so all indices after 3 are at least 7 and A≥11. Thus z≥1−1/8−1/96−1/2048>6/7 and (6/7)^5>7/16≥P Q/2.
* For (2,3,3), I omits 3, so all indices after 2 are at least 5 and A≥8. Thus z≥1−1/4−1/24−1/256>7/10 and (7/10)^3>(3/4)(7/8)/2≥P Q/2.

Consequently 1/2<2^(B−(l−1)A)<1, impossible for an integer exponent. This proves the theorem.

## Application

For every unitary perfect n, **any odd prime p≡1 mod 4 occurring repeatedly forces an odd prime factor of p^v_p(n)+1 which is non-Mersenne or occurs at least twice there**. In particular every good seed of PureExponent occurs exactly once in n. This holds irrespective of the number of seeds. The arithmetic restriction leaves simple seed primes and more general successor products possible.

## Verification

[Lean](UnitExponent.lean) checks the real upper bound, loss comparison, small-case constants and a polynomial identity ([axioms](UnitExponent.log)). [Exact controls](check_unit_exponent.py) test the divisor argument for odd primes below 20,000 and prime starting indices below 161, and 633 normalised comparisons on synthetic bases ([output](unit_exponent.log)). These are local controls. The theorem is a written proof.
