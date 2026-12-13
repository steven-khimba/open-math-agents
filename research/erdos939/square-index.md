# Large height forced by an odd square and an odd fourth power

Consider any primitive 4-full solution a+b=c whose odd terms are a fourth power x⁴ and a square C², with the odd part of the even term a fourth power. No restriction is placed on the number or size of the prime divisors of C. By primitivity x, C and the even term are pairwise coprime. Since C² is 4-full, C is powerful, meaning each prime dividing C occurs at least twice.

**Claim.** Only the following cases can remain, with y even and positive.

| Equation | Necessary height |
|---|---:|
| C² = x⁴ − 2y⁴ | c > 10^137119 |
| C² = x⁴ + 8y⁴ | c > 10^274177 |

In particular the bound covers the case of one exceptional odd prime of valuation 2 modulo 4 in an odd term. It neither proves existence nor excludes all heights. It uses no abc estimate.

## Reduction to two fixed curves

The two odd squares cannot sum to the even term, since their sum is 2 modulo 8. Write the even term as 2ᵉy⁴ with 0 ≤ e ≤ 3. Then y is even and C²=x⁴+d y⁴ with d=±2ᵉ. The point

    P = (x²/y², xC/y³) on E_d : Y² = X³ + dX

has nonintegral abscissa in lowest terms, so is nontorsion by Nagell–Lutz.

