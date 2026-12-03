# Large Aurifeuillean roots have unbounded ordinary subtrees

Fix the repeated odd prime \(q\), and suppose witnesses have \(a=2m\) with \(m\) odd. If \(\ell\mid m\) is prime and tends to infinity, and \(p>5\) divides \(4^\ell+1\), then

\[
 \log p=o(\ell)
\]

along any such sequence on which the number of ordinary vertices in the subtree rooted at \(p\) is bounded. In particular, if the number of prime factors of either Aurifeuillean packet is bounded, at least one of its roots must have an unbounded ordinary subtree along an escaping sequence. This permits arbitrary branching, depths, binary shift valuations, and placements of the \(q\)-charge inside the subtree. No charge bound is required. It is an individual-root result. When the number of primitive roots grows without bound, it does not estimate the sum of their logarithms.

## Irreducibility on a restricted seed coordinate

For odd prime \(\ell\) put \(A=(\ell-1)/2\), \(Y=2^A\), and

\[
 H_\sigma(Y)=2Y^2+2\sigma Y+1,\qquad \sigma\in\{-1,1\}.
\]

The two factors multiply to \(4^\ell+1\). Their difference is a power of 2, so every odd prime divisor belongs to exactly one. A prime divisor other than 5 has order \(4\ell\) for 2, and is therefore at least \(4\ell+1\). To see the order claim, the order divides \(4\ell\), does not divide \(2\ell\), and order 4 would imply that the prime divides 5. For \(\ell>5\), the valuation of 5 in \(4^\ell+1\) is exactly 1 by lifting the exponent. Thus each packet seed is \(H_\sigma(Y)/c\), with \(c=1\) or 5.

Let \(A_0\) be a fixed nonnegative integer and \(u\) a positive integer with \(\gcd(2A_0+1,u)=1\). Then

\[
 H_\sigma(2^{A_0}T^u)
 =2^{2A_0+1}T^{2u}+\sigma 2^{A_0+1}T^u+1
\]

is irreducible over \(\mathbb Q\). Indeed, a root \(V\) of the reciprocal polynomial satisfies

\[
 V^u=2^{A_0}(-\sigma\pm i).
\]

The right side has Gaussian valuation \(2A_0+1\) at \(1+i\), normalized by \(v_{1+i}(1+i)=1\). An extension of that valuation to \(\mathbb Q(i,V)\) therefore gives \(V\) valuation \((2A_0+1)/u\), with denominator \(u\). The ramification index is divisible by \(u\), so the extension degree over \(\mathbb Q(i)\) is at least \(u\), and it is at most \(u\) by the displayed binomial. Also \(V^u\) generates \(\mathbb Q(i)\). This gives degree \(2u\) over \(\mathbb Q\) and proves irreducibility. The polynomial remains irreducible in a rational Laurent polynomial ring with further independent indeterminates.

An elementary consequence for a single free parameter is worth recording. Suppose fixed rational affine formulae for the shift valuations give a prime root value \(P(T)\), with \(T\) taking infinitely many positive integer values, and \(P\) a nonconstant rational polynomial. If \(P(T)\) divides the displayed seed value at those integers, then \(P\) divides the seed polynomial over \(\mathbb Q\). Indeed, clear the fixed denominators in polynomial division to obtain \(D H=P Q+R\), with \(Q,R\) integer polynomials and \(\deg R<\deg P\). Then \(P(T)\) divides \(R(T)\) at those values. For large \(T\), a nonzero \(R(T)\) has magnitude less than \(P(T)\), so \(R\) must vanish identically. Hence irreducibility forces the whole seed polynomial into the root expression. The multivariable argument below replaces integer polynomial division by divisibility in a localized Laurent ring.

## Common factors on exceptional torus translates

For a fixed rooted ordinary tree shape, assign the variable \(X_v=2^{b_v}q^{j_v}\) at each ordinary vertex \(v\), where its shift has those binary and repeated-prime valuations. Define the root polynomial recursively by \(P_v=X_v\prod_{z\text{ child of }v}P_z-1\). Its evaluation at the top vertex is \(p\). Along a bounded-shape sequence, the number of inputs is fixed and their maximum height is \(O(\ell)\), since each shift multiplier is at most \(p+1\) and \(p\le H_\sigma(Y)\). Outside \(S=\{2,q,\infty\}\), the evaluated polynomials \(P\) and \(H_\sigma\) share at least the prime \(p\). Fix the sign along a subsequence.

