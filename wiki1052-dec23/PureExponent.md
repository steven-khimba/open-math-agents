# A squarefree Mersenne successor forces a prime or unit exponent

**Theorem.** Let p>1 be an integer with p≡1 mod 8 and let e≥1. Suppose the odd part of p^e+1 is a product of distinct Mersenne primes. Then e=1 or e is prime. Primality of p is unnecessary. The proof uses no abc input, growth assumption, or bound on the number of Mersenne primes.

In the second case write e=l, t=v₂(p−1)−1 and h=v₂(l−1). If t≥3 then

* t and t+h are indices of Mersenne primes, h is even and (l−1)/2^h≡1 mod 4.
* Every prime factor of (p^l+1)/(p+1) has the form 2^j−1 with j≡1 mod ord_l(2). There are at least two such factors, and the least index is t+h.

## Reading the first nonzero bit

The odd part exceeds one since p≡1 mod 8. Every Mersenne prime is 3 mod 4. Therefore e is odd by the nonsquareness of −1 at these primes. For every divisor d of e, (p^d+1)/2 divides (p^e+1)/2 and is 1 mod 4.

For any product Z>1 of a subset of our distinct Mersenne primes, if Z≡1 mod 4 then its number of factors is even and

    v₂(Z−1) = min {j : 2^j−1 divides Z and 2^j−1 is prime}.

Indeed express Z as ∏(1−2^j). The least index is unique. In particular the least index for (p+1)/2 is t. If that least index is ≥3 then the next index exceeds it by at least two since Mersenne prime indices are prime. Hence (Z−1)/2^v₂(Z−1)≡−1 mod 4.

For any odd prime l|e let F_l(x)=(x^l+1)/(x+1). For x≡1 mod 8 we have

    F_l(x)−1 = x(x^(l−1)−1)/(x+1),
    v₂(F_l(x)−1)=v₂(x−1)−1+v₂(l−1).

Here v₂(x^n−1)=v₂(x−1)+v₂(n) follows by factoring off the odd part of n and repeatedly squaring. Thus F_l(p) is 1 mod 4 and its least index is t+h. It is disjoint from (p+1)/2 by squarefreeness. Each prime q in F_l(p) has ord_q(p)=2l, since the order divides 2l, does not divide l and cannot be 2. Hence l divides q−1, proving the stated restriction on j.

For t≥3, both indices are odd primes and h is even. Also (p−1)/2^(t+1)≡−1 mod 4. Writing u=(l−1)/2^h, the quotient (p^(l−1)−1)/(2^h(p−1)) is u mod 4. Indeed the odd geometric sum for u is u mod 4 and every subsequent (p^(u 2^i)+1)/2 is 1 mod 4. So the odd part of F_l(p)−1 is −u mod 4 and the first-bit rule gives u≡1 mod 4.

## Excluding a square

If l² divides e, the two disjoint factors F_l(p) and F_l(p^l) of (p^(l²)+1)/2 would have the same least index, since v₂(p^l−1)=v₂(p−1). This contradicts squarefreeness.

## Excluding two different primes

Suppose l>m are prime divisors of e, with h=v₂(l−1), k=v₂(m−1). Consider

    G = (p^(lm)+1)(p+1) / ((p^l+1)(p^m+1)).

This is an integer because gcd(p^l+1,p^m+1)=p+1 and both divide p^(lm)+1. For the gcd, p is invertible modulo the common divisor and its order divides gcd(2l,2m)=2, so p^l≡p there. The factorisation of (p^(lm)+1)/2 into (p+1)/2, F_l(p), F_m(p), G has pairwise disjoint prime supports. Thus every prime q dividing G has order exactly 2lm for p.

Put a=p^(l−1), b=p^(m−1), c=p^((l−1)(m−1)). The numerator of G−1 is

    pab(p+1)(c−1) + p(a−1)(b−1).

