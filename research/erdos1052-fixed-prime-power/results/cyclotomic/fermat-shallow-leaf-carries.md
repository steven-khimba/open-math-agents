# Shallow unit forests force binary runs in the Fermat complement

Fix a core \(q^e\) and a pure Fermat packet \(2^E+1\), with \(E=2^t\). Choose ordinary root components whose internal vertices are neutral with shift valuation 1 and have an even number of direct leaf children. Assume their leaves are neutral Mersenne primes \(2^k-1\). Let \(K\) be the smallest selected leaf exponent and \(S\) the maximum number of internal vertices on a selected root-to-leaf path. The number of leaves per component and the internal vertex count are unrestricted. The selected components have an internal vertex for large \(K\), since a Mersenne prime with exponent at least 3 is \(-1\bmod8\) and cannot be a Fermat seed root. Suppose along a sequence that \(K\to\infty\), \(2K+1\le E\), and \(S=O(\log K)\).

Let \(P\) be the product of the complementary Fermat roots. Then its low binary digits satisfy:

- \(K+1\le v_2(P-1)\le K+K^{o(1)}\).
- For any fixed \(1<\theta<2\), if \(L_\theta\) selected leaves have exponent at most \(\theta K\), the bits of \(P\) below position \(2K+1\) contain at least \(L_\theta/K^{o(1)}\) separated runs of ones.

The second conclusion uses the periodic covering form of the prime-gap theorem, not just existence of isolated long prime gaps. In particular, if \(L_\theta\ge K^\beta\) for a fixed \(\beta>0\), the complementary forest must have many visible exceptional vertices. More precisely, truncate that forest at cumulative dyadic depth \(2K+1\), replacing first boundary subtrees by \(-1\). Count by \(V\) all visible vertices except neutral unary unit vertices, counting the boundary proxies and actual leaves as vertices. Let \(L_0\) be the number of leaves in this visible forest. Then
\[
 V\ge(\beta-o(1))\frac{\log K}{\log 6}.
\]
If \(L_0\) is bounded, the stronger conclusion is \(V\ge K^{\beta/L_0-o(1)}\). These bounds hold with arbitrary numbers and depths of actual vertices beyond the cutoff.

## An arithmetic source of the unit structure

The structural hypothesis is forced for any neutral component with \(I+L\le t+1\), where \(I\) is its internal dyadic span and \(L\) its leaf count, if all its leaves are Mersenne primes of exponent at least \(t+2\). Replace all leaves by \(-1\) as in the [depth cut](fermat-depth-cut-budget.md). The root proxy is \(1\pmod{2^{t+2}}\), since a Fermat seed root has that residue and every leaf correction has at least that precision. Its magnitude is at most \(2^{I+L}\) by the negative-path bound and neutrality. Thus the proxy equals 1 as an ordinary integer.

At an internal vertex, proxy value 1 forces shift multiplier 2 and child proxy product 1. Every child proxy must then have absolute value 1. The value \(-1\) is only possible at a frozen leaf, because an internal multiplier times an odd product cannot be zero. Therefore every internal child has proxy 1 and the number of direct frozen children is even. Induction proves the unit structure throughout the component. In the applications with \(K\ge E^\delta\) for fixed \(\delta>0\), the condition \(I+L\le t+1\) itself gives \(S=O(\log K)\).

## Exact signed expansion

Let \(d_\ell\ge1\) be the number of internal vertices on the path from selected leaf \(\ell\) to its root. When each leaf has a distinct formal variable \(X_\ell\), use labels \(X_\ell-1\) at the leaves and apply \(2\prod(\text{children})-1\) at internal vertices. The constant term at every internal vertex is 1. The monomial of leaf support \(A\ne\varnothing\), in the full selected root product, has coefficient
\[
 (-1)^{|A|}2^{|\cup_{\ell\in A}\operatorname{Anc}(\ell)|},
\]
where \(\operatorname{Anc}(\ell)\) is the set of its internal ancestors. To verify the recursion, at a vertex the selected direct leaves contribute a minus for each such leaf because their total direct leaf count is even. Selected internal child coefficients multiply, all unselected internal child constants are 1, and the vertex contributes one factor 2 exactly when there is a selected leaf below it. Distinct children have disjoint variable sets, so every monomial support arises uniquely.

Evaluate \(X_\ell=2^{k_\ell}\), and write \(T=\sum_\ell 2^{k_\ell+d_\ell}\). All terms of degree at least two are divisible by \(2^{2K+1}\). Since the total seed is \(1\) modulo that power, the complementary product satisfies
\[
 P\equiv 1+T\pmod{2^{2K+1}}. \tag{1}
\]
In fact the selected product is \(1-T\) modulo that power, and \(T^2\) is zero there. At each exponent of \(T\), the number of summands is at most \(S\), since the leaf exponents are distinct and \(1\le d_\ell\le S\).

