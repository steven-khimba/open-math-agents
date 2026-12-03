# Child products at primitive seed roots

Fix an odd prime \(q\) and a witness with a single repeated odd prime power \(q^e\). An ordinary prime \(p\) has an exact shift
\[
p+1=2^b q^j D,
\]
where \(D\) is the squarefree product of its ordinary children, or 1 if it has no ordinary children. On either side, primes in different ordinary child sets are disjoint by supplier uniqueness.

## Elementary moving-product bound

Suppose \(\operatorname{ord}_p(A)=n\) and \(p+1=A^u B\), where \(A,B>1\) are multiplicatively independent integers. For each integer \(L\ge1\), Dirichlet pigeonholing gives \(1\le k\le L\) and an integer \(z\) with \(|ku-zn|\le n/L\). Set \(h=ku-zn\). The congruence \(A^u\equiv B^{-1}\pmod p\) gives
\[
 p\mid B^k A^h-1\quad(h\ge0),\qquad
 p\mid B^k-A^{-h}\quad(h<0).
\]
Both integers are nonzero. The positive-power difference cannot vanish by multiplicative independence. Consequently
\[
 \log p\le L\log B+\frac{n\log A}{L}
 \le 2\sqrt{n\log A\log B}+\log B
\]
after taking the least integer \(L\) at or above \(\sqrt{n\log A/\log B}\).

On the exponent side use \(A=q\). If \(p\) is primitive with \(4\mid n\), then \(p\equiv1\pmod4\), so \(b=1\) and \(B=2D\). The bases are independent by parity. In particular a root whose size has \(\log p\ge c n\) with fixed \(c>0\) must have \(\log D\ge c' n-O(1)\) with fixed \(c'>0\). If \(D\) is fixed, the individual bound is \(\log p=O(\sqrt n)\).

On the binary side use \(A=2\) and \(B=q^jD\), an odd integer. If \(B=1\), then \(p=2^b-1\) and its order of 2 is exactly \(b\). For growing even \(n\), that would make \(b=n\) even and \(p\) composite. Thus \(B>1\) in the growing primitive blocks, and the same bound applies.

## Total logarithmic mass for bounded child products

