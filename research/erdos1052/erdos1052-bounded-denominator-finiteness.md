# Finiteness of terminal components with bounded row denominator

Fix a positive integer $H$. There are finitely many sets of physical rows of terminal strongly connected components satisfying both of the following conditions.

1. Every physical row in the component is a repeated prime power.
2. For the least base $p$ in the component, the least positive integer $L_p$ clearing the denominators of row $p$ of the inverse valuation matrix is at most $H$.

The width may vary. In particular a bound on the determinant suffices, since the adjugate formula gives $L_p\mid\det M$. The conclusion concerns the component. The binary origin and other components can depend on additional data.

## A dyadic approximation at one base

Use the [valuation matrix identity](erdos1052-terminal-component-determinant.md) for a terminal component $S$. The group at each repeated base $q$ has dyadic cost $c_q$, abundance $A_q$, and at most $c_q$ physical rows. Write $a_q=(M^{-1})_{pq}$. These coefficients are positive by strong connectivity and the nonnegative inverse series. Let $X$ be the least value of a physical row in these groups. This part allows simple descendants. If $t=\sum_{q\in S}a_q c_q=m/h$ in lowest terms, the identity gives

$$
 0<t\log 2-\log p=\sum_{q\in S}a_q\log A_q<t/X,
 \qquad h\mid L_p.
$$

Here all logarithms are natural. Since $X\ge3$, we have $t<3\log p$. For every fixed $H$ and $\varepsilon>0$, whenever $h\le H$ and $p$ is sufficiently large in terms of $H,\varepsilon$, the inequality above implies $X<p^{1+\varepsilon}$.

Indeed, suppose along a sequence that $p\to\infty$ and $X\ge p^{1+\varepsilon}$. Write $m=hj+r$ with $0\le r<h$, and pass to a subsequence with $h,r$ fixed. Set $Q=2^j$ and $\alpha=2^{r/h}$. Then $\eta=\log(\alpha Q/p)$ satisfies $0<\eta<3\log(p)/p^{1+\varepsilon}$. In particular $Q$ is comparable to $p$, and

$$
 0<\alpha-p/Q=\alpha(1-e^{-\eta})<\alpha\eta<Q^{-1-\varepsilon/2}
$$

for sufficiently large $p$. The fraction $p/Q$ is reduced because $p$ is odd. If $r=0$, then $\alpha=1$ and the positive difference is at least $1/Q$. Otherwise $\alpha$ is an algebraic irrational by unique factorisation, since $m/h$ is reduced. Ridout's restricted-denominator approximation theorem gives only finitely many reduced fractions with denominator a power of two satisfying this last bound. This contradicts $Q\to\infty$. The threshold obtained this way is ineffective. [D. Ridout, *Rational approximations to algebraic numbers* (1957)](https://doi.org/10.1112/S0025579300001182)

When $p$ is the least repeated base and every physical row is repeated, $X\ge p^2$. Taking $\varepsilon=1/2$ bounds $p$ in terms of $H$. More generally, if $h$ stays bounded along components with growing least base $p$, a simple descendant of size below $p^{1+\varepsilon}$ is necessary for every fixed $0<\varepsilon<1$ and all sufficiently large $p$.

## From a bounded base to finitely many physical rows

This step also allows simple descendants. Suppose $p$ and $L_p$ are bounded. Set $u_q=L_pa_q$ and $b=\sum_q u_q c_q=L_pt$. The $u_q$ are positive integers and $1\le b<3L_p\log p$. Exponentiation gives

$$
 1<R=\frac{2^b}{p^{L_p}}=\prod_{q\in S} A_q^{u_q}.
$$

The possible targets $R$ form a finite set. Expand each $A_q$ into its physical factors $1+1/x$, each repeated $u_q$ times. The number of factors is at most $b$ because group $q$ has at most $c_q$ rows. Every physical row is represented, since $u_q\ge1$ throughout $S$.

