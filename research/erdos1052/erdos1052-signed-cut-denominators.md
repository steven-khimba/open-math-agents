# Denominators in ratios of exact abundance cuts

Let $n$ be unitary perfect. For an odd base $p$ of $n$, put $w_p=p^{e_p}$ and $A_p=1+1/w_p$. For integer row weights $c_p$, put $c_2=0$ and $R=\prod_{p\text{ odd}}A_p^{c_p}$. These weights can distinguish two cuts by taking $c_p\in\{-1,0,1\}$. The following properties apply at arbitrary width and allow varying repeated bases.

- If any $c_p$ is positive, then some odd prime divides the reduced denominator of $R$. If any $c_p$ is negative, then some odd prime divides its reduced numerator. In particular two distinct cuts have different abundance products, even after normalisation by powers of two. If their ratio has only one odd prime in its support, their row sets are nested.
- For a cut ratio, let $P$ and $N$ be the sets of rows of weights $1$ and $-1$. Write $I_P,I_N$ for the odd products entering these sets from outside, and $F_{N,P},F_{P,N}$ for the directed odd products between them. The full part of the denominator on bases in $P$ is exactly $I_P F_{N,P}$, and the full part of the numerator on bases in $N$ is exactly $I_N F_{P,N}$. Thus supply between the two sides increases, rather than cancels, the corresponding valuations in the ratio.

This gives an obstruction to carrying over the denominator argument from the [sphere-radius chain paper](https://isitsolved.com/journal/2611.00404/a-uniform-bound-on-chains-of-primitive-sphere-radius) using raw cut abundances. That argument needs different expressions for the same rational. Distinct cuts in a solution cannot provide such expressions by themselves. An expression involving additional boundary data is a separate possibility.

## The maximum principle for incoming valuations

For all physical rows, including the binary origin, let $V_{pq}=v_q(w_p+1)$ for an odd receiving base $q$. Exact column balance gives $\sum_{p}V_{pq}=e_q$. Consequently
\[
 v_q(R)=\sum_p V_{pq}(c_p-c_q). \tag{1}
\]

Every odd row is reachable from the binary origin. Otherwise the nonempty set $U$ of unreachable rows has no incoming supply. The [cut identity](erdos1052-cut-integer-gap.md) would make $\prod_{p\in U}A_p$ an integer, although it is strictly between one and two. The upper inequality holds because the binary row alone supplies a further abundance factor strictly larger than one.

Suppose the largest weight is positive. Along any directed path from the binary origin to a row of largest weight, take the first row $q$ of largest weight. In (1), every summand is nonpositive and the edge from its predecessor contributes a strictly negative term. Thus $v_q(R)<0$. Apply the same argument to the negated weights for the converse sign. If two cuts are incomparable, both signs occur, so their ratio has nonzero valuations of opposite signs at two different odd primes. This proves the nesting assertion. When $q\in P$, the summands in (1) count supply from the zero-weight rows once, and supply from the negative-weight rows twice, both with negative sign. The result on $N$ follows by negation. An odd base outside $P\cup N$ can receive from both signs, and cancellation there is possible.

## The case of a single odd prime

Suppose two distinct cuts have a ratio supported on $2$ and an odd prime $q$. Swap the cuts if necessary so the ratio has negative $q$-valuation. The sign result then gives $N=\varnothing$, so the ratio is exactly the abundance of the positive set $P$. The odd support forces $q\in P$. No row of $P$ supplies any odd base outside $P$, since that would produce a positive valuation. Every row of $P\setminus\{q\}$ receives all of its odd supply from $P$, since any incoming supply from outside would produce a negative valuation there. Each row of $P$ is reachable from the binary origin, so the first entry into $P$ on any such path is at $q$. Therefore $P$ is precisely the set of descendants of $q$, including $q$ itself, and every directed path from the binary origin to this set enters at $q$.

Conversely, if every path from the binary origin into the descendants of $q$ first enters at $q$, the abundance of this descendant set is supported on $2$ and $q$. Indeed no edge goes from a descendant to a row outside the descendant set, and no supply enters it except at $q$. There is positive supply into $q$ by reachability. Thus a difference of two cuts with a single odd prime in its support is determined uniquely by that receiving prime and the direction of the ratio.

## A bound when the unequal valuations are on fixed support

Let $U,V$ be distinct cuts and assume the odd support of $R=A(U)/A(V)$ lies in a fixed finite set $S$. The rows themselves need not use fixed bases. Put $k=|U\triangle V|$, let $X$ be the smallest prime-power value in the symmetric difference, and put $H=2+v_2(n)+\max_{q\in S}v_q(n)$, with maximum zero if there is no such prime. Then there are effective constants depending only on $S$ such that
\[
 X\ll_S k H^{K_S}.
\]
Indeed the odd coefficients in $\log R$ have absolute values at most $2e_q$ by (1). Its dyadic coefficient has absolute value at most $v_2(n)+1$ by the dyadic column balance, because $|c_p|\le1$. The preceding sign result ensures $\log R\ne0$, even if the two abundance products have cancelling real contributions. The [fixed-base logarithmic-form bound of Matveev](https://www.mathnet.ru/eng/im314) gives $|\log R|\gg_S H^{-K_S}$. On the other hand $|\log R|<k/X$ by summing the logarithms of the rows in the symmetric difference.

The signed identities apply even when neither cut is predecessor-closed. A uniform exponent bound still needs control of the support or of the cut size and heights in the surviving families.

Exact checks over the five known unitary perfect numbers gave distinct normalised abundance products for every subset of their odd rows and confirmed the signed denominator formulas on all 177,249 disjoint pairs, including the empty cuts. The separate descendant-set calculation matched all 13 cuts with one odd prime in their abundance support.
