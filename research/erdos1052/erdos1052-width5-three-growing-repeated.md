# The three growing rows at width five cannot all be repeated

Suppose binary transfer tends to infinity at residual width five. The [bounded downstream group](erdos1052-bounded-denominator-finiteness.md#an-obligatory-bounded-group-at-every-fixed-residual-width) gives a subsequence with two fixed rows and three growing rows. At least one of the three growing rows is simple.

Suppose to the contrary that the three are repeated. Their bases tend to infinity on a further subsequence. For each growing row $p_i^{e_i}$ write its successor as

$$
 p_i^{e_i}+1=2^{c_i}F_i\prod_{j\ne i}p_j^{V_{ij}}.
$$

Here $F_i$ is the odd product sent to the fixed rows. Their total demand bounds each $F_i$, so we may fix the three factors on a subsequence. Let $S$ contain 2 and their prime divisors. Each growing row supplies some other growing base: otherwise $p_i^{e_i}+1=2^{c_i}F_i\le (p_i+1)F_i$, impossible as $e_i\ge2$. The bound $2^{c_i}\le p_i+1$ holds for even $e_i$ because $c_i=1$, and for odd $e_i$ because $c_i=v_2(p_i+1)$.

Call a growing row high if $c_i\ge2$. Its base is $3\bmod4$ and its exponent is odd. An even-power row cannot supply that prime. A high row and any other row cannot supply each other, by the [quadratic reciprocity argument](erdos1052-k3-all-repeated-exclusion.md#three-two-or-zero-high-rows).

An odd exponent $e\ge3$ with just one growing recipient $q$ implies that $p+1$ is supported on $S$ for sufficiently large $p$. Indeed, if $q\mid p+1$, lifting the exponent gives $q^{v_q(p^e+1)}\le(p+1)e$. Then $p^e+1\le (p+1)^2 F e$, impossible uniformly for $e\ge3$ as $p\to\infty$, since $p^{e-2}/e\ge p/3$. Thus $q\nmid p+1$ and the odd part of $p+1$ divides $F$. In particular an odd low row needs two growing recipients, because $p+1\le2F$ would bound its base.

## A smooth successor and three large row values

Suppose the three growing origins form a strongly connected graph. Put $X=\min_i p_i^{e_i}$, $Y=\max_i p_i^{e_i}$ and $T=\log(2Y)$. If one of the bases $p$ has $p+1$ supported on $S$ and $X\ge c p^2$ for a fixed $c>0$, then this configuration cannot persist with $p\to\infty$.

To see this take $M=\operatorname{diag}(e_i)-V$ on the three growing bases alone. At each base the internal supply does not exceed its exponent. Some demand is external because $\prod_j p_j^{V_{ij}}<p_i^{e_i}$ for every $i$. The backwards-chain [inverse argument](erdos1052-terminal-component-determinant.md#the-valuation-matrix-and-its-inverse) gives $\Delta=\det M>0$ and positive integral weights $u_i=\operatorname{adj}(M)_{pi}$. Write $b=\sum_i u_i c_i$ and $A_i=1+p_i^{-e_i}$. The exact identity now includes the exterior factors:

$$
 b\log2+\sum_i u_i\log F_i-\Delta\log p
 =\sum_i u_i\log A_i>0.
$$

The right side is below $b/X$. Since $F_i\ge1$ and $X\ge3$, we get $b<3\Delta\log p$. The determinant, weights and $b$ are all $O(T^3)$: entries of $M$ and costs are $O(T)$, and each cofactor is a two-by-two determinant. As in the [ordered-row argument](erdos1052-bounded-denominator-finiteness.md#fixed-physical-width-and-one-fixed-repeated-base), subtract the contributions of the first $j$ physical rows in increasing order for $j=0,1,2$. Every remaining tail is positive and at most $3\max_i u_i/x_{j+1}$. In each Matveev estimate one can add the fixed logarithms from $F_i$ with coefficients $O_F(T^3)$; their heights depend only on $F=(F_1,F_2,F_3)$. The product of the other height bounds is at most $\log p\prod_{i\le j}\log(2x_i)$ times an absolute constant. The same induction thus gives

$$
 T\le (C_F\log p\log(2T))^4.
$$

Next subtract $\Delta\log(1+1/p)$ from the exact identity. The resulting linear form $b\log2+\sum_i u_i\log F_i-\Delta\log(p+1)$ is strictly negative for sufficiently large $p$: its positive term $\sum_i u_i\log A_i<b/X$ is at most $3\Delta\log p/(cp^2)$, whereas the subtracted term is greater than $\Delta/(p+1)$. Its absolute value is below $\Delta/p$. All arguments now factor over the fixed primes in $S$, with coefficients $O_F(T^4)$ after expansion. [Matveev's logarithm bound](https://www.mathnet.ru/eng/im314) gives $\log p\ll_F1+\log T$ by comparison with $\Delta/p$. Substituting in the ordered-row bound gives $T\ll_F(1+\log T)^8$, contrary to unbounded row sizes.

## The moving supply graph

With no high rows the total residual dyadic cost is bounded because the other two rows are fixed. The residual identity gives $D_{2^a}<2^{\sum c}$, where the sum runs over all five residual rows, hence transfer is bounded. With three high rows every vertex has an outgoing edge and there are no reciprocal pairs, giving a directed three-cycle. Take its least base $p$. It has a single growing recipient and odd exponent, so $p+1$ is supported on $S$. Also $X\ge p^2$, contradicting the preceding estimate.

With two high rows the remaining low row cannot have even exponent, since it must supply one of the two high bases. If it has odd exponent it supplies both high bases. Neither can return to it, so they would have to supply one another. This is impossible by reciprocity.

With one high row, two odd low rows would both supply the high base, leaving the high row with no possible recipient. If both low rows have even exponents, they must supply one another, giving $q^f+1=2F r^h$ and $r^g+1=2G q^l$ with $1\le h\le g$, $1\le l\le f$ and bounded odd $F,G$. If both inequalities are strict, multiplication gives $qr<4FG$. If $h=g$, substitution gives $q^l\mid 2F+1$. The case $l=f$ gives $r^h\mid2G+1$. Each is impossible for growing bases.

Finally let $p^e$ be the high row, $q^f$ the odd low row and $r^g$ the even low row. The odd low row supplies both other bases. Therefore the high row can only supply $r$. The even low row can only supply $q$. The graph is strongly connected and $p+1$ is supported on $S$. Writing $p^e+1=2^{c_p}F_p r^h$ and $r^g+1=2F_r q^l$, the receiving inequalities give

$$
 r^g\ge r^h\ge \frac{p^e+1}{(p+1)F_p},\qquad
 q^f\ge q^l=\frac{r^g+1}{2F_r}.
$$

Since $e\ge3$, all three physical row values exceed a fixed positive multiple of $p^2$. This supplies $X\ge cp^2$ for the smooth-successor contradiction, completing the cases. The [largest residual row](erdos1052-residual-width-transfer.md#the-largest-residual-row) is repeated, so the two cases left by this argument have exactly one or exactly two growing simple rows.

The [transfer bound through five residual rows](erdos1052-width5-transfer-bound.md) combines the cases.
