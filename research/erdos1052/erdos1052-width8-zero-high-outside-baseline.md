# The high simple row lies outside the zero-high donor baseline

Take the [zero-high three-repeat configuration](erdos1052-width8-zero-high-least-base.md). Let $b^f$ be the even row at the least repeated base, let $a^e$ be the odd row that supplies the high simple row $s$, and let $c^g$ be the other repeated row. Then $s\nmid a+1$.

The [singleton exclusions](erdos1052-width8-zero-high-even-singleton-chains.md) leave a branching even row. Write $A=a^e,B=b^f,C=c^g$ for the repeated values. If $s\mid a+1$, put $a+1=2sR_0$. Then $a\ge16381$ since $s\ge8191$, and the [simple-cancellation identity](erdos1052-width8-zero-high-least-base.md) gives a positive integer
\[
 Z=4(a+1)-R_0DU
  =4(a+1)\left(1-\frac{A}{A+1}\frac{B}{B+1}\frac{C}{C+1}\right).
\]
Here $D$ is the fixed input and $U$ is the odd output from $s$. In particular the contribution from $A$ when expanding the product is always below $5/a^2$. The full gap is at most the sum of the three contributions $4(a+1)/(A+1)$, $4(a+1)/(B+1)$ and $4(a+1)/(C+1)$.

## Two branching rows or a singleton into $a$

