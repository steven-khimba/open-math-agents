# Transfer bounds with moving prime support and unbounded tree size

At a fixed source $p^e$, where $p$ may be 2, let $D$ be its total transfer to repeated odd bases. Fix a finite set $S$ of odd primes, and write $D=D_SD_{\mathrm{out}}$ by retaining in $D_S$ just the factors in $S$. Allow the support of $D_{\mathrm{out}}$ to vary arbitrarily, subject to $\log D_{\mathrm{out}}=o(e)$. For a simple root $z$ of $p^e+1$, let $D_z$ be its tree's transfer and $C_z$ its total dyadic cost, so $2^{C_z}D_z=zA_z$ with $1<A_z<2$.

Under any one of the conditions below, $\log D=o(e)$ as $e\to\infty$.

1. A bounded number of physical sites carry all but $o(e)$ of the logarithmic indirect $S$-transfer. Each tree containing one of these sites has $C_z=o(e)$. If $p$ is odd, assume also that its own total self-return is $o(e)$. The number of rows in these trees and the number of sites carrying the omitted transfer can both be unbounded.
2. A bounded number of simple trees carry a positive $S$-transfer and each has a bounded number of physical rows. The number of rows in the other trees is unrestricted. For source 2, require $C_z=o(e)$ on the first set of trees. For an odd source, require its own total self-return to be $o(e)$ and allow arbitrary dyadic costs.
3. The source is binary. Each simple tree carrying positive $S$-transfer is a bounded-length unary chain with a single charged site at its bottom, and the number of such trees is bounded. Its dyadic costs are unrestricted.

Conditions 1 and 2 allow arbitrary branching. The conclusion excludes an unbounded family of unitary perfect numbers in the binary regimes with $D\ge\exp(\delta a)$ for fixed $\delta>0$. It extends the [fixed-support gcd bound](erdos1052-transfer-gcd-separation.md).

## The moving gcd comparison

