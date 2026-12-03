# Large primitive core roots have unbounded ordinary subtrees

Fix the repeated odd prime \(q\) and consider an escaping sequence of even core exponents \(e=2^s m_0\), with \(m_0\) odd. The following primitive core roots have sublinear logarithmic height relative to their packets whenever their ordinary subtrees are bounded in size.

- If \(s\to\infty\), the roots of \(q^{2^s}+1\).
- If \(s\ge1\) and an odd label \(b\) are fixed and primes \(\ell\to\infty\) with \(b\ell\mid m_0\), the roots of \(\Phi_{2^{s+1}b\ell}(q)\).
- If \(s\ge1\) and an odd prime \(r\) are fixed and \(h\to\infty\) with \(r^h\mid m_0\), the roots of \(\Phi_{2^{s+1}r^h}(q)\).

There is no bound on \(q\)-charge. The proof uses the fixed-tree S-unit gcd argument from [the binary Aurifeuillean case](r1-primitive-subtree-irreducibility.md). The needed seed irreducibilities and the final gain contradiction are as follows.

## Fixed height and odd-factor growth

In the escaping-prime case write \(x=q^{2^s}\) and \(H(X)=\Phi_{2b}(X)\), with \(X=x^\ell\). The primitive packet is \(H(x^\ell)/H(x)\). In the prime-power case take \(H(X)=\Phi_{2r}(X)\) and \(X=q^{2^s r^{h-1}}\). This evaluates to the relevant primitive packet. Choose a connected exceptional torus translate through an actual point and write its seed coordinate as \(X=q^{E_0}T_1^u\), \(u>0\). Here \(E_0=2^s\ell_0\) or \(2^s r^{h_0-1}\), respectively, according to the point used as origin. Rational S-unit coordinates imply \(u\) divides the difference of the actual exponent of \(q\) and \(E_0\). Consequently no odd prime divisor of \(u\) divides \(E_0\), except possibly \(r\) in the prime-power case.

For a root \(V\) of the restricted seed polynomial, one has \(V^u=q^{-E_0}\zeta\), where \(\zeta\) is a primitive \(2b\)-th or \(2r\)-th root of unity. Write \(K=\mathbb Q(\zeta)\), which is unramified at 2. Because \(E_0\) is even, a square root of the coefficient would put a square root of \(\zeta\) in \(K\), impossible since a primitive root of twice its order generates a cyclotomic field of twice the degree. The coefficient is a unit at 2, which also excludes the form \(-4z^4\).

If an odd prime \(\lambda\mid u\) does not divide \(E_0\), suppose that \(q^{-E_0}\zeta\) has a \(\lambda\)-th root in \(K\). Adjoin a \(\lambda\)-th root of unity of order divisible by the order of \(\zeta\), and the \(\lambda\)-th roots of unity, so that one can remove the factor \(\zeta\) and obtain the positive real radical \(q^{-E_0/\lambda}\) inside a cyclotomic field. Since \(\gcd(\lambda,E_0)=1\), this would put \(q^{1/\lambda}\) in an abelian extension of \(\mathbb Q\). Its field is real and is not Galois, by Eisenstein and its nonreal conjugates. For the only remaining case \(\lambda=r\mid E_0\), the putative root instead gives an \(r\)-th root of \(\zeta_{2r}\) in \(K=\mathbb Q(\zeta_{2r})\), contradicting the degree of the primitive \(2r^2\)-th root. Capelli's criterion then gives relative degree \(u\) over \(K\), and \(V^u\) generates \(K\). The restricted seed polynomial is therefore irreducible over \(\mathbb Q\). [Capelli's irreducibility theorems](https://doi.org/10.4153/CMB-1964-042-9)

## Escaping two-adic height

Here the seed coordinate is \(X=q^{2^s}\) and the polynomial is \(X+1\). On an exceptional translate use \(X=q^{2^{s_0}}T_1^u\). Write \(u=2^a u_0\) with \(u_0\) odd. Since \(u\mid2^s-2^{s_0}\) at actual points with \(s>s_0\), \(a\le s_0\). For a reciprocal root \(V\) of the restricted polynomial,

\[
 V^{u_0}=q^{2^{s_0-a}}\zeta,
\]

where \(\zeta\) is a primitive \(2^{a+1}\)-th root. This generates \(K=\mathbb Q(\zeta)\) of degree \(2^a\). The normalized valuation at a prime of \(K\) over \(q\) is \(2^{s_0-a}\) because \(K\) is unramified at the odd prime \(q\). The valuation of \(V\) has reduced denominator \(u_0\), forcing relative degree \(u_0\) over \(K\). Thus the restricted binomial has full degree \(u\) and is irreducible.

## Common-factor contradiction

All primitive ordinary roots of the indicated packets have order tending to infinity and hence themselves tend to infinity. In the fixed-label case, strip the fixed seed factor \(H(x)\); the remaining roots have exact primitive order by the same cyclotomic argument as [on the binary side](primitive-seed-binomial-irreducibility.md). In the prime-power case, strip the possible single factor \(r\) by lifting at \(r\). In the Fermat case, strip the factor 2. Write the constant stripped factor as \(C\ge1\).

If a restricted seed polynomial shares a factor with the restricted root-tree polynomial, irreducibility forces the whole seed polynomial into it. Clearing the quotient's fixed coefficients and evaluating at rational S-units shows that all growing primitive seed primes divide the root value, because they eventually avoid the fixed denominators. That value is prime, so the entire stripped packet is the root prime \(p\).

Write \(q^{N}\) for the leading seed term, so \(p\sim q^N/C\). Expand the equality between the subtree polynomial and the stripped seed as a finite unit equation. A minimal zero-sum subblock containing \(-q^N/C\) must contain a root monomial term, because the other seed terms are smaller. The unit equation theorem fixes its ratio to the leading seed term. As in the binary argument, that monomial can omit only shift variables having bounded fixed values. Therefore the exact ratio \(2^{B_e}q^{J_e}/q^N\) is fixed on a subsequence, where \(B_e,J_e\) are the total subtree dyadic valuation and charge. The ratio's two-adic valuation fixes \(B_e=B\ge1\), while its \(q\)-valuation fixes \(J_e-N=J\), which may be negative. [Evertse, Schlickewei and Schmidt, finiteness of nondegenerate unit equations](https://annals.math.princeton.edu/2002/155-3/p04)

The limiting gain of the fixed downward-closed vertices of the bounded subtree therefore equals \(C2^Bq^J\). A nonempty fixed set leaves a nontrivial ordinary denominator in lowest terms, which is impossible on this right side. Hence the limit is 1. This is again impossible because the right side has two-adic valuation \(B+v_2(C)>0\). Thus the restricted polynomials stay coprime on any escaping exceptional translate. Successive applications of the S-unit gcd estimate, clearing Laurent monomials at each step, give the claimed sublinear logarithmic height. [Levin and Wang, Theorem 1.12(a)](https://arxiv.org/abs/1903.03876)
