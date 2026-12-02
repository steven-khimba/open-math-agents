# The two even rows cannot both be singleton suppliers at zero high cost

Take the [zero-high three-repeat configuration](erdos1052-width8-zero-high-least-base.md). Let $b^f$ be the even row at the least repeated base, let $c^g$ be the other even row, and let $a^e$ be the odd row that supplies the high simple row $s$. Both even rows are assumed to have exactly one odd recipient. The [common recipient case](erdos1052-width8-zero-high-even-common-recipient.md) has already been excluded. The two even rows cannot supply only each other, because this would be a proper closed component. It remains to rule out the directed chains $b\to c\to a$ and $c\to b\to a$.

Write $A=a^e$, $B=b^f$, $C=c^g$. The [singleton least-base restriction](erdos1052-width8-zero-high-singleton-even.md) gives one copy of the sole recipient from $b^f$, so $B+1=2c$ or $B+1=2a$. For the other even row, [Cohn's lemma](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FC63F15647E84273C77B910D003C0192/S0017089500031207a.pdf/perfect_pell_powers.pdf#page=1) gives a receiving valuation one or two, apart from the row $239^2$ supplying four copies of 13. With valuation two, the exponent at $c$ is two by the [quartic argument](erdos1052-width8-zero-high-even-common-recipient.md).

We will use the following two integer gaps whenever $s$ lies in the baseline of $a$. Write $a+1=2sR_0$, and let $U$ be the odd output from $s$. The [simple-cancellation identity](erdos1052-width8-zero-high-least-base.md) gives
\[
 R_0DU=Y\,\frac{A}{A+1},\qquad
 Y=4(a+1)\left(1-\frac1{B+1}\right)\left(1-\frac1{C+1}\right).
\]
In each identity below $Y$ is positive, so replacing it by $YA/(A+1)$ decreases it by less than $4(a+1)/(a^3+1)$.

## The chain from $b$ through $c$ to $a$

Here $B+1=2c$. The Cohn exception would give $c=239$, requiring $b^f=477=9\cdot53$, which is impossible. Thus $C+1=2a$ or $2a^2$.

First suppose $s$ lies in the baseline. If $C+1=2a$, expanding $Y$ and using $2a=c^g+1$ gives
\[
 Y=4a+2-c^{g-1}-\frac2c-\frac2a+\frac1{ac}.
\]
It is below the integer $4a+2-c^{g-1}$ by less than $2/c+2/a$. Including $Y/(A+1)$ still gives a gap below one, since $c\ge5$ and $a\ge13$. This contradicts integrality of $R_0DU$.

If $C+1=2a^2$, put $Z=4(a+1)-R_0DU$. Its term from $B$ gives $Z>2(a+1)/c>1$ since $c^2=2a^2-1$. The upper bound
\[
 Z\le \frac{2(a+1)}c+\frac{2(a+1)}{a^2}+\frac{4(a+1)}{a^3+1}
\]
is below two, since $a\ge2s-1\ge16381$ and $c>7a/5$. Again this is impossible.

Thus $s$ lies outside the baseline. If $C+1=2a$, then $a+1=(c^g+3)/2$. Here $c>b\ge3$, so the only possible odd baseline factor is $b$. We obtain $c^g+3=4b^r$ with $r>0$. Even $r$ forces $c^{g/2}=1$ by difference of squares. Odd $r>1$ gives $(c,g,b,r)=(37,2,7,3)$ by the [classification of $X^2+3=4Y^r$](https://arxiv.org/pdf/1812.11874) (Proposition 3.1), but then $b^f=2c-1=73$. If $r=1$, the equation contradicts $c^g+3>4c>4b$.

With $C+1=2a^2$, we have $c>a+1$, so again the baseline has only possible factor $b$. Write $a+1=2b^r$. Substituting $a=2b^r-1$ and $c=(b^f+1)/2$ into $c^2+1=2a^2$ gives
\[
 b^{2f}+2b^f=32b^{2r}-32b^r+3 .
\]
Modulo $b$ this forces $b=3$. Modulo 9 it forces $r=1$, since $f\ge2$. Then $a=5,c=7$ and $b^f=13$, impossible.

## The chain from $c$ through $b$ to $a$

Here $B+1=2a$. The exponent transferred to $b$ cannot be one, since $c>b$ precludes $c^g=2b-1$. Thus either $C+1=2b^2$ or $(c,g,b)=(239,2,13)$ with $C+1=2b^4$. Write $C+1=2b^v$ for $v=2$ or 4. In the exceptional case $f=2$ would give $a=85$ composite. As $f$ is a power of two, we have $f\ge v$ in both cases.

If $s$ lies in the baseline, the formula for $Y$ and $2a=b^f+1$ give
\[
 Y=4a+2-b^{f-v}-\frac2{b^v}-\frac2a+\frac1{ab^v}.
\]
It is below the integer $4a+2-b^{f-v}$ by less than $2/b^v+2/a$. Since $b\ge3$, $v\ge2$ and $a\ge5$, including $Y/(A+1)$ still gives a gap below one, impossible.

Therefore $s$ is outside the baseline. The value $b=3$ would require $c^2=17$ in the ordinary case and is absent from the exception. Thus $b$ does not divide $a+1=(b^f+3)/2$, and the nontrivial odd baseline must use $c$ alone. The same classification applied to $b^f+3=4c^r$ gives $r=1$ since the odd higher-power exception would have $b=37>c=7$. Thus $c=(b^f+3)/4$.

The exception $b=13,c=239$ would now give $13\mid4\cdot239-3=953$, which fails. In the ordinary case $c^2=2b^2-1$ but $(b^f+3)/4>\sqrt2\,b$ for $b\ge7$, since $f\ge2$. Thus $b=5$, $c=7$, $f=2$ and $a=13$. Here $7^2+1=2\cdot5^2$ fills all demand at 5. The odd part of $a+1$ is 7, so the sole possible primitive recipient at $a$ is $s$ and $e$ is prime. Lifting gives
\[
 s=\frac{13^e+1}{14\cdot7^\epsilon},\qquad \epsilon=\mathbf 1_{e=7}.
\]
When $\epsilon=0$ the alternating quotient is $1\bmod4$, and when $e=7$ the simple value is $640291$, of dyadic cost two. Both contradict $d\ge13$.

This excludes both singleton chains. Together with the common-recipient case and the [one-even exclusion](erdos1052-width8-zero-high-singleton-even.md), it follows that every surviving zero-high fixed set has an even row supplying both other repeated bases.
