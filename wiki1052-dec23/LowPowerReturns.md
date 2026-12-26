# Complete first returns through whole odd powers for squares and cubes

Let p be an odd prime. Start with p^e, e≤3, and take any nonempty
list of odd prime powers X₁,…,X_s on distinct bases different from p.
Assume

    X₁ | p^e+1,    X_(i+1) | X_i+1,    p | X_s+1.

The final condition needs only a single copy. The complete list is

    3² → 5 → 3,
    7² → 5² → 13 → 7,
    5³ → 3² → 5.

These are divisibility patterns. No existence of a unitary perfect
number containing them is asserted. In [ReturnLayers](ReturnLayers.md)
language every split odd prime p≥11 of exponent two or three has
**zero** copies from its own first returns, at arbitrary depth.
All copies must come from 2 or other split primes, possibly through
whole odd powers. There is no abc input.

## The quadratic calculation

The X_i strictly decrease. Write X_s=kp−1, k even and at least two.
Substitute back via X_i=c_i X_(i+1)−1 where every c_i is even.
Then

    X₁=A(kp−1)−B,      A=∏ c_i,       0≤B≤A−1.

Indeed adjoining one earlier row replaces (A,B) by (cA,cB+1).
Equality B=A−1 holds exactly when every c_i=2, including the empty
product. Suppose X₁ divides F, where F=p²+1 or p²−p+1. Put l=F/X₁.
Since F≡1 modulo p,

    0 < l(A+B)+1 ≡ 0 mod p.

But X₁>A(2p−2), so l(A+B)+1< F/(p−1)+1 ≤ 2p for p≥3.
It follows that l(A+B)=p−1. For F=p²−p+1 this is impossible:
l is odd and A+B is odd (reduce X₁ modulo two).

For F=p²+1 we get lAk=p+1. Subtraction gives
l(A(k−1)−B)=2. As l is even this forces l=k=2 and B=A−1.
Consequently p=2^(s+1)−1 and the interior powers in reverse order
are exactly

    1+2^j(p−1),       1≤j≤s.

## Why the Mersenne list stops

Write m=s+1. Primality of p forces m prime. If m≥21 and p is
not 1 modulo 11, then 2 has order ten modulo 11 and there are
at least two j in [1,m−1] with 2^j(p−1)≡−1 modulo 11.
This would repeat the prime base 11. Otherwise 10 divides m−1.
Put t=2^((m−1)/5). At j=m−2 the required power is

    (t^5)²−t^5+1 = Φ₆(t) Φ₃₀(t).

Both factors exceed one and are coprime. Indeed
(t^15+1)/(t³+1) = ((t^5+1)/(t+1)) Φ₃₀(t) is congruent to
5 modulo Φ₆(t) since t³≡−1. Also Φ₆(t) is never divisible
by 5. This excludes every m≥21.

For m=5,7,11,13,17,19 respectively the indices 4,1,2,5,1,2
give composite numbers with at least two distinct prime factors
as checked in the [replay](check_low_power_returns.py). The
remaining m=2,3 give the first two displayed paths.

## The cubic case

An odd prime power dividing p³+1 divides p+1 or p²−p+1 unless
its base is 3, since the gcd of these factors divides 3. The first
factor is too small as X₁≥2p−1. The second was excluded above.
At 3, if p≡−1 modulo 3 then ν₃(p³+1)=ν₃(p+1)+1, while otherwise
3 does not divide the output. Thus X₁≤3(p+1)/2. The inequality
2p−1≤3(p+1)/2 forces p≤5, leaving p=5 and X₁=9. This gives
the last path. Exponent one is already excluded by size.

## Closing the local model

Suppose 4|a, the simple odd primes are exactly 3,5,7,13,67,
and a single additional odd prime P has odd exponent, namely three.
Then **some prime r≡1 modulo 4 with e_r≡2 modulo 4 must supply P**.
In fact every supplier of P has this form.

All fixed successors have odd factors only 3,7,17, with 3 and 7
already filled. The binary and even-exponent rows cannot supply
any prime congruent to 3 modulo 4. Thus P≡1 modulo 4 as it needs
a supplier other than itself. The 67 and every repeated base
congruent to 3 modulo 4 must receive their whole powers from P.
Hence the odd part of P³+1 is 3 modulo 4, due solely to the
single 67 among those factors of odd multiplicity. Therefore
P≡5 modulo 8, since ν₂(P³+1)=1.

Now P cannot be 17 or any other fixed successor factor. Nor can
it divide a fourth power plus one, since ν₂(P−1)=2. This rules
out the binary row and shows e_r≡2 modulo 4 by the order of r
at P. If r≡3 modulo 4, its whole power comes from P, contradicting
the cubic calculation (P≠5 since 5 is simple). This proves the claim.

Thus the entire exponent pattern of [LocalModels](LocalModels.md)
with 4|a is impossible in an actual solution, whatever the auxiliary
prime sizes, provided the auxiliary exponents are multiples of four.
All the selected squares there have bases 3 modulo 4. This conclusion
does not use the deliberately oversized final prime in that construction.

[Exact controls](low_power_returns.log) include the finite Mersenne
cases and a separate enumeration of paths for small primes. The
arbitrary-depth deduction is a written proof.

## The required supplier must be independent of the cube

In the preceding setting, even a partial payment P³+1 to a supplier
r of P is impossible. Indeed P≡5 modulo 8 and e_r≡2 modulo 4 imply
ν₂(ord_P(r))=2, so r is a quadratic nonresidue modulo P. By
reciprocity P is a nonresidue modulo r. But P³≡−1 modulo r would
make P a square modulo r, since r≡1 modulo 4. Thus the entire
r-power comes from other sources.

More generally, whenever odd primes p,r satisfy p≡1 modulo 4,
r≡1 modulo 4, e_p odd and ν₂(e_r)=ν₂(p−1)−1, they cannot supply
each other, even with arbitrary splitting. Indeed r^e_r≡−1 mod p
makes r a nonresidue there, whereas p^e_p≡−1 mod r makes p a
residue there. This complements [DirectReturns](DirectReturns.md)
in the case where both primes are 1 modulo four.