The two valuations are respectively t+2+h+k and 2t+2+h+k. They differ, so division by the denominator of valuation two gives

    v₂(G−1)=t+h+k.

In particular G>1 and is 1 mod 4. Its least index is t+h+k. Applying the order restriction at the least indices of F_l(p) and G gives

    2^(t+h−1) ≡ 2^(t+h+k−1) ≡ 1 mod l.

Therefore l divides 2^k−1. But 0<2^k−1<m<l. This proves the theorem.

## Consequence for #1052

For every unitary perfect n with a=v₂(n) divisible by four, each p|2^a+1 satisfies p≡1 mod 8, since ord_p(2) has dyadic part 2^(1+v₂(a)). If v_p(n) is composite, the odd part of p^v_p(n)+1 must therefore contain either a non-Mersenne prime or a squared prime. Each of the rows singled out in the final section of [BinaryDensity](BinaryDensity.md) has exponent one or prime, with the index and order restrictions above. No asymptotic assumption is needed for the individual implication.

## Counting how many rows must satisfy the theorem

Keep 4|a. Let Y=2^a+1 and let S consist of its s distinct prime factors. Call a seed p in S good if every odd prime factor of p^v_p(n)+1 is a Mersenne prime greater than 3 occurring just once in n. Write g for the number of good seeds. Then

    n / 8^a > 3^(s−g) / (4 · 2^s).                               (1)

Consequently along sequences with s→∞ and log₂(n/8^a)≤ηs for any fixed η<log₂ 3−1,

    g ≥ (1−(1+η)/log₂ 3)s − log₃ 4.

For bounded n/8^a this forces at least (0.36907…−o(1))s good seeds. **No growth condition on v₂(a) beyond 4|a, and no Mersenne count assumption are needed.** All g exponents are 1 or prime. The g values v₂(p−1)−1 are pairwise distinct odd Mersenne prime indices since no simple prime can be supplied twice. The prime counting bound therefore gives v₂(p−1) ≫ g log g for order g seeds as g grows. This strengthens the final consequence of [BinaryDensity](BinaryDensity.md) in this size regime.

**Proof.** Write X_q=q^v_q(n), h_q=oddpart(X_q+1), T for the other odd primes of n, V=∏_{p∈S}X_p/Y and H=∏_{q∈T} h_q. The odd part of the unitary perfect identity is

    ∏_{q odd, q|n} h_q = V ∏_{q∈T} X_q.

Every bad seed consumes at least one prime copy either in V or in some X_q with q in T that is not a simple Mersenne prime greater than 3. Indeed all copies with base in S on the left must come from V on the right. Counting with multiplicity permits different seeds to use different copies of the same prime. Write U for the exceptional q in T. Then

    s−g ≤ Ω(V) + Σ_{q∈U} v_q(n).

If q≥5 belongs to U and e=v_q(n), then h_q≥3^e. For e=1 this follows from h_q>1, for even e from (q^e+1)/2≥3^e, and for odd e≥3 from h_q≥q^e/(q+1)≥3^e. The last inequality holds at q=5,e=3 and increases in ratio thereafter. For q=3 we have 4h_q≥3^e for every e. Thus VH≥3^(s−g)/4. All seeds have v₂(X_p+1)=1, so the [exact size identity](ScaleDensity.md) gives n/8^a>VH/2^s, as claimed.

The subsequent [exponent-one argument](UnitExponent.md) also eliminates the single prime exponent. [Seed weights](SeedWeights.md) strengthens (1). Rows with other odd successor factors remain possible.

## Checks

[Lean](PureExponent.lean) checks the mixed polynomial identity, a square exponent identity, oddness after removing a power of two, and the final divisibility contradiction ([axioms](PureExponent.log)). [Integer checks](check_pure_exponent.py) test the valuation formulas on 847 synthetic bases including 24 passing SymPy's primality test, and replay 7,496 incompatible order conditions and 1,880 successor cost checks ([counts](pure_exponent.log)). These are local checks of the written proof.
