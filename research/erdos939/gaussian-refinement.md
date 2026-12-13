# A Gaussian factorisation test for the square case

Use the hypotheses and notation of [the square partition](square-partition.md) with e even. Thus every odd prime has even valuation in abc, all primes in H of valuation 2 modulo 4 are 1 modulo 4, and

    w=2ᵗv,   X=u²+w²,   Y=u²−w²,   E=4u²w²,   e=2t+2,

with t≥2, u,v odd and coprime, u>w. Write A,B,C for the odd-valuation primes in X,Y,uv respectively. For an integer d coprime to p, let [d]ₚ be 0 for a square and 1 for a nonsquare modulo p. Put dₚ=[2]ₚ.

## Forests

**If all primes in H are 5 modulo 8 and the graph is a forest, then 4 divides e.** In fact if e≡2 modulo 4, every connected component meeting A or B contains a cycle.

To prove this, suppose t even. Then S=B, T=A in the crossing table of the square partition. Split B into B₊ and B₋ according as a prime divides u+w or u−w. These two positive odd factors are coprime. Split C into U and V according as the prime divides u or v.

For p in either part of B the opposite factor is 2u modulo p. Thus the number of neighbours in the opposite part of B together with U is odd. Also every vertex of B has an odd number of neighbours in A. Every vertex of A has odd numbers of neighbours in B and C. Every vertex of C touching A or B has at least two neighbours in their union, since both counts are even. Retain A,B and only the vertices of C touching A or B. This induced graph has minimum degree at least two wherever nonempty, proving the assertion. The preceding square partition already forces e even and A∪B nonempty.

## The additional equations

For any set Z of primes use Z* for their product. Set F=B₊*, G=B₋*. The following are necessary.

* F≡U*+2ᵗV* modulo 8, since odd squares are 1 there.
* At p in B₊ require [G]ₚ=[2U*]ₚ, and at p in B₋ require [F]ₚ=[2U*]ₚ.
* At p in U require [F]ₚ=[2ᵗV*]ₚ, and at p in V require [F]ₚ=[U*]ₚ.

For each q in A choose q=a_q²+b_q² with a_q odd and b_q even, and choose a sign ε_q. In the Gaussian integers form

    Z = ∏_{q in A} (a_q + ε_q b_q i).

Some choice gives u+iw equal to Z times a Gaussian square up to sign. Indeed u+iw and u−iw are coprime since their common divisors divide 2u and 2w and the norms are odd. Unique factorisation in the Euclidean ring of Gaussian integers gives one chosen factor above each q of odd valuation and even powers elsewhere. The remaining unit is ±1, since a Gaussian square of odd norm has odd real part and even imaginary part, as does each chosen factor. Consequently the sign disappears in the quadratic character at every p in H.

At each p choose j²=−1 modulo p. For p in A choose the root with Z(j) nonzero, where Z(j) substitutes j for i. The other root gives zero. At other p either root works. Require the following equations.

| Location of p | Character of Z(j) | Extra condition |
|---|---|---|
| A | [2U*]ₚ | [F]ₚ=[U*(1−j)]ₚ |
| B₊ | [U*(1−j)]ₚ | |
| B₋ | [U*(1+j)]ₚ | |
| U | [jF]ₚ | |
| V | [F]ₚ | |

For p in A we have jw=u, since the opposite evaluation of u+iw vanishes. Hence u+iw evaluates to 2u and u+w to u(1−j). For B₊ and B₋ use w=−u and w=u respectively modulo p. For U or V, one of u,w vanishes. All quantities inside the displayed characters are units.

These equations are affine over the field of two elements in the three sets of choices. For distinct p,q the evaluations of a_q±b_q j multiply to q, so changing the factor sign changes its bit by [q]ₚ. Changing the sign of j has the same effect. Their joint dependence is by the sum of the two choice bits. At p=q the chosen nonzero evaluation is always 2a_p. Similarly (1+j)(1−j)=2. The modulo 8 equation is a parity test because all odd products lie in {1,5} modulo 8 and t≥2. Thus testing the constant vector and one change per variable suffices to construct the linear system. The t cases 2, odd ≥3 and even ≥4 exhaust the possibilities.

## Two paths with different outcomes

For H={5,13,29,53,61} the graph is the path 13,5,53,61,29. The forest argument forces t odd. The unique word STCTS gives A={13,29}, B={5,61}, C={53}. At 13, U* is a square because 53≡1. The chosen Gaussian factor above 13 contributes 6 at the nonzero evaluation, using 13=3²+2². The factor above 29 contributes 5±2j for j²=−1 modulo 13. At j=8 these are 8 and 2 modulo 13. Both are nonsquares, as is 6. Thus Z(j) is square, contradicting [2U*]₁₃=1.

This exclusion persists on adjoining arbitrarily many isolated vertices 5 modulo 8. The square partition forces them into C, and they are squares modulo 13. Such primes can be chosen successively congruent to 1 modulo all preceding primes and 5 modulo 8. By contrast the path 5,13,109,101,2389 passes the odd t tests, as it must from u=109,w=8. That identity is not 4-full.

## Verification

Run python3 gaussian_rows.py and python3 gaussian_controls.py. The first checks the equations and the affine evaluation at 969 actual parameter examples. The second enumerates the sign and factor choices by multiplying Gaussian factors and testing ordinary residues. It uses the same initial graph placements. Among all 2002 five-element sets of primes 5 modulo 8 below 230, 473 passed the graph test and 70 passed the additional conditions. The two evaluations agreed on all 1983 choices of graph placement and t case. These 70 sets are unresolved by this test. No bound on the other prime factors of valuation divisible by four was used. This is not a classification of all 4-full triples.