## Periodic empty intervals for the shifted exponents

Ford, Green, Konyagin, Maynard and Tao prove that residue classes of primes up to \(x\) cover every integer in an interval of length \(Y(x)\), where \(Y(x)\gg x\log x\log_3x/\log_2x\). Here \(\log_j\) denotes iterated natural logarithms. By the Chinese remainder theorem that interval can be translated periodically with modulus the primorial \(Q_x=\prod_{p\le x}p\), so all members of each translated interval starting above \(x\) are composite. Use \(x=\lfloor\log K/\sqrt{\log\log K}\rfloor\), so \(Q_x=K^{o(1)}\) and \(Y(x)/\log K\to\infty\). [Ford, Green, Konyagin, Maynard and Tao, Definition 1, Lemma 1.1 and (1.2)](https://arxiv.org/abs/1412.5029)

Take the first \(J=S+\lceil\log_2(S+1)\rceil+5\) positions in each translated interval. If \(a+1,\ldots,a+J\) are composite, no shifted leaf exponent \(k_\ell+d_\ell\) lies between \(a+S+1\) and \(a+J+1\), inclusive. The sum of terms with exponent below \(h=a+J+2\) is less than \(S2^{a+S+1}\), by the multiplicity bound. Even with the extra 1 in (1), this is less than \(2^{h-1}\). Terms above this gap therefore begin at bit \(h\) or beyond, earlier terms cause no carry across bit \(h\), and bit \(h-1\) is zero.

There is such a split at an index between \(K+S+J+2\) and \(K+S+J+2+Q_x\). The earlier sum of terms of \(T\) there is positive, as it includes a term from the least leaf, and is smaller than the split power. This proves \(v_2(T)=K+O(S+J+Q_x)\) with the lower bound \(K+1\). The upper bound is less than \(2K+1\) for large \(K\), so (1) gives the claimed valuation and in particular rules out an empty complement.

Successive splits are separated by \(Q_x\). A complete slice between splits contains adjusted exponents from at most \(Q_x+S\) of the distinct prime exponents \(k_\ell\). Every such slice that contains a term contributes a run of ones, separated from the runs in the neighboring slices by the zero bits just proved. The terms with \(k_\ell\le\theta K\) are in complete slices below \(2K+1\) for large \(K\), since \(S+Q_x+J=o(K)\). This proves the claimed lower bound for binary runs. As a secondary constraint, the entire truncated Hamming weight is at most one plus the number of selected leaves with \(k_\ell+d_\ell<2K+1\), since binary carries only reduce the count of positive powers of 2. This is \(O(K/\log K)\) by prime exponent distinctness.

## Runs demand visible complexity in the complement

A signed sum of \(N\) powers of 2 has \(O(N)\) one-runs in its first \(H\) bits, with an absolute constant. Indeed adding or subtracting one \(2^b\) modulo \(2^H\) changes a contiguous run of equal bits starting at \(b\) and at most one adjacent bit; the number of runs can increase by at most two. Apply this one term at a time.

In the visible complement, compress each maximal run of neutral unary units into \(x\mapsto1+2^u(x-1)\). There are at most \(V\) compressed unit runs, each ending at its own nonunit structural vertex or boundary proxy. Keep the remaining \(V\) vertices and view each retained multiplier as \(q^j X^b\), with evaluation at \(X=2\). The product of root polynomials has coefficient \(\ell^1\) norm at most \(6^Vq^e\): at a nonunit vertex the bound multiplies child norms times \(2q^j\), and at a compressed unit run it multiplies the child bound by at most 3. Use maximum of 1 and the norm at each vertex. Evaluation gives a signed sum of at most this many powers of 2 agreeing with the actual complement modulo \(2^H\), by the depth-cut congruence. This gives the logarithmic lower bound on \(V\).

For bounded visible leaf count, expand the same compressed forest in the following way. At each vertex choose either its active monomial multiplier times all its children or one of its stopping monomials. Each compressed unary unit run has at most two stopping choices, with signs corresponding to \(1-X^u\). Each structural vertex has one stopping choice \(-1\), and each visible leaf has at most two terminating choices. The stops form an antichain meeting each visible root-to-leaf path, so their number is at most \(L_0\). The compressed forest has at most \(2V\) vertices, and the absolute coefficient of an uncombined term is at most \(q^e\). Thus a signed sum needs no more than
\[
 q^e\sum_{j=0}^{L_0}\binom{2V}{j}2^j\le q^e(1+4V)^{L_0}
\]
powers. Comparing its run bound with (1) proves the stated polynomial lower bound. No claim follows here that all components of an unrestricted Fermat forest satisfy the cheap internal-span condition.
