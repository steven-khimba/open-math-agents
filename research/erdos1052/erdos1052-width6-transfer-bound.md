# A uniform transfer bound through six residual rows

Binary transfer takes only finitely many values among unitary perfect numbers with at most six odd residual rows. In fact, at any fixed residual width, an unbounded-transfer family cannot have just two bounded residual rows. This latter conclusion is independent of the number and supply graph of the growing rows.

## The binary forest after deleting the large-base supply paths

Suppose an unbounded-transfer sequence of some fixed residual width has exactly two bounded rows after passing to a subsequence. Fix those two rows and take every other residual row value to infinity. The bounded downstream set of the least repeated base has at least two rows by the [fixed-width downstream bound](erdos1052-bounded-denominator-finiteness.md#an-obligatory-bounded-group-at-every-fixed-residual-width). Hence it is exactly the two fixed rows. They are the [closed pair](erdos1052-bounded-denominator-finiteness.md#classifying-the-bounded-two-row-part) $(9,5)$ or $(27,7)$.

The repeated bases outside this pair also tend to infinity. A bounded repeated base would have bounded descendants by the [one-base result](erdos1052-bounded-denominator-finiteness.md#fixed-physical-width-and-one-fixed-repeated-base), so its own row would be bounded. We also need the quantitative dependence in that result when the base moves. Its ordered-prefix proof gives, for fixed physical width $k$ and any repeated prime $p$, the bound
$$
T\le \big(C_k\log p\,\log(2T)\big)^{2^{k-1}},
$$
where $T=\log(2Y)$ for the greatest row $Y$ in the downstream closure of $p$. The only argument height that is not already in the prefix is $\log p$, besides the fixed $\log2$. The adjugate coefficients are bounded polynomially in $T$ in terms of $k$ alone, so the constant $C_k$ does not depend on $p$. This yields $T=O_k((\log p)^{2^k})$ as $p$ grows, and in particular the exponent $e_p$ of $p$ satisfies $e_p/(p-1)\to0$.

In the simple part of the binary forest, mark every row whose successor supplies a copy of a growing repeated base $p$. Delete those rows and all their simple ancestors towards the seed. A marked row $u$ sending to $p$ satisfies $u\ge 2p-1$. Along its simple ancestry each next row is at least twice the previous row minus one. The total log abundance of that ancestor path, including $u$, is therefore at most
$$
\sum_{j\ge0}\frac{1}{2^j(u-1)+1}
<\frac{2}{u-1}\le\frac{1}{p-1}.
$$
At most $e_p$ distinct marked rows can send to $p$. Summing this bound, even with overlaps or rows marked for several primes, gives a loss bounded by $\sum_p e_p/(p-1)=o(1)$. No bound on the number, width or depth of binary branches is used.

The retained simple forest contains every simple child of each retained row, since a parent of any deleted row was also deleted. The only possible odd output other than to retained simple children is to the fixed repeated base 3. In the $(9,5)$ case at most one copy can be sent to 3, because the fixed row 5 already supplies one of the two copies. In the $(27,7)$ case at most three copies can be sent. The simple prime 5 or 7 in the fixed pair cannot belong to this forest.

The [binary transfer bound](erdos1052-compressed-suppliers.md) gives $D\le2^a+1$, so $a=v_2(n)$ grows along the family. The abundance of all residual rows tends to the abundance of the fixed pair. Thus the original simple binary forest, after omitting the binary row itself, has abundance tending to
$$
\frac{2}{A(9)A(5)}=\frac32
\qquad\text{or}\qquad
\frac{2}{A(27)A(7)}=\frac{27}{16},
\quad A(x)=1+1/x.
$$
The deletion has vanishing log cost, so the retained forest has the same limit.

## Two exact gap searches

The [replay](erdos1052-two-anchor-binary-gaps.py) checks that neither retained forest can approach its limiting abundance. It uses the existing [uncapped one-base forest search](erdos1052-semiprime-three-intervals.py) with the indicated unspent valuation at 3 and the fixed simple prime forbidden. The base 3 is repeated and excluded from the simple forest in both cases.

| Fixed pair | Maximum total output valuation at 3 | Excluded interval | States | Greatest row horizon |
| --- | ---: | --- | ---: | ---: |
| $(9,5)$ | 1 | $[3/2-2^{-40},\,3/2+2^{-40})$ | 66 | 798 |
| $(27,7)$ | 3 | $[27/16-2^{-40},\,27/16+2^{-40})$ | 257 | 480 |

Here are the completeness bounds used by the search. From a sorted prefix of abundance $A$, let $j$ be the number of simple roots still available as children and $b$ the unspent valuation. In an extension with no further row up through $H$, assign the omitted rows to those roots or to unseen terminals along their ancestry paths. Each assigned path has relative abundance deficit at most $2/(H+1)$, by the [chain telescoping inequality](erdos1052-uncapped-243-gap.md#search-coverage). At most $b$ unseen terminals spend any charge. The uncharged terminals are distinct Mersenne primes. Even summing over **all** powers of two that are successors of unseen terminals gives a total relative deficit at most $8/H$, by the geometric series starting at the first power of two greater than $H$. Deficits of paths can be added since $1-xy\le(1-x)+(1-y)$ for $0<x,y\le1$. Therefore an extension with next row greater than $H$ has relative deficit less than $(2j+8+2b)/H$. With lower target $L>A$, the integer horizon $\lfloor(2j+8+2b)/(1-A/L)\rfloor+1$ rules out all such extensions.

For each next-row candidate up through that horizon, every possible simple child must be an available root below it. The successor is $2^t3^u$ times the product of a subset of those roots, with $t\ge1$ and $0\le u\le b$. The search enumerates those possibilities. Its primality filter excludes only composites, and the Mersenne terminal generator can use odd prime exponents because simple 3 is excluded. It discards a candidate at or above the upper target, since adding rows only increases abundance. The shorter lower cutoff $\lfloor A/(U-A)\rfloor$ with upper target $U$ is safe because any next row through that cutoff already takes the abundance to at least $U$. The recorded exhausted searches therefore exclude the intervals for arbitrary finite forest width and depth.

## Scope

The preceding [bound through five residual rows](erdos1052-width5-transfer-bound.md) gives at least four growing rows in any unbounded-transfer family of fixed width. The least repeated base has at least two bounded downstream rows. At width six this forces exactly the two bounded rows treated above, which is impossible. At width seven an unbounded-transfer sequence now has exactly three fixed rows and exactly four growing rows on a subsequence. The binary exponent at bounded transfer and unbounded transfer at larger widths still require separate arguments.

## Extending the anchor exclusion past two fixed rows

The deletion estimate applies to any fixed set of residual rows at bounded width, as soon as the other repeated bases grow. The permitted outputs of the retained forest are then the fixed repeated bases, with capacities equal to their exponents minus their incoming supply from the fixed set. Its abundance limit is twice the reciprocal abundance of the fixed set. Any exact gap for this limiting target and these fixed capacities excludes that fixed set.

For the two anchors here, extra fixed simple rows can be absorbed into the retained forest whenever 3 is the only fixed repeated base. Indeed, add every fixed simple residual row other than the anchor's partner 5 or 7. These added rows have no growing children. They cannot supply the anchor partner, which is already supplied by 9 or 27, or any of the original binary simple rows, which already have their unique suppliers within the binary group. Conversely the retained binary forest cannot supply an added row, since that row was outside the binary group. Thus the enlarged simple forest is still closed under its simple successors and may use at most one or three copies of 3, with the same omitted prime 5 or 7. Including the abundance of the added rows cancels those factors in the limit. The limit is again $3/2$ or $27/16$, contradicting the same certificates. The added rows themselves may have received their original input from growing residual rows, since the finite gap search imposes no condition on the suppliers of the forest roots.

In particular, at width seven the closure of the least repeated base must contain **all three** fixed rows. Otherwise it is one of the two closed pairs and there would be just one extra fixed row. If it is simple, the absorption argument applies. If it is another repeated row $p^e$, its only possible odd successor prime is 3. The partner in the anchor pair already has its full supply, and a row cannot supply its own base. An even exponent sends nothing to 3, so cannot occur. For an odd exponent $e\ge3$, lifting the exponent at 3 gives
$$
\frac{p^e+1}{p+1}=3^{v_3(e)}\le e,
$$
which is impossible for $p\ge5$. Thus a width-seven family with unbounded transfer must have a fixed closed downstream set of three rows and four growing rows.