For fixed $R>1$ and a fixed count $1\le N\le b$, sort the resulting integers $x_1\le\cdots\le x_N$. Then $R\le(1+1/x_1)^N$, so $x_1\le 1/(R^{1/N}-1)$. For each of its finitely many choices divide $R$ by $1+1/x_1$. With remaining factors this residual is strictly greater than one, and the same argument applies with $N-1$. Thus only finitely many lists occur. Combining this step with the bound on the least base proves the assertion. A bound on $h$ alone suffices for the approximation step. The factor count also uses control of $L_p$, which clears the whole inverse row.

## Allowing any fixed finite set of simple rows

Fix $H,T$ with $T\ge2$. Suppose $L=L_p\le H$ and let $X_T$ be the least physical row strictly above $T$, whenever such a row exists. For every $\varepsilon>0$ and all sufficiently large $p$ in terms of $H,T,\varepsilon$,

$$
 X_T<p^{1+\varepsilon}.
$$

Use the integral weights $u_q$ above. Form the rational number $W=2^b/\prod_{x\le T}(1+1/x)^{u_{q(x)}}$, where $q(x)$ is the origin of the physical row $x$. Its numerator and denominator have prime factors in the fixed set $S$ of primes at most $T+1$. The sum of the multiplicities of the frozen factors is at most $b$. Thus the logarithmic height of $W$ is $O_T(b)=O_{T,H}(\log p)$, by multiplying out the numerator and denominator. Removing the frozen factors from the exact identity gives

$$
 0<\eta=\log(W^{1/L}/p)<b/(L X_T).
$$

Suppose $X_T\ge p^{1+\varepsilon}$ on a sequence with $p\to\infty$. Pass to a subsequence with fixed $L$ and fixed residues of $v_s(W)$ modulo $L$ for every $s\in S$. Write $W^{1/L}=\alpha U/V$, where $U,V$ are coprime positive integers supported on $S$ and $\alpha$ is the fixed positive algebraic number obtained from the residue factors. Indeed, divide each signed valuation by $L$ with remainder in $[0,L-1]$. The height bound on $W$ gives $U,V\le p^{C}$ with fixed $C$. Also $U/V$ is comparable to $p$, and

$$
 0<\alpha-pV/U=\alpha(1-e^{-\eta})\ll_{T,H}\log p/p^{1+\varepsilon}.
$$

Apply the two-dimensional $S$-adic Subspace Theorem to the primitive integer pair $(pV,U)$, with $p>T+1$. At infinity take the independent forms $Y$ and $X-\alpha Y$. At each finite place $s\in S$ take $X,Y$. The finite-place product is exactly $1/(VU)$ because $p\notin S$. The product of all absolute values of the forms is consequently

$$
 \frac{U^2}{VU}\,|pV/U-\alpha|\ll_{T,H}\frac{\log p}{p^{\varepsilon}}.
$$

The height $\max(pV,U)$ is at most $p^{C+1}$ after increasing $C$ if necessary. Thus the product is less than the height to a fixed negative power for sufficiently large $p$. Schlickewei's theorem places the pairs on finitely many lines. Each line gives at most one ratio $pV/U$. Since each ratio has exactly the prime $p$ outside $S$ in its reduced numerator, the possible $p$ also form a finite set. This contradiction proves the assertion. The linear forms are independent for rational and irrational $\alpha$ alike. [H. P. Schlickewei, *On linear forms with algebraic coefficients and Diophantine equations* (1977)](https://www.sciencedirect.com/science/article/pii/0022314X77900737)

Take $p$ to be the least repeated base. For $p>T+1$ some physical row exceeds $T$ because $p^{e_p}\ge p^2$. With $0<\varepsilon<1$ every row in $(T,p^{1+\varepsilon})$ must be simple. Therefore if all eligible simple rows in these terminal components belong to any fixed finite set, choose $T$ above that set. A bound on $L_p$ now bounds $p$, and the rational enumeration above gives finitely many physical row sets, with unrestricted component width. The argument allows the weights of the frozen small rows to vary with the component.