We use [Grieve and Wang, Theorem 1.2](https://arxiv.org/pdf/1902.09109#page=2). For $S'$-unit coordinates of maximum logarithmic height of order $e$, and two moving coprime polynomials of fixed positive degrees and coefficient heights $o(e)$, at least one with nonzero constant term, this theorem gives the following alternative. Either the logarithmic gcd is below $\varepsilon$ times the maximum height infinitely often, or on an infinite subsequence there is a fixed nonzero integer character $\mathbf k$ of the coordinates with value $c_e$ of height $o(e)$. This latter conclusion follows by taking a character of one of the finitely many proper subgroups in the theorem and using the stated small height of its translating point. A fixed finite set $S'$ can include 2, $p$, and $S$.

If the polynomials evaluate to quantities divisible at a prime $z\notin S'$ with $\log z\ge\delta e$, the small-gcd alternative is impossible for sufficiently small fixed $\varepsilon$. Taking a subsequence and dividing $\mathbf k$ by its common divisor makes it primitive, since the height of a fixed positive power is its exponent times the height of its base. The character value is itself a rational $S'$-unit, being an evaluated monomial. Complete the primitive character to an integral unimodular basis. In the new coordinates its value is one coordinate of height $o(e)$, which can be absorbed into the moving polynomial coefficients. All other coordinates are fixed monomials in the former coordinates, so their heights remain $O(e)$. Multiply by a Laurent monomial if necessary to clear negative powers. Such a factor is a unit at the growing prime $z\notin S'$. The support degrees after each fixed change are bounded, so one can pass to a subsequence with the same positive degrees. A nonzero constant polynomial of height $o(e)$ already precludes the large common prime.

### Keeping the source coordinate separate

Let $X=p^e$ and let $Y_1,\ldots,Y_t$ be rational $S'$-units of heights $O(e)$ with $v_p(Y_j)=o(e)$, for bounded $t$. If $z\mid X+1$ and $z=F_e(\mathbf Y)$ is a positive prime for bounded-degree nonzero polynomials $F_e$ of coefficient height $o(e)$, then $\log z=o(e)$.

Indeed, suppose $\log z\ge\delta e$ on an infinite sequence. The polynomials $X+1,F_e(\mathbf Y)$ are coprime because the latter depends only on the $Y$ coordinates, and the former has constant term one. In the large-gcd alternative, apply $v_p$ to the monomial relation. Its $X$ exponent is zero, since $v_p(X)=e$ while both the contribution of the $Y$ coordinates and the right-hand valuation are $o(e)$. Reparameterise only the $Y$ coordinates as above. The new $Y$ valuations remain $o(e)$, the source coordinate remains $X$, and the root polynomial remains independent of $X$. Its coefficients still have heights $o(e)$, since each is a bounded sum of old coefficients multiplied by fixed-degree monomials in the absorbed small coordinate. It does not become identically zero at any retained index, as it evaluates to $z>0$. A constant polynomial is impossible by height. Otherwise repeat. The finite number of $Y$ coordinates gives a contradiction.

## Trees of unbounded width and small dyadic cost

In one selected tree write the odd repeated output at row $v$ as $T_v=W_vY_v$, with $Y_v$ its $S$ part at a selected site and $Y_v=1$ elsewhere. Introduce a variable only when $Y_v>1$. The root is a polynomial obtained recursively by

$$
F_v=2^{c_v}W_vY_v\prod_{w\text{ child}} F_w-1,
\qquad c_v=v_2(v+1),
$$

with $Y_v=1$ at the other sites. Each variable occurs at one vertex, so the degree is bounded by the number of marked sites. For the coefficient sum norm, every subtree polynomial is nonzero because its actual evaluation is the positive row. Hence $2^{c_v}W_v\prod_w\|F_w\|_1\ge2$, and the norm of the displayed polynomial is at most twice that product. Multiplying the resulting estimate across the recursive tree yields

$$
\log\|F_{\rm root}\|_1
\le (C_z+\#\text{rows})\log2+\sum_v\log W_v
\le 2C_z\log2+\sum_v\log W_v=o(e).
$$

The omitted factors $W_v$ comprise the outside-$S$ factors and the unselected $S$-transfer, both of logarithmic size $o(e)$ in total. Thus the polynomial degrees stay bounded even when the number of vertices grows, and the coefficient heights are $o(e)$. Each $Y_v$ has height at most $\log D_z<\log z\le\log(p^e+1)$. For a binary source its 2-adic valuation is zero. For an odd source its $p$-adic valuation is at most the total self-return, hence $o(e)$ by assumption. The separated-source comparison proves $\log z=o(e)$, and therefore $\log D_z=o(e)$, for all the boundedly many trees having selected sites. All transfer from the other trees is omitted, with aggregate logarithm $o(e)$. This proves condition 1.

In condition 2 take variables $Y_v'=2^{c_v}Y_v$ instead, retaining one variable per physical row. The bound on their number lets one fix the rooted tree topology along a subsequence. The estimate on coefficient height now uses only the product of the $W_v$, and their heights remain $O(e)$ by $\prod_v2^{c_v}W_vY_v=zA_z<2z$. Their 2-adic valuations are $o(e)$ in the binary case by the cost assumption. For an odd source the additional powers of two contribute no $p$-adic valuation. The same comparison proves condition 2.

## Unary terminal transfers with arbitrary dyadic cost

For condition 3 put $Y_i=2^{c_i}$ for the dyadic multipliers on the path from the terminal to the root, and split the odd terminal output as $W T$, with $T$ its $S$ part. The root has form $M(\mathbf Y)WT-K(\mathbf Y)$, with $M$ a unit monomial on the torus. Here $h(W)=o(e)$, and a bounded path length permits fixing the polynomial pattern. Suppose $\log T\ge\delta e$ on a subsequence. Some fixed odd $q\in S$ then has $v_q(T)\gg e$ along a further subsequence. Compare the moving polynomials $X+1,M(\mathbf Y)WT-K(\mathbf Y)$ with $X=2^e$. Their common growing prime is the simple root. They are coprime since the coefficient of $T$ is a unit in the Laurent ring of the dyadic coordinates.

In a small-height exceptional relation the exponent on $T$ must be zero, by taking $v_q$, since all the other coordinates are powers of two. Reparameterise the $X,\mathbf Y$ torus only. The new coordinates remain powers of two, and the absorbed coordinate contributes a rational coefficient of height $o(e)$. The source is still a nontrivial monomial times a moving coefficient: a trivial source monomial would give $h(X)=o(e)$. Choose the new basis so this monomial is a positive power of one coordinate. The source polynomial then has constant term one. The leading coefficient of the other polynomial in $T$ remains a unit monomial with a nonzero moving scalar. The two polynomials therefore remain coprime after clearing Laurent powers, taking out any monomial factors in the second polynomial. The large-gcd comparison again removes a dyadic coordinate. It cannot reach dimension zero in those coordinates because $h(X)$ grows linearly. This proves $\log T=o(e)$ even when dyadic costs are arbitrary, and gives condition 3.

## Total transfer and a slowly growing cutoff

The direct transfer supported in fixed $S$ contributes $O_{p,S}(\log(2+e))$ to $\log D$ by odd lifting, since its variable valuation at $q$ is $v_q(e)$ and $\prod_{q\in S}q^{v_q(e)}\mid e$. It cannot supply an odd source directly to itself. Outside-$S$ direct transfer is already counted in $\log D_{\rm out}=o(e)$. This accounts for all transfer. The [bounded-exponent Lean result](https://lefttosolve.com/p/Erdos1052.erdos_1052.R3.H1) then gives finiteness in the macroscopic binary regimes described above.

There is an alternative interpretation as literally growing support. Fix the numerical bounds on sites or rows and trees. Fix a function $\rho(e)\to0$ that bounds each required ratio in the chosen regime, whether for cost, self-return, or unselected indirect transfer. For each integer $j\ge1$, apply the result with $S$ all odd primes through $j$ and with $D_{\rm out}=1$. There is an exponent threshold $E_j$ beyond which $\log D/e<1/j$ under the ratio bound $\rho(e)$, since otherwise a counterexample sequence would contradict the proved result. Increase the thresholds so that they strictly increase and tend to infinity. Taking $J(e)=\max\{j:E_j\le e\}$ for sufficiently large $e$ gives $J(e)\to\infty$, and support in the primes through $J(e)$ still implies $\log D=o(e)$. In the unary binary regime no ratio bound is needed. This diagonal cutoff is ineffective. The main result on outside log mass allows that mass to use arbitrarily many arbitrarily large primes.

For comparison, if composite simple-root values are allowed and outside log mass is unrestricted, the polynomial comparison cannot hold in general. For any $h\ge2$, put $e=3h$ and $z=2^h+1$. Then $z\mid2^e+1$ and $z=2(2^{h-1}+1)-1$, an exact one-site recurrence with transfer log asymptotic to $(e/3)\log2$. This identity does not assert that these roots are prime infinitely often or that the remaining valuation ledger can be closed.
