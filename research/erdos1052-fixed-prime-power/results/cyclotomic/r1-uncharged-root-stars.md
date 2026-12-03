# Exponentially large binary roots cannot be bounded stars

Fix an odd prime \(q\) and a bound on the binary-side \(q\)-charge. Consider a sequence with \(a=2m\), with \(m\) odd, and with a prime \(\ell\mid m\) tending to infinity. Let \(p>5\) divide \(4^\ell+1\), so \(\operatorname{ord}_p(2)=4\ell\), \(p\equiv1\pmod4\), and the root's shift has two-adic valuation 1. Suppose the ordinary subtree at \(p\) is a star with a bounded number of children. Then

\[
 \log p=o(\ell).
\]

Here a star means that every ordinary child of \(p\) is an ordinary leaf. The conclusion allows the root and its children to supply copies of \(q\). In particular, if the number of roots of an Aurifeuillean factor and their numbers of children stay bounded, then some root must have an ordinary grandchild for all sufficiently large \(\ell\). Indeed, that factor has logarithm \(\ell\log2+O(1)\), so at least one of its roots is exponentially large in \(\ell\).

Pass to a subsequence with a fixed number \(s\ge1\) of children, fixed root charge \(j_0\), and fixed respective child charges \(j_i\). Write

\[
 X_i=q^{j_i}2^{k_i},\quad r_i=X_i-1,\quad
 p=2q^{j_0}\prod_{i=1}^{s}(X_i-1)-1,\quad Z=2^{4\ell}.
\]

The \(r_i\) are distinct ordinary primes, and \(p\mid Z-1\). A root with no ordinary child would be bounded by the fixed charge bound. The estimate \(p\le 2^\ell+1+2^{(\ell+1)/2}\) holds because every \(p>5\) divides at least one of the two Aurifeuillean factors of \(4^\ell+1\). Therefore \(\sum_i k_i\le\ell+O(1)\), using \(X_i-1\ge X_i/2\) and the bounded number of children.

## Exceptional subtori

Apply Levin's S-unit gcd estimate to the coprime polynomials

\[
 P=2q^{j_0}\prod_i(X_i-1)-1,\qquad Z-1.
\]

