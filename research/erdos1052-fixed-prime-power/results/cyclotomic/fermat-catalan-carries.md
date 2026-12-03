# Catalan remainders for Fermat root cuts

Use the [pure-chain cut](fermat-root-mass-leaves.md) with \(E=2^t\) and minimum selected Mersenne exponent \(L\). Write
\[
 P_G=2^S-A,\qquad P_{\mathrm{rest}}=2^D+C,\qquad S+D=E.
\]
Then \(A>0\), \(C>1\), \(A\ll2^{S-L}\), \(C\ll2^{D-L}\), and \(2^S C-2^D A-AC=1\). All constants below are absolute. The stronger bound proved here is
\[
 E\ge \frac{107}{28}L-O(1),\qquad L\le \frac{28}{107}E+O(1).
\]

## Reduction to one quadratic

Put \(X=\max(S,D)\), \(Z=\min(S,D)\), \(\delta=X-Z\), \(\eta=2Z-X\), and \(J=(AC+1)/2^Z\). As in the preceding proof \(J\ll2^{X-2L}\), \(X\ge2L-O(1)\), and the cases \(\delta=0\) or \(\eta\le0\) already give \(E\ge4L-O(1)\). We may also assume \(E<107L/28\), since otherwise there is nothing to prove. In particular \(\delta=2X-E\ge(4-107/28)L-O(1)\). The bounded range of \(L\) can be absorbed in \(O(1)\), so below take \(\delta\ge2\).

For \(S>D\) put \(K=(JC-1)/2^\delta\) and \(\varepsilon=1\). For \(D>S\) put \(K=(JA+1)/2^\delta\) and \(\varepsilon=-1\). These are positive integers with \(K\ll2^{2Z-3L}\), giving \(Z\ge3L/2-O(1)\). Put \(q=2^\delta\). The squared carry identities from the [preceding proof](fermat-root-mass-leaves.md) give the single exact equation
\[
 q^2K^2+\varepsilon(2q-J^2)K+1=2^\eta J^3. \tag{1}
\]
In particular \(J,K\) are odd.

## Cases in which the right-hand power is short

If \(\eta<2\delta\), then \(2^\eta\) divides \(W=1+\varepsilon(2q-J^2)K\). This integer is nonzero, since otherwise the two remaining terms of (1) would have unequal 2-valuations. The size estimate \(W=O(2^{E-3L})\) uses \(E<4L\) and \(E\ge7L/2-O(1)\). Thus \(2X-Z\ge3L-O(1)\).

In this case \(2^{\min(\eta,\delta+1)}\) also divides \(1-\varepsilon J^2K\). Its only possible zero is \(\varepsilon=1\), \(J=K=1\), and then (1) would make \(q(q+2)\) a power of 2, impossible for \(q\ge4\). The size bound \(O(2^{2E-7L})\) gives \(\min(\eta,\delta+1)\le2E-7L+O(1)\). When the minimum is \(\eta\), this implies \(X\ge7L/3-O(1)\), hence \(E\ge23L/6-O(1)\). Otherwise it implies \(X+3Z\ge7L-O(1)\). Combining the latter with \(2X-Z\ge3L-O(1)\) gives \(E\ge27L/7-O(1)\).

Now take \(\eta\ge2\delta\). Define integers
\[
 U=(J^2K-\varepsilon)/q,\qquad T=\varepsilon(2K-U)/q,\qquad
 V=(J^2U-2\varepsilon)/q.
\]
They are integral in that order. Equation (1) modulo \(q\) gives \(U\), its version modulo \(q^2\) gives \(T\), and substituting \(J^2K=qU+\varepsilon\) into the relation for \(T\) gives \(V\). The exact identities are
\[
 K^2+T=2^{\eta-2\delta}J^3,\quad
 J^4K=q^2V+\varepsilon(2q+J^2),\quad
 J^4T=\varepsilon(2q-J^2)V+4 .
\]
We have \(V\ne0\). A zero is impossible for \(\varepsilon=-1\) since \(U>0\), and for \(\varepsilon=1\) it would force \(J=1,U=2,K=2q+1,T=4\), making the odd integer \(K^2+4>1\) a power of 2. Using \(J^2/q\ll2^{E-4L}\), the size bound on \(qV\) gives \(\delta\le3E-11L+O(1)\), or \(2X+4Z\ge11L-O(1)\).

