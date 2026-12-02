# Odd repeated origin with three growing simple rows

Consider a width-six unbounded-transfer sequence with exactly one growing repeated prime power $p^e$, $e\ge3$ odd, and three growing simple rows. The [width-five bound](erdos1052-width5-transfer-bound.md) gives this number of growing rows at width six. Each simple row has one supplier and is a descendant of $p^e$. The two bounded rows form the [closed pair](erdos1052-two-row-mersenne-anchor.md), either $9,5$ or $27,7$. The fixed pair fills its own simple prime demand, so on passing to a subsequence the odd exterior factors are fixed powers of 3 with product at most 27.

Put $A(x)=1+1/x$. The growing group has abundance $A=2^C F_*/p^d$ with $d=e-\sum u_i\ge1$, where $u_i$ count returns to $p$, $F_*$ is the product of the exterior factors, and $C$ is its dyadic cost. The [ordered-prefix estimate](erdos1052-terminal-cost-simple-chain.md#odd-repeated-exponent-at-any-fixed-chain-length) uses the product identity, valid also for branching, and bounds $T=\log(2p^e)$ and $e,C$ by fixed powers of $\log p$. We use the [smooth-shift comparison](erdos1052-width5-two-simple.md#logarithmic-estimates-for-the-group): if $p+B$ has fixed prime support and $B>0$ is fixed, then $\log A-d\log(1+B/p)$ is a logarithmic form with fixed prime support. If it is strictly negative and $O(T/p)$ in magnitude, Matveev's lower bound contradicts the growth of $p$. One can first subtract a term $\log A(x)$ with $x$ polylogarithmic in $p$; its logarithmic height is $O(\log T)$, which leaves the contradiction in force.

## Fork below a single direct child

The edges are $p^e\to q$ and $q\to s,t$. Since $q\gg p^{e-1}$, the divisor $p+1$ of $p^e+1$ has form $P=2^aK$ for a fixed odd $K$. With $H$ a fixed odd number, put $\Phi=Hq=(p^e+1)/(p+1)$. Then $\Phi\equiv1\pmod p$ and $\Phi\equiv e\pmod{2^a}$. The first congruence prevents a return from $q$ because it would force $p\mid H+1$. Thus $q+1=2^b G st$. The second congruence gives $2^b\le e+H$ eventually. Write $B=2^bGH$; it has fixed odd part and is $O(e+H)$. The exact identity is $\Phi+H=Bst$.

If both leaves return, their successors are distinct multiples of $2p$, so their reciprocal sum is at most $(2p-1)^{-1}+(4p-1)^{-1}$. The two other rows contribute $O(p^{-2})$. Hence $\log A<d\log(1+1/p)$, giving the smooth-shift contradiction with shift 1.

Suppose only $s$ returns, and write $s+1=2^cJp^v$ with $v\ge1$ and $t+1$ of fixed odd part. If $t\ge3p$ then the same comparison applies since $1/s+1/t\le1/(2p-1)+1/(3p)$. Otherwise reduction of $\Phi+H=Bst$ modulo $p$ gives $Bt+H+1=jp$ with $j$ positive and polylogarithmic in $p$. Consequently

$$
 j(p+1)-B(t+1)=j+H+1-B.
$$

If the right side is nonzero, the ratio of the two left-hand terms differs from one by $O((\log p)^{O(1)}/p)$. Apart from the factor $j$, the terms have fixed prime support. The logarithm of $j$ has height $O(\log T)$, the remaining coefficients are $O(T)$, and Matveev's lower bound contradicts this small nonzero difference. Thus $j=B-H-1$ and $j(p+1)=B(t+1)$. Now $j$ also has fixed prime support, and $B-j=H+1$ is a fixed two-variable unit equation. Therefore $j,B$ can be taken constant. The integer $j$ is positive even, and $j/B\ge1/3$: for $H=1$ positivity gives $B\ge4$, while for $H\ge3$ we have $B\ge2H$. Substitution gives

$$
 \Phi-1+jp=Bt(s+1).
$$

The left side is $(j-1)p\bmod p^2$ since $e\ge3$. Consequently $v=1$ eventually. Now $t=(j/B)(p+1)-1$ and $s\ge2p-1$. If $e\ge5$, $\log A\le(3+1/2+o(1))/p$ whereas $d=e-1\ge4$, giving the shift contradiction. If $e=3$, $s=(\Phi+H)/(Bt)\sim p/j$, incompatible with $s\ge2p-1$.

Finally suppose neither leaf returns. Set $S=s+1$, $U=t+1$ so $P,S,U$ have fixed prime support, and reorder so $S\le U$. The group identity gives

$$
 L=\log(BSU/P^{e-1})=\log A-e\log(1+1/p).
$$

If $L\ne0$, its fixed-support lower bound is $|L|\ge T^{-O(1)}$. Its absolute value is at most $O(e/p+1/s)$, forcing $s\le T^{O(1)}$. Then $t\gg p^{e-1}/(Bs)$ by $\Phi+H=Bst$, so $t>p^{3/2}$ eventually. Subtract $\log(S/s)$ from $L$. The resulting form is nonzero since the growing prime $s$ is absent from the fixed support. Its absolute value is $O(e/p)$, whereas its negative logarithm is at most $O((\log T)^2)$ by Matveev. Hence $L=0$ eventually. In particular $BSU=P^{e-1}$, and

$$
 B(S+U-1)=P^{e-1}-\Phi-H.
$$

For $e\ge5$, the right side is $eP^{e-2}(1+O(e/P))$ by the binomial expansion, uniformly since $e$ is polylogarithmic in $P$. It is strictly less than $eP^{e-2}$ for large $P$. Also $BS\le\sqrt{BP^{e-1}}$. Therefore $BU/(eP^{e-2})=1+O((\log p)^{O(1)}/p)$. A nonzero logarithm of this ratio would again have negative log modulus at most $O((\log T)^2)$: the only additional rational argument outside fixed support is $e$, of height $O(\log T)$. Equality is impossible because $BU\le B(S+U-1)<eP^{e-2}$.

When $e=3$, $B$ is bounded and may be fixed. The two equations give $BSU=P^2$ and $B(S+U)=3P+B-3-H$. The odd parts of $P,S,U$ are fixed. The ratios $S/P$ and $U/P$ have fixed product and bounded sum, hence lie in a compact interval of positive reals. Their possible dyadic values there are finite. On a subsequence the two ratios are constant, forcing $B=3+H$ and $B(S+U)=3P$. This contradicts $(S+U)^2\ge4SU$ since $B\ge4$. This excludes the fork below a single direct child for all return patterns.

## Three direct children with a return

Suppose $p^e+1=2^a F s t u$ and there is at least one return. By [reciprocity](erdos1052-k3-all-repeated-exclusion.md) the root and every returning leaf have dyadic cost one. Every returning leaf is therefore at least $2p-1$ and cannot divide $p+1$. Since the odd part of $p+1$ grows, some nonreturning leaf must divide $p+1$.

If two leaves return, the remaining leaf $t$ gives $p+1=2Kt$ with $K\mid F$. The integer $p+(2K+1)=2K(t+1)$ has fixed prime support. The two returning prime successors are distinct multiples of $2p$, so $\log A\le(2K+3/4+o(1))/p$. Apply the shift $2K+1$.

If one leaf $s$ returns and both other leaves divide $p+1$, then $p+1=2Ktu$ and $\Phi=(F/K)s$. Modulo $p$ this gives $p\mid F/K+1$, impossible. Otherwise suppose only $t$ divides $p+1$, put $p+1=2Kt$ and $H=F/K$. Then $\Phi=Hsu$ and $H u+1=jp$ for some positive even $j$. For $u\ge4p$, the reciprocal bound $\log A\le(2K+3/4+o(1))/p$ again gives the contradiction. For $u<4p$, fix the bounded integer $j$. Substituting for $p,t$ gives

$$
 j(p+2K+1)-H(u+1)=j(2K+1)-(H-1).
$$

The left side is the difference of two positive integers of fixed prime support tending to infinity. A nonzero fixed difference would bound them by the [unit equation theorem](https://arxiv.org/abs/1107.5756). Equality would make $H-1$ a positive multiple of $2K+1$. Here $H,K$ are powers of 3 with $HK\le27$. For $K=1$, $H-1$ cannot be a positive multiple of 3. For $K=3$ we have $H=1,3,9$, with $7\nmid H-1$ when $H>1$. For $K\ge9$ we have $H\le3$. Thus equality is impossible. The star with three returning leaves had no available divisor of $p+1$, so this exhausts every star with a return.

## Star without returns

Write $Q_i=x_i+1$ for the three leaf successors and let $I$ index the leaves dividing $P=p+1$. Then
$$P=U\prod_{i\in I}(Q_i-1),\qquad M=U\prod_{i\in I} Q_i,$$
where $U=2^aK$ with fixed $K\mid F$. The number $M$ and every $Q_i$ have fixed prime support. All three leaves cannot divide $P$, since then the growing quotient $\Phi=(p^e+1)/P$ would be bounded. In every case
$$L=\log(2^C F_*/M^e)=\log A-e\log(1+1/p)-e\sum_{i\in I}\log A(x_i).$$

We first show $L=0$ eventually. If it is nonzero, its fixed-support bound gives $-\log|L|=O(\log T)$. On the right each leaf has coefficient 1 or $1-e$, and the two terms at $p,p^e$ are $O(e/p)$. Therefore the least leaf has $\log x=O(\log T)$ unless $\log p=O(\log T)$ already. Subtract the exact term at that leaf. The remaining form is nonzero because the removed prime divides none of the other removed primes or their successors of fixed support. After any nonempty prefix of removals this argument still applies. By induction the logarithm of each removed row is bounded by a fixed power of $\log T$: Matveev multiplies the preceding bounds on the heights of the removed rational arguments and a factor $O(\log T)$, and the remaining absolute value is at most $O(e/p+e/x)$ with $x$ the least remaining leaf. Once all leaves have been removed, the remaining upper bound is $O(e/p)$. This contradicts $T\le(\log p)^{O(1)}$. Thus, putting $W=\prod_{i\in I}(1-1/Q_i)$, we have the exact identity
$$\prod_{i=1}^3(1-1/Q_i)=(W-1/M)^e+1/M^e.$$

We use a dyadic gap observation. For fixed positive rationals $k_i$ and a fixed number of terms, any positive difference $a/b-\sum_i k_i2^{m_i}$ with $a,b$ positive integers and $m_i$ integers is at least $(2+b)^{-O(1)}$ up to a fixed factor. For a proof, clear the fixed denominators. A positive residual target before adding any terms is at least the reciprocal of its denominator. If the total of the remaining terms is less than half that residual, stop. Otherwise one term is at least the residual divided by twice the number of terms. Its denominator is consequently at most a fixed multiple of the current target denominator, because its numerator before applying the power of two is fixed. Subtract this term and repeat. All residual denominators grow at most quadratically at each of a fixed number of steps. Positivity holds throughout.

If $I$ is empty, put $V=P=M$. If $I=\{1\}$, put $V=Q_1$. In these two cases $W-1/M=1-D/V$ with $D=1$ and $D=1+1/U$ respectively. Define $\alpha_i=V/Q_i$, each a fixed rational times an integral power of two. Each $\alpha_i\le eD$ by the exact identity and Bernoulli's inequality. When $V$ exceeds any needed fixed power of $e$, expansion gives $\sum_i\alpha_i=eD+O(e^2/V)$. The sum is strictly below $eD$: otherwise AM-GM bounds the product by $(1-eD/(3V))^3\le(1-D/V)^e$ using $e\ge3$ and Bernoulli (or concavity of the logarithm). This contradicts the positive correction $M^{-e}$. For empty $I$, $V=P$ dominates every fixed power of $e$ and the dyadic gap with $b=1$ excludes the case. For singleton $I$, the same argument applies whenever $U=O(e+1)$, since $b\le U$ and $V=1+P/U$ dominates every fixed power of $e$.

If $|I|=2$, let $x_j$ be the remaining leaf. From the root identity $\Phi=(F/K)x_j$, so $x_j\gg p^{e-1}$. The equality $L=0$ gives
$$\log A(p^e)+\log A(x_j)=e\log(1+1/p)+(e-1)\sum_{i\in I}\log A(x_i),$$
which is impossible by comparison with $e\log(1+1/p)$.

It remains to examine $I=\{1\}$ with $U$ large. Put $H=F/K$, and order the remaining leaves so $Q_2\le Q_3$. Then $\Phi=H(Q_2-1)(Q_3-1)$. Reduction modulo the smallest of the dyadic parts of $U,Q_2,Q_3$ gives $e\equiv H$, since $p\equiv-1$ modulo that power of two. If $e\ne H$, then either $U=O(e+1)$ or $Q_2=O(e+1)$ (fixed odd parts). The former was treated above. In the latter, $\alpha_2\le eD$ gives $Q_1=O((e+1)^2)$, whereas $Q_3\gg p^{e-1}/Q_2$. Taking logarithms of the exact product identity gives
$$\log(1-1/Q_2)-(e-1)\log(1-1/Q_1)=O(e/p+1/Q_3).$$
Indeed $W-1/M=(1-1/Q_1)p/(p+1)$, and adding $M^{-e}$ changes its logarithmic power by $\log(1+p^{-e})$. The form on the left is nonzero because $Q_1-1,Q_2-1$ are distinct growing primes outside the fixed support. Its two arguments have heights $O(\log T)$, contradicting Matveev's lower bound.

Finally $e=H$ is fixed, and we may assume $U\to\infty$. The dyadic quantities $\alpha_2,\alpha_3$ stay bounded, and $\alpha_2+\alpha_3\to e-1$. On a subsequence each is constant or tends to zero. If both were constant positive, $\Phi\asymp Q_1^2$ would contradict $\Phi\asymp p^{e-1}$ since $e\ge3$ and $Q_1=o(p)$. Hence $\alpha_2=e-1$ and $\alpha_3\to0$. Put $y=1/Q_1$ and $z=1/Q_3$. Then $z=O(Q_1/p^{e-1})=O(y/U^2)$. The identity becomes
$$(1-y)(1-(e-1)y)(1-z)=(1-y-y/U)^e+(y/U)^e.$$
Expanding at $y=0$ gives
$$e y/U=\bigl({e\choose2}-(e-1)+o(1)\bigr)y^2+O(y/U^2).$$
Consequently $Q_1/U\to (e-1)(e-2)/(2e)>0$. This ratio, a fixed rational times a power of two, must become constant. Thus $p=U(Q_1-1)-1$ is a fixed polynomial in $Q_1$ over the rationals. Since $Q_2=Q_1/(e-1)$, the unbounded integer $Q_2-1$ divides $\Phi_e(p)$, where $\Phi_e(X)=(X^e+1)/(X+1)$ denotes the alternating polynomial. Clearing fixed coefficient denominators and reducing modulo $Q_2-1$ now forces $\Phi_e(p(e-1))=0$, with $p(e-1)$ the value of the fixed polynomial at $Q_1=e-1$. The alternating polynomial is positive on the real line for odd $e$, including value $e$ at $-1$. This contradiction excludes the last no-return star.

## Two direct children with one grandchild

Write $P=p+1$, let $q,r$ be the direct children, and let $t$ be the child of $q$. The row equations are
$$p^e+1=2^a Fqr,\qquad q+1=A_1 t p^u,\qquad r+1=A_2 p^v,\qquad t+1=A_3 p^w.$$
Each $A_i$ is a power of two times a fixed odd factor. At most one of $q,r$ divides $P$: if both did, $(p^e+1)/P$ would divide the fixed $F$. When one divides $P$, write $P=Uq$ or $P=Ur$, with $U=2^aK$, $K\mid F$, and set $H=F/K$. The alternating quotient $\Phi=(p^e+1)/P$ is then $H$ times the other direct child, which consequently is $\gg p^{e-1}$. As before $\Phi\equiv1\pmod p$ and $\Phi\equiv e\pmod {2^a}$.

The following use of the fixed-support logarithmic argument also applies if a leaf returns. Write $d=e-u-v-w\ge1$ and let $M$ have fixed prime support. In the applications below, $M/P$ is a product of specified abundances of simple rows (possibly the empty product). We claim $2^C F_*=M^d$ whenever the resulting coefficients permit the following removals. Otherwise the logarithm of the ratio is a nonzero fixed-support form, and its right side is a sum of the four physical log abundances, minus $d\log(1+1/p)$ and $d\log(M/P)$. Remove the terms of nonzero coefficient at simple primes in increasing order as in the no-return star. At any removal the largest removed prime is absent from fixed support and cannot divide the successor of a smaller removed prime: each such successor is even and is strictly less than twice the larger prime. Thus its denominator gives a nonzero coefficient in the remaining form. Its own successor is coprime to this same prime. Induction as in the star shows that either every removed log height is at most a fixed power of $\log T$ or $\log p$ itself already has such a bound. After all relevant simple rows have been removed the remainder is $O(e/p)$, giving the contradiction. A returning leaf introduces $\log p$ when its abundance is expanded. In the one application involving a return we stop before that removal, since that leaf is at least $2p-1$ and its abundance term is already $O(1/p)$. All uses below satisfy these sign and support conditions.

**If $q\mid P$.** Both $q$ and $t$ are smaller than $p$, and their even successors cannot return a copy of $p$. Also $Hr=\Phi\equiv1\pmod p$ precludes a return from $r$. Now $M=UA_1(t+1)=P A(q)A(t)$ has fixed support. The logarithmic argument with $d=e$ gives
$$\log A(p^e)+\log A(r)=e\log(1+1/p)+(e-1)(\log A(q)+\log A(t)).$$
Since $r=\Phi/H\gg p^{e-1}$, the left side is $O(p^{-2})$, and the right side is at least $e\log(1+1/p)$. This excludes the case.

**If $r\mid P$.** Here $r<p$ and cannot return, and $Hq=\Phi\equiv1\pmod p$ rules out a return from $q$. Reduction modulo the smaller of the dyadic parts of $U$ and $A_1$ gives $e\equiv-H$: indeed $q\equiv-1$ there and $Hq\equiv e$. Hence at least one of $U,A_1$ is $O(e+H)$. If $t$ returns then $H(q+1)\equiv H+1\equiv-HA_1\pmod p$. This is impossible when $A_1=O(e+H)$, because $0<HA_1+H+1<p$ eventually. If $U=O(e+H)$, the smooth shift $M=U(r+1)=p+1+U$ gives
$$\log A\le (U+1/2)/p+O_F((1+U)^2/p^2)<d\log(1+(1+U)/p).$$
Here $t\ge2p-1$, $q\gg p^{e-1}$, and $1/r=U/P$. The smooth-shift comparison excludes this return.

Now all three returns are zero and $M=P A(r)$, so $M^e=2^CF_*$ by the logarithmic argument. If $A_1=O(e+H)$ then $q,t\gg p^{e-1}/(1+e)$ and the equality would imply
$$\log A(p^e)+\log A(q)+\log A(t)=e\log(1+1/p)+(e-1)\log A(r),$$
which is impossible by size. Otherwise $U=O(e+H)$. Put $B=1+U$ and $\alpha_x=M/(x+1)$ for $x=q,r,t$. Cancelling the group abundance gives
$$\prod_{x=q,r,t}(1-\alpha_x/M)=(1-B/M)^e+M^{-e}.$$
Each $\alpha_x\le eB$, and AM-GM and Bernoulli give $\sum_x\alpha_x<eB$, exactly as in the no-return star. Expansion then gives $\sum_x\alpha_x=eB+O((1+eB)^2/M)$. Since $\alpha_r=U$ and $\alpha_q=O(1/p)$, the quantity $eB-U-\alpha_t$ is positive and tends to zero. But $eB-U$ is an integer and $\alpha_t=M/(t+1)$ is a fixed rational times an integral power of two. This violates the dyadic gap observation.

**If neither child divides $P$.** Here $P=2^a K$ has fixed odd part and $a\to\infty$. The root is high, so neither direct child can return by reciprocity. Only $t$ might return. For $M=P$, the logarithmic argument gives $P^d=2^CF_*$ with $d=e-w$. If $w>0$ the two rows $q,t$ exceed $2p-2$, so only the term at the pure leaf $r$ could require removal before reaching the contradiction. Cancellation gives
$$\prod_{x=q,r,t}\frac{x}{x+1}=(1-1/P)^d(1+p^{-e}).$$
Put $\alpha=P/(r+1)$, a fixed rational times a power of two. If $w=0$, the product at $q,t$ telescopes to $q/[A_1(t+1)]=1-(1+1/A_1)/(t+1)$. Thus the left side is $(1-\alpha/P)(1-\beta/P)$ with $\beta=P/(t+1)+P/[A_1(t+1)]$, a sum of two positive dyadic terms with fixed rational multipliers. Each of $\alpha,\beta$ is at most $e$. Since $d=e\ge3$, AM-GM and Bernoulli force $\alpha+\beta<e$. Expansion gives $e-\alpha-\beta=O(e^2/P)$, contradicting the dyadic gap.

If $w\ge1$, put $b=1/A_3$, $c=1/(A_1A_3)$. Telescoping now gives $qt/[(q+1)(t+1)]=1-(b+c)/p^w$. For $w=1$, multiplying the cancelled identity by $1-1/P$ yields
$$(1-\alpha/P)(1-(1+b+c)/P)=(1-1/P)^{d+1}(1+p^{-e}).$$
Since $d+1=e\ge3$, the same argument gives $0<d-\alpha-b-c=O(e^2/P)$, again contradicting the dyadic gap. Finally if $w\ge2$, the terminal correction $(b+c)/p^w$ is $O(p^{-2})$. Positivity and Bernoulli give $\alpha<d$: otherwise even the first factor is at most $1-d/P\le(1-1/P)^d$. Expansion then gives $d-\alpha=O((1+e)^2/P)$, contradicting the gap for a single dyadic term.

This excludes the asymmetric fork. Together with the star, the fork below a single direct child and the [single-chain argument](erdos1052-terminal-cost-simple-chain.md#odd-repeated-exponent-at-any-fixed-chain-length), this excludes every width-six limit with one growing odd-exponent repeated prime power and three growing simple rows. The cases with other repeated supports remain separate.