The logarithmic height of the input is \(O(\ell)\). To obtain a contradiction to \(\log p\ge c\ell\), it suffices to show that on every torus translate containing an escaping subsequence, the two restricted Laurent polynomials have no common nonunit factor. Then repeated application of the estimate on the finitely many exceptional translates strictly decreases dimension until the escaping sequence is excluded. To perform each restriction, parametrize the connected subtorus by monomials, and choose an actual rational point of the subsequence as origin. Rational monomial parameters are S-units, and their heights stay \(O(\ell)\) by the inverse monomial parameterization. Clearing Laurent monomials does not affect the gcd outside \(S=\{2,q,\infty\}\). The ordinary prime \(p\) is outside \(S\), and its contribution to the gcd is at least \(\log p\). [Levin and Wang, Theorem 1.12(a), quoting Levin's S-unit gcd estimate](https://arxiv.org/abs/1903.03876)

The coordinate \(Z\) is nonconstant along an escaping subsequence. On a component of the hypersurface \(Z=1\) in the translated torus, the only way the restriction of \(P\) can vanish identically is if

\[
 \prod_i(X_i-1)=\frac1{2q^{j_0}}
\]

identically there. Each factor must be a Laurent polynomial unit. Since an \(X_i\) restricts to a constant times a monomial, \(X_i-1\) can be a unit only if \(X_i\) is constant on the component. Thus every coordinate is constant there, so the torus has dimension one.

On such a torus, write \(k_i=\alpha_i\ell+\beta_i\) for fixed rational constants. This follows by choosing a monomial coordinate \(T\) and writing \(Z=Z_0T^u\), \(X_i=X_{i,0}T^{a_i}\). For example, \(\alpha_i=4a_i/u\). The slopes satisfy \(\alpha_i\ge0\), \(\sum_i\alpha_i\le1\). On any component of \(Z=1\), the specialized value of \(X_i\) has the form

\[
 x_i=q^{j_i}2^{\beta_i}\zeta_i,\qquad \operatorname{ord}(\zeta_i)\mid4d_i,
\]

where \(d_i\) is the reduced denominator of \(\beta_i\). To see the order claim, \(\zeta_i\) is the \(a_i\)-th power of a root of unity of order dividing \(u\), so its order divides the reduced denominator of \(a_i/u=\alpha_i/4\). The reduced denominators of \(\alpha_i,\beta_i\) agree whenever \(\ell\) is coprime to the denominator of \(\alpha_i\), by the integral affine relation for \(k_i\). This holds on an escaping prime sequence after finitely many exceptions.

The values \(x_i\) are integral at every prime above \(q\), so the constant identity is immediately impossible if \(j_0>0\). Assume \(j_0=0\). Then every \(x_i-1\) is integral and a unit away from 2, since their product is \(1/2\). If any slope is zero, the corresponding fixed value \(x_i=X_{i,0}\) has \(x_i-1=r_i\) an odd prime. This contradicts that unit condition. All slopes are therefore positive.

## The obstruction at a torsion fiber

For \(\beta_i\ne0\), write \(\beta_i=a_i'/d_i\) in lowest terms. When \(\beta_i>0\), the factor \(x_i-1\) is a unit at 2 also, hence an algebraic unit. When \(\beta_i<0\), the normalized factor \(q^{j_i}\zeta_i-2^{|\beta_i|}\) is an algebraic unit by multiplying \(x_i-1\) by \(2^{|\beta_i|}\). Take the relative norm to a cyclotomic field \(F\) containing \(\zeta_i\), the \(d_i\)-th roots of unity, and the eighth roots of unity. The degree \(h\) of the extension adjoining \(2^{1/d_i}\) is \(d_i\) or \(d_i/2\). Indeed, this extension is cyclic, with its automorphisms acting by a subgroup of the \(d_i\)-th roots of unity. Thus \(2^{h/d_i}\in F\). If \(d_i/h\ge3\), the real field \(\mathbb Q(2^{1/(d_i/h)})\) would be Galois as a subfield of a cyclotomic field, though Eisenstein shows its real generating radical has nonreal conjugates.

If \(j_i=0\), a numerator \(|a_i'|\ge2\) makes every complex conjugate of the relative norm have absolute value at least \(2^{|a_i'|h/d_i}-1>1\). Here \(|a_i'|\ge3\) suffices even if \(h=d_i/2\), and \(|a_i'|=2\) forces \(d_i\) odd and \(h=d_i\). This is incompatible with an algebraic unit. Thus a nonzero \(\beta_i\) for an uncharged leaf is \(\pm1/d_i\).

If \(j_i>0\) and \(\beta_i>0\), the same relative norm has every conjugate of magnitude at least \(q^{j_i h}2^{|a_i'|h/d_i}-1>1\). Hence this case is impossible. If \(j_i>0\) and \(\beta_i<0\), the relative norm is, up to sign,

\[
 q^{j_i h}\xi-2^{|a_i'|h/d_i},\qquad \xi=\zeta_i^h.
\]

For \(h=d_i\), all conjugates have magnitude greater than 1 unless \(|q^{j_i d_i}-2^{|a_i'|}|=1\). For odd \(q\), \(q^r+1\) can be a power of 2 only when \(r=1\). Indeed, for even \(r\) it is 2 modulo 8, and for odd \(r>1\) the quotient by \(q+1\) is odd and greater than 1. If \(q^r-1\) is a power of 2 and \(r>1\) is odd, the same statement applies to the geometric quotient by \(q-1\). If \(r>1\) is even, \(q^{r/2}-1\) and \(q^{r/2}+1\) would both be powers of 2 with difference 2, giving \(q^{r/2}=3\). Thus the only possible exponent above 1 is \(q=3,r=2\). Since \(h=d_i\) means \(d_i\) is odd, an exceptional charged negative intercept in this case is integral. Its positive integral slope forces it to be the only child. Then its valuation in the product must be \(-1\), so \(q=3,j_i=1,\beta_i=-1\) is the only possibility from the power comparison. This gives \(k_i=\ell-1\) and \(p=3(2^\ell-1)\), composite.

For \(h=d_i/2\), \(\xi\) has order dividing 8. If it is real, the norm from \(\mathbb Q(\sqrt2)\) has absolute value \(|q^{2j_i h}-2^{|a_i'|}|\), which by the same comparison is greater than 1 except for \(q=3,j_i h=1,|a_i'|=3\). If \(\xi\) is imaginary or a primitive eighth root, every conjugate has imaginary part of magnitude at least \(q^{j_i h}/\sqrt2>1\). The real exception would give \(\beta_i=-3/2\). A compensating positive two-adic valuation can only come from a zero intercept, whose positive slope would be an integer. Together with the slope of the negative intercept, this exceeds the slope budget. Thus no charged leaf has a negative intercept in a common component.

For each place above 2 the sum of negative intercepts is at most \(-1\), because they contribute exactly their intercepts to the product valuation while the remaining factors have nonnegative valuations. The positive slope of any negative intercept is at least \(1/d_i\). The slope budget therefore forces equality throughout, and all children must have \(\alpha_i=1/d_i\), \(\beta_i=-1/d_i\). In particular every child is uncharged and \(k_i=(\ell-1)/d_i\). Its ordinary prime \(2^{k_i}-1\) requires \(k_i\) to be prime. If there are two or more children, the distinct growing primes \(k_i\) all divide \(\ell-1\), so their product divides \(\ell-1\), but that product grows at least quadratically in \(\ell\). If there is precisely one child, its slope is 1, so \(k_1=\ell-1>2\) is even. Both possibilities contradict the prime leaf exponents. This rules out every common component and completes the gcd argument.

## Fixed uncharged unary arms

The same conclusion holds when the only ordinary fork is at the seed root, its number of children is bounded, and each child is the top of an uncharged unary path down to an uncharged leaf. Allow these paths any fixed bounded lengths and any fixed bound on the two-adic valuations of their nonleaf shifts. The seed root may still have charge. After passing to a subsequence, each path has a fixed list of nonleaf multipliers. With \(X_i=2^{k_i}\) from the leaf, its top ordinary child has the form

\[
 r_i=2^{B_i}X_i-C_i,
\]

where \(C_i\) is positive and odd, and \(C_i=1\) precisely when the path has no edge. This follows by composing \(x\mapsto2^b x-1\). The root polynomial now has factors \(2^{B_i}X_i-C_i\), still forcing all \(X_i\) to be constant on any component where their product is a nonzero constant. The same slope bound holds, because the number of paths and their constants are fixed. A zero slope again gives a fixed odd ordinary child and is impossible in a common component.

At a torsion fiber, write \(\gamma_i=B_i+\beta_i\). If \(\gamma_i\ge0\), the factor's two-adic valuation is nonnegative. If \(\gamma_i<0\), its normalized unit is \(\zeta_i-C_i2^{|\gamma_i|}\). For a nontrivial path \(C_i>1\), every conjugate of its relative norm has absolute value at least \(C_i^h2^{|\gamma_i|h}-1>1\), using the same Kummer extension. This cannot be an algebraic unit. Hence every negative valuation must come from a direct leaf, where \(\gamma_i=\beta_i=-1/d_i\) as above. The slope saturation argument forces every branch to be one of these direct leaves and gives the same contradiction.