Multiply the first identity by \(J^8\) and substitute the other two. Modulo \(2^{\min(\delta,\eta-2\delta)}\), the result is \(J^4(5-\varepsilon J^2V)\equiv0\). The parenthesized integer is nonzero. Its only possible zero has \(\varepsilon=1,J=1,V=5\), since \(V>0\) for the other orientation. That gives \(K=5q^2+2q+1\), \(T=10q-1\). The number \(K^2+T=q(25q^3+20q^2+14q+14)\) is not a power of 2, since the second factor is \(2\bmod4\) and exceeds 2. Its size, \(O(1+2^{4E-15L})\), therefore yields \(\min(\delta,\eta-2\delta)\le4E-15L+O(1)\).

If \(2\delta\le\eta<3\delta\), this is \(X\ge15L/7-O(1)\). Combining with \(2X+4Z\ge11L-O(1)\) gives \(E\ge107L/28-O(1)\). If \(\eta\ge3\delta\), it instead gives \(3X+5Z\ge15L-O(1)\). In the subcase \(\eta<4\delta\) we also have \(6Z<5X\), so \(E\ge165L/43-O(1)\).

## The fourth Catalan remainder

It remains to consider \(\eta\ge4\delta\). Set \(B=\varepsilon J^2K\) and \(x=q/J^2\), interpreted modulo powers of 2 since \(J\) is odd. Equation (1) becomes \(B\equiv(1+xB)^2\pmod{2^\eta}\). Because \(x\) is divisible by \(q\) in the 2-adic integers, substituting the right side increases the precision by one power of \(q\). The unique solution modulo \(q^n\) is the corresponding truncation of the formal solution. Its successive coefficients are the Catalan numbers \(1,2,5,14,42,\ldots\). In particular
\[
 q^4\mid \varepsilon KJ^8-J^6-2qJ^4-5q^2J^2-14q^3. \tag{2}
\]
If this integer is nonzero, its size is \(O(2^{2Z-3L+8(X-2L)}+q^3)\), since \(J^2/q\ll2^{E-4L}\). The second term is \(o(q^4)\). It follows that \(4\delta\le 2Z-3L+8(X-2L)+O(1)\), or \(4X+6Z\ge19L-O(1)\), giving \(E\ge23L/6-O(1)\).

If the integer in (2) is zero, positivity gives \(\varepsilon=1\) and \(B=1+2x+5x^2+14x^3\) as an exact rational equality. Substituting into \((1+xB)^2-B\) gives first nonzero coefficient \(42x^4\) and higher integral coefficients. Since \(\delta\ge2\), its valuation is exactly \(4\delta+1\). By (1) this is \(\eta\). Hence \(6Z=5X+1\), and \(3X+5Z\ge15L-O(1)\) again gives \(E\ge165L/43-O(1)\). These cases prove the announced constant.

## Higher coefficient comparisons

For any fixed \(n\ge1\) and \(\eta\ge n\delta\), the same contraction yields
\[
 q^n\mid R_n,\qquad
 R_n=\varepsilon KJ^{2n}
       -\sum_{j=0}^{n-1} C_{j+1}q^jJ^{2(n-1-j)},\qquad
 C_j=\frac1{j+1}\binom{2j}{j}.
\]
On a family with \(E/L\) bounded strictly below 4, we have \(J^2/q\to0\) and \(\delta\to\infty\). If \(R_n\ne0\), its size forces
\[
 nX+(n+2)Z\ge (4n+3)L-O_n(1).
\]
If \(R_n=0\), then \(\varepsilon=1\) and substitution of the exact truncated series in the quadratic gives first nonzero term \(C_{n+1}x^n\). Once \(\delta>v_2(C_{n+1})\), this gives the exact boundary relation \(\eta=n\delta+v_2(C_{n+1})\). Thus at any fixed order a vanishing remainder is an explicit relation on the two spans. Larger values of \(n\) require correspondingly longer right-hand dyadic precision and do not by themselves cover the short-power cases.

## Two large pure leaves cannot both exceed one quarter

