# A return prime at the bridge cannot be squared or cubed

Use the [normalised odd-index budget](erdos1052-odd-index-normalised-budget.md) and [affine return bridge](erdos1052-affine-return-bridge.md). Fix an odd prime \(\ell\), let \(g=\ell^j\to\infty\), and suppose \(Q\le g^{2-\eta}\) for fixed \(\eta>0\). Consider the affine cases with a return \(I>1\). Here \(I\) is prime, \(D\) is the odd product sent to the low rows by the unique bridge, and \(D\equiv1\pmod g\), \(D>g\). Suppose the bridge base is the return prime itself, so the bridge row is \(I^e\). In particular \(D\mid I^e+1\). This note excludes \(e=2\) in both affine cases, and excludes \(e=3\) except where the affine relation already gives a smaller unitary perfect number. No restriction is imposed on the high outputs of the bridge.

## A polynomial congruence with a small quotient

Fix \(P\in\mathbb Z[X]\) and positive real numbers \(C,\delta\). For all sufficiently large \(g=\ell^j\), if \(T\) is a power of two, \(1\le T\le g^C\), and \(K\) is an integer with
\[
 0<K\le g^{1-\delta},\qquad K\equiv P(T)\pmod g,
\]
then \(K=P(T)\). A fixed multiplicative constant in the bound for \(K\) is immaterial by decreasing \(\delta\).

For bounded \(T\), the claim follows from \(|K-P(T)|<g\). For an unbounded sequence take \(m=\deg P\) and the vector \((1,T,\ldots,T^m,K)\). At \(\infty\) and \(2\) use the coordinate forms. At \(\ell\) use the monomial-coordinate forms and replace the \(K\)-coordinate form by \(P(T)-K\). The forms are independent at every place. The powers of \(T\) cancel between the archimedean and 2-adic absolute values. All monomial coordinates are \(\ell\)-adic units, so the product of values is at most \(K/g\). This is a fixed negative power of the vector height. By the [\(p\)-adic Subspace Theorem](https://www.numdam.org/item/CM_1992__82_3_245_0.pdf#page=24), the vectors lie in finitely many proper rational subspaces. On a subspace with unbounded \(T\), a linear equation for the subspace must have nonzero coefficient at \(K\). Otherwise it would give infinitely many roots of a fixed nonzero polynomial. Thus \(K=R(T)\) with \(R\in\mathbb Q[X]\), \(\deg R\le m\).

If \(P-R\) is nonzero, apply the Subspace Theorem to \((1,T,\ldots,T^m)\), with the coordinate forms at \(\infty,2\). At \(\ell\), replace a coordinate with nonzero coefficient in \(P-R\) by the form \((P-R)(T)\), leaving the other coordinate forms intact. The valuation bound is still \(1/g\), since \((P-R)(T)=P(T)-K\) at the points in question, and the monomial contributions at \(\infty,2\) cancel. Once more a proper subspace of the monomial vectors contains only finitely many \(T\). This contradicts unboundedness and proves \(R=P\). The constant-polynomial case follows from \(|K-P|<g\) directly.

## The bridge exponent

For the negative affine case write \(T=2^{-b'}\), so \(I-1=\gamma T(D-1)\), where \(\gamma\in\{1,\ell\}\). Thus \(I\equiv1-\gamma T\pmod D\) and \(T\ll g^{1-\eta}\). If \(I\) is the bridge base at exponent \(e\), then
\[
 D\mid P_e(T),\qquad P_e(T)=(\gamma T-1)^e+(-1)^e.
\]
For any fixed \(e\) with \(e(1-\eta)<2\), a positive \(P_e(T)\) has quotient \(K=P_e(T)/D\ll g^{e(1-\eta)-1}\). Since \(D\equiv1\pmod g\), we have \(K\equiv P_e(T)\pmod g\). The polynomial gap forces \(K=P_e(T)\), impossible for \(D>1\). In particular this rules out \(e=2\) across the entire subquadratic budget. The only possible zero of \(P_e\) on this parameter range is \(e\) odd and \(\gamma=1,T=2\).

The latter case gives descent even if the actual return row is repeated. Indeed \(b'=-1\) and the low rows have abundance
\[
 A(L)=\frac{2^\kappa I}{(2^\kappa+1)D}.
\]
The high prime \(I=2D-1\) is absent from the low rows. Insert it with exponent one, along with the binary row \(2^\kappa\). The inserted odd abundance factor is \((I+1)/I=2D/I\), so the resulting number is unitary perfect at exponent \(\kappa<a\).

For the positive affine case \(\gamma=\ell\), \(T=2^{b'}<\gamma\), and \(\gamma(D-1)=T(I-1)\). Consequently
\[
 D\mid (T-\gamma)^e+T^e.
\]
For fixed \(e\) the nonzero right side is bounded independently of \(g\). It is nonzero because for odd \(e\) a zero would require \(\gamma=2T\), impossible for odd \(\gamma\), and for even \(e\) both terms are nonnegative. Thus every fixed exponent is excluded in this case. More generally the same divisibility forces \(e\gg_\ell\log g\) on this positive-branch bridge.

## Localising the bridge payment to one cyclotomic factor

In the negative affine case write \(e=2^v n\) with \(n\) odd, and factor
\[
 I^e+1=\prod_{d\mid n}\Phi_{2^{v+1}d}(I).
\]
The initial factor at \(d=1\) is \(I^{2^v}+1\). Its odd part is 1 modulo \(g\) because \(I\equiv1\pmod{2g}\) and \(I\equiv1\pmod4\). Every other factor is odd and 1 modulo \(g\) by evaluating the cyclotomic polynomial at 1: its index is not a prime power. Its high prime factors are all 1 modulo \(g\), so the low part of every factor is also 1 modulo \(g\). These low parts multiply to \(D<g^2\). Two nontrivial ones would each be at least \(g+1\), which is impossible. Thus all of \(D\) is supported on one factor, and in particular divides \(\Phi_{2^{v+1}d}(1-\gamma T)\) at the corresponding index. The same polynomial gap applies to a fixed block of degree \(r\) whenever \(r(1-\eta)<2\), if its evaluation is nonzero (use either sign of the fixed polynomial to make the value positive on a subsequence).

For \(e=3\) there are two blocks. If the low payment lies in the initial block, then \(D\mid I+1\) and hence \(D\mid 2-\gamma T\). Since \(|2-\gamma T|=o(D)\), this forces \(\gamma=1,T=2\), already a descent. If it lies in the other block, then
\[
 D\mid \Phi_6(1-\gamma T)=\gamma^2T^2-\gamma T+1.
\]
This is a positive quadratic and is excluded by the polynomial gap throughout the subquadratic regime. This proves the claimed cubed-bridge result.
