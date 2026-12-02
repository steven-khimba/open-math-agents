# The leading square class for a single return

Consider the [even growing fork with one return](erdos1052-even-fork-return-height.md), with prime $p\to\infty$, exponent $e=2^a\to\infty$, and fixed positive odd $G,H,J$. Write $A=4G$, $B=H2^c$, $P=p^v$, $s=BP-1$ and $t=J2^d-1$. The row equations give

$$p^e+3=A(BP-1)(J2^d-1).$$

The earlier result gives $v=O(\log(2e))$, $e\le(\log p)^{O(1)}$, and $c\le a+\log_2(p+1)+O(1)$, since $c$ is fixed if $G>1$ and is the smaller cost if $G=1$. We prove that $v$ even and $GHJ$ square cannot hold on an infinite subsequence. This exclusion allows arbitrary fixed exterior, including $G=1$.

## The rational leading square root

Both growing prime leaves $s,t$ divide $p^e+3$ and eventually differ from 3. Since $e$ is even, $-3$ is a square modulo each leaf, so $s\equiv t\equiv1\pmod3$ by quadratic reciprocity. Also $G\equiv1\pmod3$ from $p^e+3=4Gst$. If $v$ is even, then $H2^c\equiv J2^d\equiv-1\pmod3$. If $GHJ$ is a square, these identities imply $c+d$ even. Thus the rational square-root condition for $ABJP2^d$ is equivalent, for sufficiently large $p$, to $v$ even and $GHJ$ square.

Assume this condition and write $\lambda=\sqrt{ABJP2^d}\in\mathbb Z$. Set $y=p^{e/2}$, $z=(BP)^{-1}$, $m=e/v$ and $b=\log B/\log P$. We have $m\to\infty$ and $b\le1/2+o(1)$, since $v\ge2$ and $a=O(\log\log p)$. The exact identity gives

$$
\frac{y^2}{\lambda^2}=(1-z)(1-(J2^d)^{-1})-\frac{3}{ABJP2^d},
\qquad
\frac y\lambda=\sqrt{1-z}+O(2^{-d}),
\qquad
d\log2=(m-1-b)\log P+O(1).
$$

Take $h=\lfloor11m/20\rfloor$ and $j=\lfloor m/10\rfloor$. By [Corvaja and Zannier, Lemmas 2.4 and 2.5](https://doi.org/10.5802/aif.2774), there are integral polynomials $U,V$ of degrees $j,h$ with coefficient magnitudes bounded by $4^{4(h+j)}$, and $U-(1-z)^{1/2}V$ vanishes to order $h+j+1$ at zero. The neighbouring pair with degrees $j+1,h+1$ has a cross determinant equal to a nonzero constant times $z^{h+j+1}$ for the starting degrees. At least one of the pairs has $yV(z)-\lambda U(z)\ne0$. Continue with that pair, using $j,h$ for its actual degrees. For $0<z<1/2$, the coefficient magnitude bound and the absolutely convergent binomial series give

$$
|yV(z)-\lambda U(z)|\le y\exp(O(h+j))\bigl(2^{-d}+z^{h+j+1}\bigr).
$$

Multiply by $M=B^h P^{j-1/2}$, an integer because $v$ is even. The product $M\lambda U(z)$ is integral since $h\ge j$ and $\lambda/P^{1/2}$ is an integer. Also $MyV(z)$ is integral because $m/2+j-1/2\ge h$ for sufficiently large $m$. The latter inequality ensures that the powers of $p$ in $P^{j-1/2}y$ cancel the denominator $P^h$.

The term $My\exp(O(h+j))2^{-d}$ has logarithm in base $P$ at most

$$-m/2+j+bh+O(1)+o(m)\le(-1/8+o(1))m.$$

The term $My\exp(O(h+j))z^{h+j+1}$ has logarithm in base $P$ at most

$$m/2-h-bj-3/2-b+o(m)\le(-1/20+o(1))m.$$

Both tend to zero in absolute value, contradicting the nonzero integer $M(yV(z)-\lambda U(z))$. The argument leaves odd $v$ and a nonsquare fixed product $GHJ$ open.

## Lower bounds and a fixed dyadic residue when $G>1$

Suppose $G>1$, so $c=\nu_2(G-1)$ and $B$ are fixed. Write $e=Lv+r$ with $0\le r<v$. Modulo $s$ we have $Bp^v=1$ and $p^e=-3$, so the positive integer $p^r+3B^L$ is divisible by $s$. This gives

$$3B^L\ge Bp^v-1-p^{v-1},\qquad e\ge\frac{v^2\log p}{\log B}-O_B(v).$$

In particular $e\gg_B\log p$. Thus any surviving family with $G>1$ needs the repeated exponent at least logarithmic in its prime base.

The bound $d\sim e\log_2p$ makes $t\equiv-1\pmod{2^a}$. Also $p^{2^a}\equiv1\pmod{2^{a+2}}$. Dividing the row equation by four gives $G(1-Bp^v)\equiv1\pmod{2^a}$. Hence, with the fixed odd rational $\zeta=(G-1)/(GB)$,

$$p^v\equiv\zeta\pmod{2^{a-c}}.$$

The odd rational $\zeta$ is strictly less than one. Therefore the valuation $\nu_2(p^v-1)$ is exactly the fixed number $\nu_2(\zeta-1)$ for sufficiently large $a$. If $v$ is even, dyadic lifting gives $\nu_2(v)+\nu_2(p^2-1)-1=\nu_2(\zeta-1)$. For example, even $v$ is impossible whenever $\zeta\not\equiv1\pmod8$, independently of the square class of $GHJ$.
