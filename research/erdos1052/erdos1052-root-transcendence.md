# Transcendence and sparse mismatch at exact two-path roots

Use the [pure prime paths and normalizations](erdos1052-two-path-errors.md). For paired endpoints \(p=p_n\), \(q=q_m\) of two fixed infinite paths, write \(S=S_n\), \(T=T_m\), and
\[
 P=\frac{p}{2^S}\longrightarrow\alpha,\qquad
 Q=\frac{q}{2^T}\longrightarrow\beta .
\]
Endpoint indices need not match and the cumulative offset \(S-T\) need not be bounded. In every sequence of paired endpoints below both indices tend to infinity. The truncations \(P,Q\) lie strictly above their positive limits. The limits are irrational by the [one-path periodicity obstruction](erdos1052-one-terminal-chain.md#infinite-unary-prime-chains-have-irrational-abundance).

These results concern endpoints of the two fixed paths, or positive approximants with the same dyadic normalization and limit conditions. Diagonal convergence of just the initial prefixes of a family of finite forests does not by itself identify their root endpoints with those truncations.

## An exact-root condition forces transcendence

Suppose \(\alpha\beta=N/D\) with positive integers \(N,D\). For any fixed \(0\le\gamma<1\), assume infinitely many endpoint pairs satisfy
\[
 0<\Delta=Dpq-N2^{S+T}\le C\,2^{\gamma\max(S,T)}
 \tag{1}
\]
with a fixed \(C\). Then both \(\alpha\) and \(\beta\) are transcendental.

Indeed
\[
 PQ-\alpha\beta=\frac{\Delta}{D2^{S+T}}
 \ge \beta(P-\alpha),\qquad
 PQ-\alpha\beta\ge\alpha(Q-\beta).
\]
On a subsequence with \(S\le T\), (1) gives
\[
 0<P-\alpha\ll 2^{-S-(1-\gamma)T}\le 2^{-(2-\gamma)S}
\]
up to a fixed multiplicative constant. The numerator \(p\) of \(P\) is odd, so its reduced denominator is genuinely \(2^S\). For an algebraic irrational \(\alpha\), the displayed approximations violate [Ridout's theorem](https://doi.org/10.1112/S0025579300001182), in its form that \(|p/2^S-\alpha|<(2^S)^{-1-\varepsilon}\) has finitely many solutions for each \(\varepsilon>0\). Take any \(0<\varepsilon<1-\gamma\) to absorb the fixed constant. On the other possible subsequence \(T\le S\), the same proof applies to \(\beta\).

The dyadic version can also be read directly from the [\(p\)-adic Subspace Theorem](https://doi.org/10.1007/BF01220404), Theorem 2.1. On the integer pair \((p,2^S)\), take the real linear forms \(X-\alpha Y,Y\), and the forms \(X,Y\) at the prime \(2\). Their product of absolute values over the two places is \(|p-\alpha2^S|\), since \(p\) is odd. The displayed approximation makes this product smaller than a negative power of the height. Finitely many proper rational subspaces would then contain the approximating pairs. On each line the rational quotient \(p/2^S\) is fixed, which cannot approximate \(\alpha\) arbitrarily closely. Finally the rational product ensures that if either limit were algebraic, both would be.

A concrete source of bounded defect is an exact root product
\[
 D_0pq=2^a+1,\qquad a-S-T=c
\]
along infinitely many endpoint pairs, for a fixed positive integer \(D_0\) and a fixed integer \(c\). Taking limits forces \(\alpha\beta=2^c/D_0\), and the difference \(PQ-\alpha\beta\) is exactly \(2^{-S-T}/D_0\). Thus (1) holds with \(\gamma=0\) after clearing the fixed denominator. If the cumulative cost ratio is unbounded on such a sequence, the limit for the shorter denominators is in fact Liouville along an appropriate subsequence, by the same upper error estimate.

## No finite signed dyadic mismatch

Under (1), fix a nonzero algebraic \(\lambda\). There cannot be infinitely many of the endpoint pairs for which \(q-\lambda p\) is a sum of at most \(k\) powers of two with coefficients in a fixed finite set of algebraic numbers, where \(k\) is fixed. The exponents of the powers of two can vary without a bound.

The needed compactness fact is elementary. Suppose a bounded sequence consists of sums of at most \(k\) such terms. Pass to a subsequence with fixed number of nonzero terms, fixed coefficients after sorting by exponent, and each successive exponent difference either fixed or tending to infinity. Combine each block of fixed differences into one fixed coefficient, omitting exact zero blocks. The surviving blocks are separated by gaps tending to infinity. Thus the leading term dominates the others in absolute value, and boundedness bounds its exponent above. Passing to a further subsequence, each surviving integer exponent is fixed or tends to minus infinity. Any such limit of the original sums is algebraic, and is rational when the given coefficients are rational.

Apply this to \((q-\lambda p)/2^{\max(S,T)}\). If \(T-S\) tends to infinity on a subsequence, this quotient tends to \(\beta\); if \(S-T\) tends to infinity, it tends to \(-\lambda\alpha\). Both contradict transcendence. Otherwise pass to a subsequence on which \(S-T=d\) is fixed, and normalize by \(2^T\) instead. The limit would be \(\beta-\lambda2^d\alpha\). If this were algebraic, then \(\alpha\beta=N/D\) would make \(\alpha\) satisfy a nonzero quadratic over the algebraic numbers, again a contradiction.

In particular this rules out \(q-\lambda p=c_1 2^J\) with fixed \(c_1,\lambda\) and arbitrary \(J\). It rules out a fixed bounded odd part of \(q-p\), by restricting to a subsequence with a fixed coefficient. Neither conclusion requires a bound on \(S-T\).

## Aligned multiplier marks

For the two endpoint recurrences,
\[
 p=p_0\,2^S-\sum_{i=1}^{n}2^{S-S_i},\qquad
 q=q_0\,2^T-\sum_{j=1}^{m}2^{T-T_j}.
\]
Thus if the two sets of marked exponents measured back from the roots,
\[
 \{S-S_i:1\le i\le n\},\qquad
 \{T-T_j:1\le j\le m\},
\]
differ in at most \(k\) positions, then \(q-p\) is a signed sum of at most \(k+2\) powers of two. Its coefficients lie in the fixed set \(\{-p_0,q_0,1,-1\}\). The sparse mismatch result shows that the number of differing aligned marks must tend to infinity along any infinite sequence of bounded-defect exact endpoint pairs. This also excludes a common final multiplier block preceded by only a bounded number of unmatched marks in the two paths. The early multiplier words need not agree, and the cumulative costs need not have bounded offset.

More generally, on any fixed-offset subsequence \(S-T=d\) of exact endpoints, the limiting root ratio \(q/p\to2^{-d}\beta/\alpha\) is transcendental. The difference \(\beta-\lambda2^d\alpha\) is transcendental for every fixed nonzero algebraic \(\lambda\). If one instead assumes an algebraic affine relation directly between the limits, the same quadratic argument rules out the exact endpoints, even if the affine relation does not come from sparse marks.