Apply Levin's gcd estimate for coprime polynomials at S-unit points. The ambient polynomials are coprime since \(H_\sigma\) is a polynomial only in \(Y\), while \(P\) depends only on the ordinary shift variables. To continue on the proper exceptional torus translates, use the following argument on any connected translate containing an escaping sequence, with an actual rational point as origin. This ensures rational monomial coordinates, and their coefficients and any denominators are fixed on that translate. [Levin and Wang, Theorem 1.12(a), quoting Levin's S-unit gcd estimate](https://arxiv.org/abs/1903.03876)

Since \(Y\) is nonconstant, a basis for the character lattice puts its restriction in the form \(Y=2^{A_0}T_1^u\) for some \(u>0\). At actual points, \(T_1\) is a rational S-unit because the inverse parameterization uses integer monomials. The equality \(T_1^u=2^{A-A_0}\) implies \(u\mid A-A_0\). Thus every prime \(\ell\) in the subsequence is congruent to \(2A_0+1\) modulo \(2u\), and an escaping sequence of primes forces \(\gcd(2A_0+1,u)=1\). This is the entire coprimality assumption in the Gaussian irreducibility argument.

The restricted seed polynomial is therefore irreducible over \(\mathbb Q\), even in the Laurent ring of all the parameters. If a common factor appears on the translate, the whole restricted \(H_\sigma\) divides the restricted \(P\) in that ring. Write \(P=H_\sigma K\), and clear the fixed rational coefficients of \(K\) with an integer \(D>0\). Evaluation at the rational S-unit parameters gives \(DK\in\mathbb Z[1/(2q)]\). Hence at every ordinary prime the evaluated seed divides \(Dp\) in the localized sense. All seed primes other than 5 are at least \(4\ell+1\), so eventually none of them divides the fixed \(D\) or equals \(q\). It follows that

\[
 p=H_\sigma(Y)/c,qquad c=1\text{ or }5,
\]

as the stripped seed exceeds 1 and \(p\) is prime. In particular the entire stripped packet is prime. This deduction does not compare the leading coefficients of the univariate root expression, since fixed ordinary vertices can change those coefficients.

## Why a common factor is incompatible with the packet

Write \(B_\ell=\sum_v b_v\), \(J_\ell=\sum_v j_v\), and \(M_\ell=\prod_v X_v=2^{B_\ell}q^{J_\ell}\) over the subtree. Ordinary cancellation gives its exact gain \(\rho_\ell=M_\ell/p\). If the charge is bounded, pass to a fixed \(J_\ell\); since \(1\le\rho_\ell<2\) and \(p/(2^\ell/c)\to1\), the integer \(B_\ell-\ell\) is bounded as well. The next argument gives the same conclusion without a charge bound.

Expand the exact equation \(P(X_v)-H_\sigma(Y)/c=0\) as a fixed list of rational multiples of S-units, retaining the term \(-2^\ell/c\) separately. At each point choose a minimal zero-sum subblock containing that term. Pass to one choice of subblock along a subsequence. Dividing by the leading seed term gives a nondegenerate unit equation, so all ratios of terms in this block are fixed along a further subsequence. The block must contain a root monomial term, because the two other seed terms are \(o(2^\ell)\) and could not by themselves balance the leading term. Thus that root monomial is comparable to \(2^\ell\), which in turn is comparable to \(M_\ell\), since \(M_\ell/p=\rho_\ell\in[1,2)\) and \(p\sim2^\ell/c\). Each monomial of the root polynomial is a product of a subset of the shift variables. Along a further subsequence, each variable is fixed or tends to infinity. A monomial comparable to \(M_\ell\) can omit only fixed variables. Its fixed ratio to \(2^\ell\) then forces \(M_\ell/2^\ell\) to be exactly constant. The \(q\)-valuation fixes \(J_\ell=J\), and the two-adic valuation fixes \(B_\ell-\ell=B\). [Evertse, Schlickewei and Schmidt, finiteness of nondegenerate unit equations](https://annals.math.princeton.edu/2002/155-3/p04)

Pass to a subsequence on which each prime vertex is fixed or tends to infinity, using the bound on the number of vertices. The fixed vertices form a downward-closed set \(F\), since children are smaller than their suppliers. Their gain is

\[
 \rho(F)=\lim\rho_\ell=c\,2^Bq^J.
\]

If \(F\ne\varnothing\), cancellation of its internal ordinary factors leaves a nontrivial odd denominator in lowest terms, the product of its vertices with no ordinary supplier within \(F\). The largest fixed vertex is one such vertex. The numerator has only factors 2 and \(q\), so this denominator cannot cancel. The displayed right side has a denominator that is a power of 2. Hence \(F=\varnothing\).

It follows that \(1=c\,2^Bq^J\). Odd valuations rule out \(c=5\), even if \(q=5\), because \(J\ge0\). If \(c=1\), the \(q\)-valuation gives \(J=0\), and the two-adic valuation gives \(B=0\). This would be a neutral untouched packet. When \(\sigma=1\), the exact gain would be \(2^\ell/H_+(Y)<1\). When \(\sigma=-1\), the proposed gain is \(2Y^2/(2Y^2-2Y+1)\). Every ordinary vertex must be greater than \(Y-1\), because its gain alone is bounded by the packet gain. Every path descends to an uncharged Mersenne leaf, necessarily at least \(2Y-1\). Each vertex is therefore at least \(2Y-1\), and any branching shift exceeds the prime seed. The chain has the forced vertices \(1+2^i(Y-1)\) for \(1\le i\le A+1\), taking the odd part of each successive shift. Their unbounded number already contradicts the bounded subtree. [Related neutral untouched packet ladder](q3-t1-aurifeuille.md)

Thus any torus translate containing an escaping sequence still has coprime restricted polynomials. Clear any Laurent monomial denominators before applying the estimate, since their evaluated values are S-units and do not change the outside-S gcd. To finish, apply the estimate with a fixed sufficiently small \(\varepsilon\) to a hypothetical subsequence with \(\log p\ge c_0\ell\). Outside the finite exceptional union, its gcd contribution contradicts the height bound. Choose an exceptional translate containing an escaping subsequence, apply the same coprimality argument and estimate in its rational monomial coordinates, and repeat. Heights there are still \(O(\ell)\), as the inverse monomial parameterization has fixed exponents. Dimension decreases at every such step, and an escaping seed coordinate cannot survive at dimension zero. Since boundedly many ordinary vertices allow only finitely many rooted shapes, this finishes the stated result.
