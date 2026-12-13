# Descent at the least height

Suppose a primitive positive 4-full solution exists and choose one with the least largest term. Call the even term E. An exceptional prime here means an odd prime with exponent not divisible by four in the product of the three terms.

**Claim. If the two odd terms are fourth powers, then the least solution has all three properties below.**

1. The exponent of 2 in E is exactly four.
2. Some prime congruent to 5 modulo 8 has odd exponent in E.
3. At least two odd primes are exceptional.

## Proof

Write the odd terms as x⁴ > y⁴. Since both are 1 modulo 16, their sum cannot be E. Thus E = x⁴ − y⁴. The half-sum and half-difference of x and y are coprime positive integers of opposite parity. Write m for the odd one, n for the even one. Then x = m+n, y = |m−n| and

    E = 8mnW,       W = m²+n² = (x²+y²)/2.

The three factors m, n and W are pairwise coprime. Every odd prime dividing any one of them occurs in that factor to exponent at least four. If 4 divides n, the identity m² + n² = W is therefore a primitive 4-full solution of strictly smaller height, since W < x² < x⁴. This proves part 1, including the exception to the descent when n is twice an odd number.

Now n = 2h with h odd, so W ≡ 5 modulo 8. Every prime dividing W is 1 modulo 4 since −1 is a square modulo it and W is odd. This proves part 2.

Suppose that only one prime is exceptional. It must occur in W. Hence m and h are odd fourth powers, in particular m = u² and h = v² for coprime positive odd squares u and v. Then

    W = u⁴+4v⁴ = ((u−v)²+v²)((u+v)²+v²).

The two factors are odd and coprime since their difference is 4uv and W is coprime to uv. Both u and v are 1 modulo 4, so the plus factor is 5 modulo 8 and cannot be a fourth power. Thus the minus factor must be a fourth power, say w⁴. This gives

    w⁴ − v² = (u−v)².

Here v is itself a square, since h is a fourth power. Writing v = t² gives w⁴ − t⁴ = (u−v)². A positive square cannot equal a difference of two positive fourth powers, by Fermat's right triangle theorem. Indeed the legs w⁴−t⁴ and 2w²t² would give a right triangle of square area. Thus u=v, so coprimality forces both equal to 1. This gives W=5, impossible for a 4-full W. Part 3 follows.

## Limitation

This restricts a least solution. To apply the descent without a minimality hypothesis one must follow the smaller solution even when its odd terms are no longer fourth powers. No such closure has been proved. A least solution with odd terms that are not both fourth powers still needs a separate argument.

## A restriction without minimality

**If the odd terms are fourth powers and exactly one odd prime p is exceptional, then p ≡ 1 modulo 8, p occurs in W, and the valuation of E at 2 is odd.** In particular a solution with just one exceptional odd prime cannot have that prime congruent to 3 modulo 8. For the latter assertion, such a prime cannot occur in either odd term since p, p² and p³ are all different from ±1 modulo 16 when p ≡ 3 modulo 8.

Use the same m,n,W and put k = v₂(n) ≥ 1.

* If W is a fourth power, write W = z⁴. At least one of m or the odd part of n is a fourth power. If m or n is square, then z⁴ minus a fourth power is a positive square, impossible. Otherwise n = 2ᵏ b⁴ and k is odd. The primitive Pythagorean triple (m,n,z²) has n = 2rs, z² = r²+s² with r,s coprime. Since rs = 2^(k−1)b⁴ is a square, both are squares. This contradicts Fermat's theorem that a sum of two positive fourth powers cannot be a square. Thus p divides W. Its exponent must be odd, since an even exponent would make E a square or twice a square, which the congruent-number argument in research.md excludes.
* Consequently m and the odd part of n are fourth powers. If k is odd, set m = u² and n = 2v². Here v is either a square or twice a square. The same coprime Sophie Germain factors as above show that one factor (u±v)²+v² is a fourth power w⁴. For v square this is already excluded above, including the special case u=v. If v=2t² then (w²−2t²)(w²+2t²) is a square. Both factors are positive and odd, and they are coprime since gcd(w,t)=1. Hence they are squares, giving three squares in arithmetic progression with middle w² and common difference 2t². Writing the extreme squares as R² and S², the triangle with legs S−R and S+R and hypotenuse 2w has area 2t², contradicting noncongruence of 2.
* This leaves k even. Now W ≡ 1 modulo 8. Since W is a fourth power times an odd power of p, we obtain p ≡ 1 modulo 8. Also v₂(E) = k+3 is odd.

These arguments use the classical Fermat results for the sum and difference of fourth powers and the noncongruence of 2. They have not been formalised here.

**In fact p ≡ 1 modulo 16 in the remaining case.** Write m = a⁴ and n = 2ᵏ b⁴, so p divides a⁸+2^(2k)b⁸. Since p ≡ 1 modulo 8, 2 is a quadratic residue modulo p. As k is even, 2^(2k) is therefore an eighth power modulo p. Coprimality now gives an eighth root of −1 modulo p. Its order is 16.

Combining this with the odd-term congruence yields a simple global necessary condition when there is just one exceptional odd prime. It must be ±1 modulo 8. If its exponent is odd, it must be ±1 modulo 16. In a least solution, that prime must occur in an odd term.

## Separating the exceptional primes

In the least-height case with odd fourth powers, let P consist of the exceptional primes in W. Every p in P is 1 modulo 4. Their product with exponents reduced modulo four is 5 modulo 8, since W ≡ 5 modulo 8. For each odd prime q dividing mh, W is a nonzero square modulo q, by W = m²+4h² and gcd(m,h)=1. It follows that

    ∏ (p/q) = 1,

where the product uses the Legendre symbols of exactly those p in P with odd exponent. When P consists of a single prime p, at least one exceptional q must occur in mh by part 3, and (p/q)=1.

Consequently **a least solution with both odd terms fourth powers cannot have its exceptional primes confined to {3,5,7}**. Indeed only 5 could occur in P. But 5 is a nonsquare modulo 3 and modulo 7. The same proof applies to any allowed set consisting of one p ≡ 5 modulo 8 and any number of primes q ≡ 3 modulo 4 with (p/q)=−1. This argument is independent of the rank computations.
