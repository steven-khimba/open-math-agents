# Composite exponents are impossible for all odd prime bases

**[Uniform test for distinct Mersenne factors](MersenneLift.md).** For every odd prime p and 1<e<2^128, the odd part of p^e+1 can be a product of distinct Mersenne primes only for p=e=3. The [elementary replay](mersenne_lift.log) covers 1,299,291 residue cases. [Local Lean checks](MersenneLift.log).

Let p be an odd prime and e a positive integer. Suppose the odd part of p^e+1 is a product of distinct Mersenne primes, allowing an empty product.

**Then e is one or a prime.** For e>1 we necessarily have p≡3 mod 4 and

    e≡3 mod 4,       v₂(e+1)=v₂(p+1).

There is an actual exception to exponent one since 3³+1=4·7. For p=3 the only possibilities below 2^4096 are 1 and 3, using the separate computation below. No abc assumption is used.

## The odd prime factors of e

For p≡1 mod 4 use [UnitExponent](UnitExponent.md). Otherwise put b=v₂(p+1)≥2. An even e is impossible since the odd part is greater than one and −1 is a nonsquare modulo every Mersenne prime. Suppose l is an odd prime dividing e. More generally take x=p^m with m odd and lm dividing e, including m=1. Put

    F_l(x)=(x^l+1)/(x+1).

This is odd and greater than one, with all its prime factors distinct Mersenne primes. None can divide x+1 by squarefreeness, so the order of x modulo each such prime is 2l. In particular every index j satisfies l | 2^(j−1)−1, hence j is an odd prime. Write k for the least index. We have l+1≤2^(k−1).

Since v₂(x+1)=b, repeated squaring gives

    v₂(F_l(x)−1) = v₂(x^(l−1)−1)−b = v₂(l−1).

If this were at least two, F_l(x) would have an even number of factors, each 3 modulo 4. Expanding their product as ∏(1−2^j) then shows v₂(F_l(x)−1)=k, contradicting l+1≤2^(k−1). Thus l≡3 mod 4, the number of factors is odd and

    v₂(F_l(x)+1)=k.

The polynomial F_l(X)=Σ_{i=0}^{l−1}(−X)^i has odd derivative at every odd argument, since (l−1)/2 is odd. For distinct odd x,y the divided difference is odd by reducing the geometric sums modulo two. Hence

    v₂(F_l(x)−F_l(y))=v₂(x−y).                                  (1)

At y=−1 the polynomial equals l. If k≤b then 2^k divides l+1, impossible. Therefore k>b and (1) gives v₂(l+1)=b.

## Two prime factors cannot coexist

Suppose lm divides e for primes l,m, allowing equality. Both are 3 modulo 4. Apply the preceding result to x=p and x=p^m. The two values of F_l differ with valuation

    v₂(p^m−p)=v₂(p^(m−1)−1)=b+1.

Thus at least one of the two least indices equals b+1, since both exceed b. This forces l+1=2^b. As l=2^b−1 and b+1 are both prime, b itself is prime and b=2. Thus l=3, and interchanging the primes gives m=3.

Now p+1 is four times a product of distinct Mersenne primes. If 3 divides p+1, then 3 also divides F₃(p), impossible. Otherwise each factor is 1 modulo 3, so p≡0 mod 3 and p=3. But 3⁹+1=4·7·19·37 has a non-Mersenne factor. This excludes every composite e.

## A finite bound for the seed case

Suppose b=2, e=l>1 and let d be the bit length of l. Since k is odd and l divides 2^(k−1)−1, it divides one of 2^((k−1)/2)±1. Consequently

    k ≥ 2d−1,        p^l ≡ −p−2 mod 2^(2d+1).                  (2)

The congruence uses p^l+p+2=(p+1)(F_l(p)+1). It is especially restrictive for p=3 or when all the large Mersenne indices in p+1 start late.

For each x in {3,11,−13}, the order of x modulo 2^(j+2) is 2^j for j≥1, by v₂(x^(2^i)−1)=i+2 for i≥1. Starting with exponent one modulo two, lift the unique solution of

    x^u ≡ −x−2 mod 2^(j+2)

one bit at a time. At each step the old exponent and the exponent increased by 2^(j−1) give precisely the two lifts of the old residue. The [exact replay](check_odd_exponent.py) through j=8191 records every odd j for which the least nonnegative u has bit length (j+1)/2. At j=2d−1 every candidate l has to appear, since l<2^j. The [output](odd_exponent.log) is

| x | (j,u) |
|---|---|
| 3 | (3,3), (7,11) |
| 11 | (3,3) |
| −13 | (3,3) |

For p=3, l=11 would give k=v₂((3¹¹+5)/4)=8, impossible. This proves the claimed finite conclusion.

If p≠3 and b=2, then p+1 must contain 3 by reduction modulo 3 as above. Write p+1=12∏(2^i−1) with indices i>2. The case l=3 is excluded by squarefreeness. If every i≥2d−1, including an empty product, then p≡11 or −13 mod 2^(2d+1). The replay excludes this for d≤4096. Thus **some i≤2d−2** for any such exponent below 2^4096.

## Application and limits

For a unitary perfect n let a=v₂(n). A prime p dividing 2^a+1 cannot be 7 mod 8 since the order of 2 would be odd. Hence the b=2 case covers every such prime congruent to 3 mod 4. For p≠3 and e=v_p(n)>1 below 2^4096, if the successor has squarefree Mersenne odd part then it must supply both 3 and a Mersenne prime of index between 3 and 8190. This permits charging distinct suppliers to distinct indices when those latter recipients occur once in n. The congruence test does not exclude arbitrary larger exponents or general successor products.

[Lean](OddExponent.lean) checks local parity, divisibility and exceptional numerical identities ([axioms](OddExponent.log)). The divided-difference argument, exponent classification and application are written proofs. Run python3 check_odd_exponent.py with assertions enabled to reproduce the finite search.

## Counting simple seeds for arbitrary a

Put S={p prime : p divides 2^a+1}, s=|S|. Let c count the seeds with X_p=p^v_p(n) congruent to 3 modulo 8. Define g to count good seeds as in [SeedWeights](SeedWeights.md), including 3 if applicable. Then

    n / 8^a > 3^(s−g) / (4 · 2^(s+c)).                         (3)

At least g−1 good seeds occur to exponent one. Indeed p≡1 mod 4 is covered by UnitExponent. If p≡3 mod 4 then p≡3 mod 8. Its exponent must be odd, since an even exponent has an odd successor factor and −1 cannot be a square modulo a Mersenne prime. Now X_p+1 is four times a product of Mersenne primes greater than 3, so X_p≡0 mod 3 and p=3.

For (3) the proof of [PureExponent's counting inequality](PureExponent.md#counting-how-many-rows-must-satisfy-the-theorem) carries over verbatim until the last size identity. Indeed each bad seed still uses a prime copy from the excess V or a nonseed other than a simple Mersenne prime greater than 3. This gives VH≥3^(s−g)/4. No seed is 7 mod 8, so the exact total binary cost of their successors is s+c. The size identity proves (3).

For even a the order of 2 modulo each seed is divisible by four, so c=0. Thus even when a≡2 mod 4, for bounded n/8^a and growing s, at least (1−log₃ 2−o(1))s seeds are simple and good. For odd a the same calculation gives a positive proportion provided limsup c/s < log₂ 3−1 under that size assumption. This leaves the high-c regime open.
