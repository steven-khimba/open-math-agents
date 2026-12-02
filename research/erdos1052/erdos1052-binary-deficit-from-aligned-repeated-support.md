# A binary cost gap from aligned repeated-side supplies

Let $a=2^t m$ be the binary exponent of a unitary perfect number, and let $D$ and $C$ be its total binary transfer and dyadic cost. Fix a nonempty finite set $S$ of repeated odd bases. There can be arbitrarily many other repeated bases. Use the [compressed groups](erdos1052-compressed-suppliers.md#each-repeated-origin-strictly-loses-size), where the group of an origin includes every simple row supplied through its simple descendants.

For $p\in S$, write $e_p=v_p(n)=2^{t_p}m_p$. Select any collection of valuation units in the internal transfers between these groups, with total selected valuation $h_{pq}$ from group $p$ to base $q$. Suppose an integer $b\ge0$ satisfies
\[
 2^{\max(0,t_p-b)}\mid h_{pq}\quad(p,q\in S).                 \tag{1}
\]
The selection may include self-return. Short pure paths whose terminal outputs use a finite set of exponent directions give (1) by [dyadic lifting](erdos1052-dyadic-cycle-input.md#when-each-terminal-output-has-a-fixed-exponent-direction). The condition concerns the aggregate selected valuation per source and receiver, so it also allows other geometries meeting the same divisibility.

Let $J$ be the product of all unselected internal transfer within $S$, $I_{\rm odd}$ the odd transfer into $S$ from origins outside $S$ other than the binary origin, and $D_{\rm out}$ the part of binary transfer to receiving bases outside $S$. Define
\[
 W=J I_{\rm odd}D_{\rm out},\qquad
 M=\max\big(2,m,\max_{p\in S}m_p\big),\qquad X=M2^b.
\]
There are effective constants $c,K>0$ depending only on $S$ such that
\[
                   C+1+\log W\ \ge\ c a X^{-K}.             \tag{2}
\]
In particular, bounded odd parts and $b$, together with $\log W=o(a)$, force $C\gg a$. This excludes near-full binary transfer in that regime even if there is arbitrary branching, any number of binary seed roots and unbounded numbers of repeated origins outside $S$. When $m=1$ the linear bound applies to the initial binary layer itself. If $m$ is merely bounded, at least one of the finitely many binary layers pays a linear dyadic cost. If the odd parts grow at most polynomially in $\log a$ and $b=O(\log\log a)$, (2) still gives a bound of order $a$ divided by a fixed power of $\log a$. The theorem leaves the regimes of larger omitted transfer and unaligned repeated-side supply open.

## Upper bound for the repeated log heights

We may assume $\log W\le a$, since otherwise (2) follows immediately. Put $k=|S|$, $H=\max_{p\in S} e_p\log p$, and let $I=(D/D_{\rm out})I_{\rm odd}$ be the entire input into $S$ from outside $S$. Then
\[
 H\ll_S X^k(\log I+\log J)\ll_S X^k a.                     \tag{3}
\]
For completeness, this is the [highest phase cut](erdos1052-dyadic-cycle-input.md#the-highest-phases-in-a-general-component) applied directly to (1). Order the source phases decreasingly, and from the highest include successive sources until the first gap larger than $\kappa$, or include all sources. Choose $\kappa$ so that $2^\kappa\asymp_S X$ with a sufficiently large implied constant. Write $\tau$ for the least retained phase. The valuation balance across this cut shows that every exponent in its input product times its omitted internal transfer is divisible by $2^{\max(0,\tau-b)}$: both the demand and the selected internal transfer have that divisibility. The input is nontrivial because each repeated group loses positive log weight. Thus the log of this product is at least $2^{\tau-b}\min_{p\in S}\log p$. The sources discarded from $S$ contribute at most $M 2^{\tau-\kappa}\sum_{p\in S}\log p$ to the retained cut, at most half the displayed lower bound. Therefore $\log I+\log J\gg_S2^{\tau-b}$, and the highest phase is at most $\tau+(k-1)\kappa$. Multiplying its bound by $M$ and using $M2^b=X$ proves the first inequality in (3). The second follows from $\log D\le(a+1)\log2$ by binary abundance, and $\log I+\log J\le\log D+\log W$.

## The gap between demand and binary supply

For a threshold $\ell\ge0$ define the set $A=\{p\in S:t_p\ge t-\ell\}$ of high sources and put
\[
 U_q=e_q\mathbf1_{q\in A}-\sum_{p\in A}h_{pq}\qquad(q\in S).
\]
These are signed integers. If $d_q$ and $i_q$ denote the binary and the outside-odd contributions to receiver $q$, and $j_q$ the omitted internal contribution, then exact balance gives
\[
 d_q-U_q=e_q\mathbf1_{q\notin A}-\sum_{p\notin A}h_{pq}-i_q-j_q.
\]
The total selected output of any repeated group $p$ is smaller than $p^{e_p}$. Summing the weighted absolute values therefore gives
\[
 \left|\log D-\sum_{q\in S}U_q\log q\right|
 \le \log W+2\sum_{p\notin A}e_p\log p .                    \tag{4}
\]
The first term includes the missing binary output to receivers outside $S$. By the binary group identity, $|a\log2-\log D|\le(C+1)\log2$. Thus for the real logarithmic form $\Lambda=a\log2-\sum_{q\in S}U_q\log q$,
\[
 |\Lambda|\le (C+1)\log2+\log W+2\sum_{p\notin A}e_p\log p. \tag{5}
\]

With $g=\max(0,t-\ell-b)$, the coefficients $a,U_q$ are all divisible by $2^g$. Their scaled absolute values are at most $O_S(X^{k+1}2^{t-g})$ by (3), the output bound and $a=2^t m$. The form is nonzero by unique factorisation, since $a>0$ and all $q\in S$ are odd. Apply the fixed-base [Matveev estimate](https://www.mathnet.ru/eng/im314) to $\Lambda/2^g$, omitting zero coefficients. It gives effective $c_0,K_0>0$ depending only on $S$ such that
\[
 |\Lambda|\ge c_0 2^t X^{-K_0(k+1)}
                       2^{-(K_0+1)(\ell+b)}.               \tag{6}
\]
Here $t-g\le\ell+b$, including the case $g=0$.

## Choosing the threshold

Start with $\ell_0=0$ and construct increasing integer thresholds using
\[
 \ell_{j+1}=\left\lceil (K_0+1)(\ell_j+b)
                 +\big(K_0(k+1)+1\big)\log_2 X+c_1\right\rceil,
\]
where $c_1$ is a fixed positive constant large enough in terms of $S,c_0$. The high sets for these thresholds are nested. For some $j\le k$, the high sets at $\ell_j$ and $\ell_{j+1}$ agree. Choose $\ell=\ell_j$ in (4)–(6). Each discarded source has $t_p<t-\ell_{j+1}$. Thus its exponent is at most $X2^{t-\ell_{j+1}}$, and the threshold definition makes $2\sum_{p\notin A} e_p\log p$ at most half the lower bound (6). If that threshold lies below phase zero then there are no discarded sources. Absorbing the discarded sum in (5) gives (2), because $j\le k$, $b\le\log_2 X$, $\ell_j=O_S(\log(2X))$, and $2^t=a/m\ge a/X$.

This compares the binary exponent with net demand at the repeated origins. When $a/X^K$ tends to infinity, logarithmic leakage $\log W=o(a/X^K)$ forces a dyadic cost of order at least $a/X^K$. The separate [binary layer bound](erdos1052-layer-direction-free-cost.md) applies without repeated-side alignment and supplies a near-quadratic bound in a different regime.