For any pure uncharged chain with Mersenne exponent \(k\), apply the single-root cut with \(L=k\). If \(k-E/4\) exceeds a sufficiently large absolute constant, the previous reduction rules out the equal and imbalanced exponents, so its root's dyadic span \(S\) is at least \(3k/2-O(1)\). If two disjoint pure chains had such leaves, select both of them with \(L\) the smaller exponent. Their total \(S\) would be at least \(3L-O(1)\), while the complement bound still gives \(D\ge L-O(1)\). This contradicts \(E<4L-O(1)\). Equivalently, the second largest Mersenne leaf exponent among pure uncharged rooted chains is at most \(E/4+O(1)\).

## The limiting additive boundary is excluded

There is no sequence of cuts with \(L\to\infty\) and \(E=107L/28+O(1)\). The only case that can approach this constant is \(2\delta\le\eta<3\delta\). Equality to bounded error in the inequalities for this case would give
\[
 X=15L/7+O(1),\quad Z=47L/28+O(1),\quad
 \delta=13L/28+O(1),\quad h=\eta-2\delta=2L/7+O(1).
\]
The bound on \(qV\) now gives \(V=O(1)\), and \(V\ne0\). Multiplying \(K^2+T=2^hJ^3\) by \(J^8\) as above, and using \(J^2\ll q\), gives
\[
 2^h J^{11}=q^4V^2+O(q^3).
\]
Pass to a subsequence on which \(V\) and the remainder \(\kappa\) of \(4\delta-h\) modulo 11 are fixed. Put \(u=(4\delta-h-\kappa)/11=L/7+O(1)\). It follows that
\[
 \left|\frac{J}{2^u}-(2^\kappa V^2)^{1/11}\right|
 \ll 2^{-\delta}\ll (2^u)^{-13/4}.
\]
The approximation is reduced because \(J\) is odd. If the target is irrational, Roth's theorem excludes the unbounded denominators. If the target is rational, the elementary denominator bound forces equality, which is impossible since a rational eleventh root of the integer \(2^\kappa V^2\) is an integer whereas \(J/2^u\) is reduced and nonintegral. Consequently \(E-107L/28\to+\infty\) on every sequence of cuts with \(L\to\infty\). [Roth, *Rational approximations to algebraic numbers*](https://doi.org/10.1112/S0025579300000644)

## The cut bound also allows charge and branching

Fix \(e\). Select any nonempty proper collection of Fermat root components, and let \(L\) be an integer such that every ordinary leaf in the selected components is at least \(2^L-1\). The conclusions \(L\le28E/107+O_e(1)\) and the exclusion of a bounded additive distance from that limit still hold. Neither a chain shape nor neutrality is required.

To see this, orient each selected leaf's path upward toward its root. The paths cover the selected forest. Along a path from \(p\), the reciprocal sum is at most \(2/(p-1)\) by the geometric growth of the prime minus one. The total number of charged leaves is at most \(e\). The other leaves are Mersenne primes with distinct exponents at least \(L\). Allowing repeated counting at mergers therefore gives gain \(1+O_e(2^{-L})\). Let \(J_0\) be the total 3-charge of the selected components, \(Q=3^{J_0}\), and \(S\) their sum of shift 2-valuations. Ordinary cancellation gives the selected gain \(Q2^S/P_G\). Normalize by writing
\[
 P_G/Q=2^S-A,\qquad QP_{\mathrm{rest}}=2^D+C,\qquad D=E-S.
\]
The product of these two normalized expressions is still \(F_t\). In particular all the same carry identities hold, with \(A\in Q^{-1}\mathbb Z\), \(C\) an odd integer, \(A=O_e(2^{S-L})\), and \(C=O_e(2^{D-L})\). The complement contains a Fermat seed prime, so at large \(L\) the gain estimate gives \(D\ge t+2\). The positive gap \(C\) cannot be 1. In that case any complementary seed prime would divide \(2^D+1\), forcing \(D\equiv E\pmod{2E}\) by its order \(2E\) for 2, whereas \(0<D<E\). As \(C\ge1\), the same estimate gives \(D\ge L-O_e(1)\). Also \(S\ge L-O_e(1)\) from any selected leaf shift \(p+1=2^b3^j\) with \(j\le e\).