For a fixed multiplier \(B\), each of the applicable primitive roots divides both \(A^n-1\) and \(B^n-1\). Indeed \(B\equiv A^{-u}\pmod p\). The roots are distinct in a witness, so their entire product divides this gcd. Bugeaud, Corvaja and Zannier give
\[
 \log \gcd(A^n-1,B^n-1)=o(n)
\]
for fixed multiplicatively independent \(A,B\). The same holds for the sum of the root logarithms over any fixed finite list of multipliers. This product conclusion remains useful when there are unboundedly many primitive roots. [Bugeaud, Corvaja and Zannier, *An upper bound for the G.C.D. of* \(a^n-1\) *and* \(b^n-1\)](https://doi.org/10.1007/s00209-002-0449-z)

For any sequence of unbounded even exponents \(e=2^s m\), select a growing index \(n\) of the form \(2^{s+1}\) or \(2^{s+1}\ell^h\) with an odd prime power \(\ell^h\mid m\). Such a selection through a subsequence is always possible. The primitive ordinary prime divisors of \(\Phi_n(q)\) occur as seed roots in the exponent-side forest. If \(n=2^{s+1}\ell^h\), the cyclotomic factor is the quotient of \(q^{2^s\ell^h}+1\) by \(q^{2^s\ell^{h-1}}+1\). An odd divisor other than \(\ell\) cannot divide the smaller term, by lifting the exponent in the quotient. Its order of \(q\) is therefore exactly \(n\), and the exceptional \(\ell\) can occur at most once. The powers of two cancel since \(s\ge1\). For the index \(2^{s+1}\), simply remove the one factor 2.

The primitive roots consequently have total logarithm
\[
 \varphi(n)\log q+O_q(\log n)\gg_q n,
\]
since \(\varphi(n)/n\ge1/3\). The normalized cyclotomic logarithm is bounded uniformly in \(n\) by the convergent sum of \(|\log(1-q^{-d})|\) over positive integers \(d\). For any fixed numerical child cutoff \(Y\), the child products of roots with every child at most \(Y\) belong to a finite set. Such roots contribute only \(o(n)\) to the displayed logarithm, so asymptotically all the logarithmic mass of these primitive roots lies at roots with an ordinary child exceeding \(Y\). The same bounded-child roots spend only \(o(n)\) units of \(q\)-charge, since each charge is at most \(\log_q(p+1)\).

The same logarithmic-mass conclusion holds on the binary side for fixed \(q,e\) and unbounded \(a\). Choose a growing divisor index \(n=2^{t+1}\) or \(2^{t+1}\ell^h\) of the same form from \(a=2^t m\). The finite exceptional factors contribute at most \(O(\log n)\), and the primitive root product has logarithm \(\varphi(n)\log2+O(\log n)\gg n\). The fixed core exponent bounds \(j\le e\), so a fixed bound on the ordinary children also bounds the odd multipliers \(q^jD\). The (D=1,j=0) case was excluded above.

## Templates with one free binary valuation

The binary-side mass argument also handles classes of rooted trees with one unbounded shift valuation and arbitrary fixed subbranches. Suppose a primitive binary root has a path down to one vertex with shift \(2^b M\), where \(M\) is fixed and odd. Along the path above that vertex, the binary and \(q\)-valuations are fixed, and every other ordinary child of a path vertex has a fixed value. The latter vertices are obtained by iterating equations of the form \(p_i=A_i p_{i+1}-1\) with fixed even \(A_i\).

Expanding along this path gives
\[
 p=2^{B+b}L-C
\]
for fixed nonnegative \(B\) and fixed positive odd integers \(L,C\). Here \(C=1+A_0+A_0A_1+\cdots\) and is at least 3 if the path above the exceptional vertex is nonempty. If \(C=L>1\), the expansion makes \(p\) composite. If both are 1, then \(p=2^{B+b}-1\) and the order of 2 modulo \(p\) is \(B+b\), which cannot be a growing even index for a prime of this form. Hence \(C/L\ne1\) on a growing primitive binary block. Since this is a positive ratio of odd integers, it is multiplicatively independent of 2.

Every distinct root of a fixed template at index \(n\) satisfies \(2^{B+b}\equiv C/L\pmod p\), so their product divides \(\gcd(2^n-1,C^n-L^n)\) outside the fixed primes dividing \(CL\). The rational S-unit gcd bound gives logarithm \(o(n)\) for this product. A finite list of templates retains that bound. For a root with one exceptional ordinary child, this allows the child itself to grow, provided its own ordinary children stay bounded and both \(q\)-charges are bounded. The argument also permits a longer fixed path, but with only one free binary valuation. [Corvaja and Zannier, *A lower bound for the height of a rational function at S-unit points*](https://arxiv.org/abs/math/0311030)

## No childless roots in the first exponent block for the seven residual bases

For \(p\mid q^{2^s}+1\), \(p\) odd and \(s\ge1\), the order is \(2^{s+1}\). If \(p\) has no ordinary children, then \(p+1=2q^j\) and \(q^j\equiv1\pmod{2^s}\). Write \(c=v_2(q^2-1)\). For \(s>c\), this forces \(j\) even and \(v_2(j)\ge s-c+1\), since \(v_2(q^j-1)=c+v_2(j)-1\) for even \(j\). As \(2\equiv q^{-j}\pmod p\), its order divides \(2^c\). Thus \(p\mid2^{2^c}-1\), while \(p\ge2^{s+1}+1\). This is impossible for \(s\ge2^c-1\).

For the remaining \(s\), the relevant gcd is \(\gcd(q^{2^s}+1,2^{2^d}-1)\), with \(d=s+1\) if \(s\le c\) and \(d=c\) otherwise. Every nontrivial exact result for the seven residual bases is listed below. Each nontrivial gcd divides the full exponent seed by odd-multiple inheritance and is \(2\pmod3\). The [even-core marker argument](even-core-heights.md) already excludes such a seed.

| Base \(q\) | Nontrivial gcds as \((s,\gcd)\) |
|---:|---|
| 11 | \((3,17)\) |
| 17 | \((1,5),(4,257),(13,65537)\) |
| 19 | \((2,17)\) |
| 23 | \((1,5),(3,17),(5,257)\) |
| 41 | \((3,17),(7,257)\) |
| 53 | \((1,5),(2,17)\) |
| 257 | \((1,5),(2,17),(5,65537)\) |

Thus every root in the first exponent block must have an ordinary child in a putative witness. The standalone \(\texttt{check\_exponent\_root\_orders.py}\) checks all the small gcds by exact modular exponentiation.

## A bounded-subtree extension for individual roots

For a fixed ordinary subtree shape \(\tau\), define its root polynomial recursively by
\[
 F_\tau(X)=X_{\rm root}\prod_{\tau'\text{ child subtree}}F_{\tau'}(X)-1 .
\]
An actual subtree evaluation is at \(X_v=2^{b_v}q^{j_v}\) with \(b_v\ge1\) for every vertex. These are S-units for the fixed set \(S=\{2,q,\infty\}\). The coordinate \(Z=q^n\) is also an S-unit. If \(p\) is an exponent-side primitive root of order \(n\), then \(p=F_\tau(X)\) and \(p\mid Z-1\). The input heights are \(O_q(n)\) because each subtree vertex is at most \(p\), itself a divisor of \(\Phi_n(q)\).

The multivariable S-unit gcd estimate of Levin applies recursively, including on its exceptional translates of subtori. Here is why the needed coprimality survives the restrictions. Consider any such translate containing an actual S-unit point \(u_0\) from the family, and use that point as its origin. In monomial parameters on the subtorus, choose the first parameter so that the coordinate \(Z\) is \(Z(u_0)T_1^d\). If \(Z\) is constant, the translate contains no sequence with \(n\to\infty\). Otherwise the components of \(Z=1\) are given by the choices of \(T_1\) with \(T_1^d=Z(u_0)^{-1}\). All these choices are 2-adic units at every place above 2. In each component, set the other parameters to 1. This preserves the positive 2-adic valuations of the \(X_v\) at \(u_0\); hence the recursively evaluated root polynomial is a unit at 2, congruent to \(-1\) there. It cannot vanish identically on any component of \(Z=1\). The two restricted Laurent polynomials are coprime. Clearing Laurent monomials does not affect gcd outside \(S\).

Apply the gcd bound first on the ambient torus. On each exceptional translate of proper dimension, the same coprimality argument allows another application in its monomial parameters. The parameter heights are bounded by a fixed multiple of the original heights plus a constant because the parameterization and its inverse are monomial. Inducting on dimension therefore bounds the logarithmic gcd outside \(S\) by \(o(n)\) uniformly on the fixed-shape family. This bounds \(\log p\), since an ordinary primitive root is outside \(S\). There are finitely many rooted shapes with a bounded number of vertices. Thus an exponent-side root with \(\log p\gg n\) must have an unbounded number of ordinary descendants; in particular this applies if there are boundedly many primitive roots in the block and one follows its largest root. This is an individual-root bound, not a sum over unboundedly many varying S-unit tuples. [Levin and Wang, Theorem 1.13(a), giving Levin's multivariable estimate](https://arxiv.org/abs/1903.03876)

The same coprimality proof works for a binary-side bounded subtree whose root itself has positive \(q\)-charge. Use \(Z=2^n\) and the \(q\)-adic place. Every \(X_v\) is integral there and the root's \(X_{\rm root}\) is divisible by \(q\). It also works if a specified ordinary child of the root is a fixed prime \(p_0\), after treating that child as a constant factor and using the \(p_0\)-adic place. For general uncharged binary roots without a fixed child this specialization argument gives no coprimality guarantee.