Here are the rank calculations by the classical 2-isogeny descent (see Silverman and Tate, [Rational Points on Elliptic Curves](https://link.springer.com/book/10.1007/978-3-319-18588-0), on descent). Write A(d) for the group of square classes of nonzero abscissae, including 1 for the identity and the class of d for (0,0). The rank r satisfies

    2^(r+2) = |A(d)| |A(−4d)|.

Each class is represented by a signed squarefree divisor of d. For positive d all classes are positive. Multiplying d by a fourth power preserves A(d) by scaling. Consequently |A(1)|=1, |A(−1)|≤2, |A(4)|≤2, |A(−4)|≤4. This gives rank zero at ±1 and ±4. Also |A(2)|≤2 and A(−8) has at most two classes. Indeed it contains −2 and cannot contain −1, since that would require w²=−a⁴+8b⁴ for coprime a,b. Odd a fails modulo 8 and even a fails modulo 16. Thus 2 and −8 give rank zero. For −2 and 8 the respective bounds 4 and 2 give rank at most one.

On both remaining curves rational torsion consists only of infinity and (0,0). The good reductions at 3 and 7 have 4 and 8 points respectively by pairing X and −X. Prime-to-characteristic torsion injects under reduction, so the torsion order divides 4. There is only one rational point of order two, and a point doubling to it would have X²=d, impossible. The following points G therefore give rank one.

| d | G | X(2G) |
|---|---|---|
| −2 | (−1,1) | 9/4 |
| 8 | (1,3) | 49/36 |

## The subgroup at 2

Let H be the subgroup consisting of infinity and points with negative 2-adic valuation of X. It is the formal group at infinity on this integral model. It is torsion-free, contains 2G and has rank one, so is infinite cyclic. We show that 2G generates H.

For X=A/B in lowest terms with B positive, put M=max(|A|,B), h=log M. For nonidentity points in H, A is odd and B is an even square, hence B≥4. Duplication gives

    X(2P) = (A²−dB²)² / (4AB(A²+dB²)).

The numerator is odd, and no odd prime can divide both numerator and denominator by coprimality and the support of d. The larger absolute value is at most 81 M⁴ and at least M⁴/2. For d=−2 the numerator suffices for the lower bound. For d=8 the numerator suffices when B≥|A| or B≤|A|/8, and otherwise the denominator suffices.

The [quadratic height](https://mathworld.wolfram.com/CanonicalHeight.html) λ(P)=lim 4^(−j) h(2ʲP) is twice the usual canonical height. The geometric series of duplication errors gives

    h(P) − log(2)/3 ≤ λ(P) ≤ h(P) + log(81)/3.

If 2G=mQ for a generator Q of H, then m²(log 4−log(2)/3) ≤ log 49+log(81)/3, so |m|<3. Doubling a point in H increases the 2-adic valuation of the reduced denominator of X by exactly two, by the same formula. As X(2G) has denominator of valuation two, m cannot be even. This proves generation.

Consequently up to sign P=nG with positive even n. Here the formal parameter −X/Y is −xy/C, of valuation v₂(y), which is the valuation of the square root of the reduced X-denominator. In fact v₂(n)=v₂(y), since an odd multiple preserves formal depth and doubling increases it by one. Only the evenness of n is needed in the calculation.

## How a prime forces a larger index

Take an even divisor b of n with n/b odd, and an odd prime q for which

    v_q(X(bG))=0,     v_q(Y(bG))=1.

Then **q divides n/b**. Every odd q is a prime of good reduction. Indeed bG reduces to a nonidentity point of order two with nonzero abscissa. Its odd multiple P has the same reduction, so q divides C and is coprime to xy. Since C is powerful, v_q(Y(P))≥2. For either point R the duplication formula has unit numerator because X(R)²≡−d modulo q. Thus the formal depth of 2R at q is exactly v_q(Y(R)), by depth meaning −v_q(X(2R))/2. In particular 2bG has depth one and 2P has depth at least two. Multiplication by an integer coprime to q preserves depth, since the formal parameter is sent to that integer times the parameter plus terms of degree at least two with integral coefficients. This proves the assertion.

## Exact checks

Run python3 square_index.py with assertions enabled. The script uses rational point additions and recursive Lucas primality checks. Its output is in square_index.log. Each row starts at b=2^k where k=v₂(n), and multiplies b by the indicated primes in order, preserving the oddness of the remaining quotient.

| k | d=−2 | d=8 |
|---:|---|---|
| 1 | 7, 3137 | 113, 14449 |
| 2 | 257 | 2593 |
| 3 | 2113 | 8582293451372929 |
| 4 | 127 | 107137 |
| 5 | 15359 | 2624513 |
| 6 | 379903 | 270201830074369 |
| 7 | 525313 | 36566172673 |
| 8 | 8191 | 142626817 |

This gives n≥512 for both curves, since larger k already implies these bounds. Finally h(P) ≤ (log c)/2 and λ(P)=(n/8)²λ(8G). For the corresponding lower bound N on n, we obtain

    3 log c ≥ 2(N/8)² log(M(8G)³/2) − 2 log 81.

The script checks the displayed decimal thresholds by integer exponentiation, with no numerical logarithms. This argument leaves all sufficiently large indices untreated.

For an independent arithmetic replay run gp -fq square_index.gp. Check all eight rank lines and both final height lines against square-gp.log. The PARI calculation uses ellmul, isprime, ellrank and exact integer powers. Neither replay constitutes Lean formalisation.

## A restriction valid beyond the height bound

Let k=v₂(y)≥1. For **every** prime q of C we have

    q ≡ ±1 modulo 2^(k+2) when d=−2,
    q ≡  1 modulo 2^(k+2) when d=8.

In particular the bound on k from any given prime divisor is independent of its exponent. The proof does not need powerfulness of C once the representation by nG is established.

Work in the good reduction at the odd prime q. The point P has nonzero abscissa and order two, since q divides C but not xy. Hence all of E[2] is rational over the residue field, the other nonzero points having abscissae 0 and −X(P). Choose the sign of G so P=nG. Then R=(n/2ᵏ)G reduces to a point of exact order 2^(k+1), with 2ᵏR=P in the reduction.

If q is 3 modulo 4, the group has q+1 points. The subgroup generated by R and the point (0,0) has size 2^(k+2), since the cyclic group generated by R has unique nonzero point of order two P. Thus q is −1 modulo 2^(k+2). In particular q is 7 modulo 8, impossible for d=8 since X(P)²=−8 would make −2 a square.

If q is 1 modulo 4, take a square root i of −1 over the residue field. The automorphism J(X,Y)=(−X,iY) is defined over that field and satisfies J²=−1 as a group endomorphism. The points R and JR form a basis of E[2^(k+1)] since multiplication by 2ᵏ gives the distinct nonzero 2-torsion points P and JP. These form a basis of E[2], so the matrix of the original pair in any basis has odd determinant and is invertible modulo 2^(k+1). Let M=2^(k+1) and lift the basis by taking a half S of R over the algebraic closure, together with JS. These form a basis of E[2M]. The arithmetic q-power Frobenius fixes R and JR, so its matrix on this lifted basis has the form I+MB modulo 2M. It commutes with J. Consequently B modulo 2 commutes with the swap matrix, so its two diagonal entries agree modulo 2. Thus

    det(I+MB) ≡ 1 + M tr(B) ≡ 1 modulo 2M.

By the [Weil pairing](https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/mit18_783_f25_lec23.pdf), the determinant is q modulo 2M. Indeed pairing the two transformed basis points raises their primitive pairing value to the determinant power, and Frobenius raises it to the q-th power. This proves the claimed restriction.

## A single exceptional odd prime of even valuation

If exactly one odd prime p has valuation not divisible by four in abc, and that valuation is even, it cannot occur in E. Otherwise the odd terms are fourth powers and E is a square or twice a square, excluded by [the congruent-number argument](research.md). Thus the odd terms are x⁴ and C² with C=pz² and p dividing z. The even term has fourth-power odd part. All the bounds above apply, and in particular 2^(k+2) divides p−1 or p+1. For d=8 it divides p−1. This conclusion covers every placement of a single exceptional odd prime of even valuation.

For any q ≡ 1 modulo 4 dividing C, the stronger congruence above gives q ≡ 1 modulo 8, so −1 is a fourth power. Since −d ≡ (x/y)⁴, it follows that 2 is a fourth power modulo q in both cases. For d=8, use that cubing is invertible in the quotient by fourth powers.

## Size of the even term

There is also a separate lower bound on y, even if the two odd terms were very close. Run python3 square_denominator.py. For any b dividing n, the square root of the reduced X-denominator of bG divides y. At each prime of this denominator, formal depth cannot decrease on taking an integer multiple, by the integral formal multiplication series. At odd good primes p we can also test whether bG reduces to infinity by finite-field arithmetic, in which case p divides y.

For d=−2 and k=1,2,3 the preceding forcing calculation gives b=14,1028,16904 respectively. For k≥4 use b=16. For d=8 and k=1,2 use b=226,10372, and for k≥3 use b=8. The script combines exact denominators at divisors of b with primes verified by modular multiplication, taking least common multiples to avoid double counting. It gives y≥10¹⁸ for d=−2 and y≥39720347547307224 for d=8.