If both $b$ and $c$ branch, write $B+1=2a^i c^j$ and $C+1=2a^u b^v$ with $i,j,u,v>0$. Then
\[
 Z<5/a^2+2(1+1/a)(1/b+1/c).
\]
When both are even, each receives from the other even row, so $b,c\equiv1\pmod4$ and $Z<1$. When $c^g$ is odd, $c\equiv1\pmod4$ as it is low. Then $Z<1$ unless $b=3,c=5$. In that case $c$ has baseline $c+1=6$, and the higher primitive recipient is $a$. The exponent $g$ is prime by the distinct higher primitive layers. The case $g=3$ gives $a=7$ and is excluded, so the alternating quotient $(5^g+1)/6$ is a power of $a$. [Bennett and Levin, Proposition 1](https://arxiv.org/pdf/1312.4037) rules out a higher power at negative argument $-5$, giving $C+1=6a$. If $i\ge2$ or $j\ge2$, the three contributions again give $Z<1$. At $i=j=1$, the $B,C$ factors alone give
\[
 Z>4(a+1)\left(\frac{1}{6a}+\frac{1}{10a}-\frac{1}{60a^2}\right)>16/15,
\]
while the three-term upper estimate gives $Z<2$. Thus the branching pair is impossible in either parity.

Now suppose one even row branches and the other even row sends only to $a$. The receiving valuation from the singleton is at most two by [Cohn's lemma](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FC63F15647E84273C77B910D003C0192/S0017089500031207a.pdf/perfect_pell_powers.pdf#page=1), since its exception would make $a=13$. If that valuation is two, the contributions from the singleton and branching rows are at most $2(a+1)/a^2$ and $2(a+1)/(3a)$, so $Z<1$. If it is one, the singleton term alone gives $Z>2$, whereas the other terms put $Z$ below three. This rules out a singleton even row sending only to $a$.

## The branching least row receives from the singleton

Suppose $b$ branches, and the even row $c$ sends only to $b$. Since $c>b$, receiving valuation one at $b$ is impossible. Cohn gives $c^2+1=2N$ with $N=b^2$ (valuation two and the [quartic argument](erdos1052-width8-zero-high-even-common-recipient.md)) or with $N=b^4$ and $(b,c)=(13,239)$. Hence $g=2$, and write $B+1=2a^i c^j$ with $i>0$ and $j\in\{1,2\}$ by capacity at $c$.

In the ordinary case $N=b^2$, the exponent $f$ cannot be two, since this would give $c^2+3=4a^i c^j$ and hence $c\mid3$. Thus $B\ge N^2$. If $a\le N/3$, the upper bound $2(a+1)/N+4(a+1)/N^2+5/a^2$ is below one, since $b\ge5$ (it receives from an even row). We obtain $a>N/3$ also in the exception $N=13^4$, by $a\ge16381$.

Expand the gap in the order $C,B,A$:
\[
 Z=\frac{2(a+1)}N+\frac{4(a+1)C}{(C+1)(B+1)}+E,\qquad
 0<E<5/a^2 .
\]
If $i\ge2$, the second term is at most $2(a+1)/(a^2c)$. The last two terms sum to less than $1/N$: for $N\ge169$, multiply by $N$ and bound them by $7/c+45/N<1$ using $c^2=2N-1$. For $N<169$ the same comparison follows from $a\ge16381$ and $c\ge3$. Then $Z$ is strictly less than $1/N$ above a rational number of denominator dividing $N$, which excludes its integrality.

If $i=1$, use $C=c^2$ to write instead
\[
 Z=\frac{2(a+1)+c^{2-j}}N+\frac{c^{2-j}}{aN}+E.
\]
The remaining terms also sum to less than $1/N$: after multiplication by $N$ they are below $3\sqrt{2/N}+45/N<1$ for $N\ge169$, and $c<19$ and $a\ge16381$ give the small-$N$ comparison. This rules out the topology.

## The singleton least row supplies the branching row

The remaining possibility is $B+1=2c$ by the singleton least-base restriction, and $C+1=2a^u b^v$ with $u,v>0$ and $v\le f$. Now $b\ge5$ because it receives from an even row, and $f$ is a power of two. The gap is
\[
 Z=\frac{2(a+1)}c+\frac{4(a+1)B}{(B+1)(C+1)}+E,\qquad
 0<E<5/a^2 .
\]
We have $a\ge c/4$: otherwise $c>4a\ge65524$ and the middle term is below $4(a+1)/c^2$ since $C\ge c^2$, giving $Z<1$.

Take $u\ge2$. The middle term is at most $2(a+1)/(a^2 b^v)$. If $b^v\ge13$, the last two terms sum to less than $1/c$. For $c\ge256$ this follows after multiplication by $c$ from
\[
 8(1+1/16381)/13+80/c<1.
\]
For $c<256$ use $a\ge16381$ directly. The resulting gap above $2(a+1)/c$ excludes an integer as before. The only other possibility is $b=5,v=1$ because $b\equiv1\pmod4$. Now $c=(5^f+1)/2\equiv3\pmod5$, so $c^g\equiv-1\pmod5$ gives $g\equiv2\pmod4$. If $g>2$, the higher primitive layers force $g=2\ell$ for an odd prime $\ell$, with at least one recipient outside $c^2+1$. The baseline already contains 5, so it can contain only 5 and has valuation one there. This would give $c^2+1=10$, impossible. If $g=2$, the equation $c^2+1=10a^u$ with $u\ge2$ gives $c>3a$. The bound for $Z$ by the three contributions now gives $Z<1$.

Finally take $u=1$. Expanding the middle term using $2ab^v=c^g+1$ gives the exact equation
\[
 b^v Z = c^{g-1}+2+\frac{2b^v}{c}
         +\frac{2}{a}\left(1-\frac1{2c}\right)+b^v E .
\]
If $v<f$, then $2b^v/c<4/b\le4/5$. Also $b^v<2c/b\le8a/b$, so the last two terms are below $(2+40/b)/a\le10/a$. This places $b^v Z$ strictly between consecutive integers. If $v=f$ and $g\ge4$, then $2b^v/c=4-2/c$ and $a=(c^g+1)/(2b^f)>c^3/4$. The last two terms are below $8/c^3+160/c^5<2/c$. Again there is a gap strictly between consecutive integers. If $v=f,g=2$, reducing $4(c^2+1)$ modulo $b^f=2c-1$ shows $b^f\mid5$, impossible.

Thus no branching topology permits $s\mid a+1$. The remaining zero-high case has a branching even row and its high simple row outside the odd donor's baseline.
