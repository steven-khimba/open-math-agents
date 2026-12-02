# Strongly connected growing graphs at residual width five

Take an unbounded-binary-transfer sequence at residual width five and the subsequence of [two fixed rows and three growing rows](erdos1052-width5-three-growing-repeated.md). Their three moving bases tend to infinity. The odd exterior product $F_i$ in each growing successor can be taken fixed on the subsequence, since its factors supply the two fixed rows. The dyadic cost of a physical row $x$ is $v_2(x+1)$. A high row has cost at least two. Among the moving rows there must be a high row, since bounded total dyadic cost bounds binary transfer. Some moving row is repeated by the [largest-row lemma](erdos1052-residual-width-transfer.md#the-largest-residual-row).

Suppose the directed graph induced by the three growing bases is strongly connected. A high row cannot exchange direct supply with the same neighbour in both directions, by [quadratic reciprocity](erdos1052-k3-all-repeated-exclusion.md). An odd low repeated row must supply both other growing bases by the unique-recipient argument in the [width-five reduction](erdos1052-width5-three-growing-repeated.md). An even-power row can supply only odd primes $1\bmod4$, so it cannot supply a high base. These three restrictions suffice to eliminate the strongly connected case.

## A high repeated row

Let $p^e$ be high and repeated, so $e\ge3$ is odd. Strong connectivity and reciprocity imply its sole growing recipient $q$ and its sole growing supplier $s$ are distinct. The edge $q\to s$ is forced; $s\to q$ is optional. Write the exponents at $q,s$ as $f,g$. In order $p,q,s$ the valuation matrix and the first row of its adjugate are

$$
 M=\begin{pmatrix}e&-a&0\\0&f&-b\\-u&-v&g\end{pmatrix},\qquad
 H_{p,*}=(fg-bv,ag,ab),\qquad \Delta=e(fg-bv)-abu.
$$

Here $a,b,u\ge1$, $v\ge0$, $a+v\le f$ and $b\le g$. Thus $H_{pp}\ge ag\ge ab>0$. The exact group identity of the width-five reduction has positive abundance correction $L=\sum_i H_{pi}\log(1+1/x_i)$ with $x_i=p^e,q^f,s^g$. The high row has a single growing recipient, so $p+1$ is supported on the fixed primes dividing $2F_p$. Also

$$
 q^f\ge q^a=\frac{p^e+1}{2^{c_p}F_p}\ge\frac{p^e+1}{(p+1)F_p},\qquad s^g\ge2p^u-1.
$$

If $u\ge2$, all three row values are at least a constant times $p^2$. The [smooth-successor argument](erdos1052-width5-three-growing-repeated.md#a-smooth-successor-and-three-large-row-values) excludes this case. If $u=1$, then $\Delta\ge(e-1)H_{pp}\ge2H_{pp}$. Consequently

$$
 0<L\le H_{pp}\left(\frac1{2p-1}+O_F(p^{-2})\right)<\Delta\log(1+1/p)
$$

for sufficiently large $p$. This is precisely the comparison for which the cited smooth-successor argument required a lower bound on all three row values. Its ordered-row bound $T\le(C_F\log p\log(2T))^4$, $T=\log(2\max x_i)$, holds independently of that comparison. Subtracting $\Delta\log(1+1/p)$ now gives a nonzero fixed-support logarithmic form of absolute value below $\Delta/p$. The same logarithmic lower bound yields $\log p\ll_F1+\log T$ and contradicts the ordered-row bound as $T\to\infty$.

## One repeated row and two simple rows

The remaining high row $p$ is simple. If the sole repeated row $q^e$ has odd exponent, it is odd low and must supply both simple rows. Each simple row then has its unique income filled. The high simple row cannot return to $q$ and has no available outgoing edge within the growing graph. If $e$ is even, $q^e$ cannot supply $p$, so it supplies the other simple row $r$. In particular $r\equiv1\pmod4$, making $r$ low. The high row must supply $q$ because the simple $r$ is filled. The row at $r$ must supply $p$. The first successor is $q^e+1=2F_q r$. If $q$ divided $r+1$, this would force $q\mid 1+2F_q$, impossible for growing $q$. Thus the remaining successors are $r+1=2F_r p$ and $p+1=2^{c_p}F_p q^u$ with $u\ge1$. Substitution gives

$$
 q^e+1+2F_q+4F_qF_r=4F_qF_r(p+1).
$$

The right side is divisible by $q$. The left side reduces to a fixed positive integer modulo $q$, a contradiction.

## One simple row and two repeated rows

The simple high row $p$ must receive supply. If both repeated exponents are even, neither repeated row can supply it. If both are odd, both repeated rows are odd low and each must supply $p$, exceeding its simple demand. Thus write the repeated rows as $q^f$ odd low and $r^g$ even low. Then $q$ supplies both $p$ and $r$, and $p$ can only supply $r$. The even row cannot supply $p$ and therefore supplies $q$. For positive $a,l$ the two low successors satisfy

$$
 q^f+1=2F_q p r^a,\qquad r^g+1=2F_r q^l,\qquad a\le g.
$$

Modulo $r^a$, we have $q^f\equiv-1$ and $2F_rq^l\equiv1$. Powering gives $r^a\mid (2F_r)^f-(-1)^l$. This integer is positive and at most $(2F_r+1)^f$.

If $r\mid q+1$, the second successor would imply $r\mid 2F_r(-1)^l-1$, a nonzero integer of bounded size. Hence $r\nmid q+1$ for large bases. Since $f$ is odd and $q\equiv1\pmod4$, $(q+1)/2$ is an odd divisor of $F_q p r^a$. It divides $F_q p$, and as $q$ grows it must contain $p$. In particular $p\le q+1$. Combining the bounds gives

$$
 q^f<2F_q(q+1)(2F_r+1)^f.
$$

This bounds $q$ uniformly in $f\ge3$: use $q+1\le2q$ and take $(f-1)$st roots. This final contradiction eliminates the strongly connected growing graph. Width five still requires analysis of graphs with more than one component.