In the carry computations, replace integer divisibility by divisibility in \(\mathbb Z[1/3]\). All quantities used at the fixed fourth comparison have denominators bounded solely in terms of \(e\). More precisely \(J\in Q^{-1}\mathbb Z\), \(K\in Q^{-2}\mathbb Z\), \(U,T\in Q^{-4}\mathbb Z\), and \(V\in Q^{-6}\mathbb Z\). Dividing by a power of 2 does not enlarge these denominators, because the corresponding numerator is divisible by that power. A nonzero quantity divisible by \(2^j\) in this ring has absolute value at least \(2^j/Q^{O(1)}\) when its denominator is so bounded. This changes every size comparison by only \(O_e(1)\). The positivity and nonvanishing steps require the following checks.

- The expression \(JC-1\) cannot vanish. In the orientation \(S>D\), \(JC=1\) together with \(A+J=2^\delta C\) and \(AC+1=2^Z J\) would give \(2^\delta C^3=2^Z\), impossible since \(C\) is odd and greater than 1. When \(\eta>0\), if \(JC-1\) were negative, it would have absolute value less than 1 despite being divisible by \(2^\delta\) with denominator at most \(Q\). This is impossible for large \(\delta\). The \(D>S\) orientation has \(JA+1>0\) directly. Hence \(K>0\) in both orientations in the range of interest.
- In the short case, \(W=0\) still contradicts its two unequal valuations in (1). If \(1-\varepsilon J^2K=0\), then \(\varepsilon=1\) and \(J^2K=1\). The bounded odd denominators make \(J\) bounded above and bounded away from zero. Equation (1) would read \(q(q+2J^2)=2^\eta J^7\). Its valuation is \(\eta=\delta+1\), while its left side has size at least \(q^2\) and the right side is \(O_e(q)\), impossible for large \(q\).
- If \(V=0\), the identities for \(J^4K\) and \(J^4T\) force \(\varepsilon=1\) by positivity and give \((2q+J^2)^2+4J^4=2^{\eta-2\delta}J^{11}\). Any odd prime dividing the reduced numerator of \(J\) violates this rational identity modulo that prime. The numerator is odd, so it must be 1. Hence \(J\le1\). The left side is a 2-adic unit, so \(\eta-2\delta=0\), and the sizes contradict the identity.
- If \(5-\varepsilon J^2V=0\), the orientation \(\varepsilon=-1\) is excluded because \(U,V>0\) there. Thus \(V=5/J^2\), and both \(J,V\) are bounded above and away from zero by their denominator bounds. In the expanded identity for \(2^{\eta-2\delta}J^{11}\), the constant term vanishes and the coefficient of \(q\) is \(14J^2\). The valuation is then \(\eta-2\delta=\delta+1\), but the leading term \(q^4V^2\) makes the size comparable to \(q^4\), not \(q\). This is impossible for large \(q\).
- The fourth Catalan remainder and its exact boundary when it vanishes use only the 2-adic units \(J,K\) and so need no change.

The proof of the additive boundary also transfers. At equality to bounded error \(V\) is bounded and comes from a set of bounded denominator, so it can be fixed on a subsequence. The denominator of \(J\) can be fixed as an odd integer \(b\). Apply Roth's theorem to the rational approximations \(bJ/2^u\) of the fixed target \(b(2^\kappa V^2)^{1/11}\). Their reduced denominators tend to infinity because \(bJ\) is odd, and the same approximation exponent applies. A rational target is again excluded by denominator separation.

If every seed root is selected, the complement is 1 and the normalization is \(Q=2^D\rho_G(1+2^{-E})\). This already bounds \(L\) in terms of \(e\): the positive ratio approaches 1 as \(L\to\infty\), while the fixed finite set of odd integers \(Q\le3^e\) has no value strictly and arbitrarily close above one of its neighboring powers of 2. Thus the same leaf bound applies to each component, including the case of a sole seed root. At most one component can have all leaves above \(2^{E/4+O_e(1)}\), by the same two-component argument using \(S\ge L-O_e(1)\) and the close-case bound \(S\ge3L/2-O_e(1)\).
