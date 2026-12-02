# Two singleton even donors cannot have the same recipient

Take the [zero-high three-repeat configuration](erdos1052-width8-zero-high-least-base.md). Let $b^f$ be the even row at the least repeated base, let $c^g$ be the other even row, and let $a^e$ be the odd row that supplies the high simple row $s$. Suppose both even rows have sole odd recipient $a$. This topology is impossible.

The [singleton least-base argument](erdos1052-width8-zero-high-singleton-even.md) applies independently of the exponent at $c$, so $b^f+1=2a$. Write $c^g+1=2a^h$. Since $h=1$ would give $c^g=b^f$ with distinct bases, we have $h>1$. [Cohn's lemma](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FC63F15647E84273C77B910D003C0192/S0017089500031207a.pdf/perfect_pell_powers.pdf#page=1) on $X^2+1=2Y^h$ gives $h=2$ or $(c,g,a,h)=(239,2,13,4)$. In the exceptional case the first equation gives $b^f=25$, so $b=5$, whereas $a+1=14$ has the missing odd factor 7. Indeed $s\ge8191$ by the fixed-cost screen. The odd $e$ makes $a+1$ divide the successor at $a$, so the exception fails closure.

If $h=2$ then $g=2$, since $g$ is a power of two and $g\ge4$ would give $X^4+1=2a^2$ with $X>1$. This quartic is ruled out by Fermat's right-triangle theorem: $a^4-X^4=(a^2-1)^2$, so the triangle with legs $a^4-X^4$ and $2a^2X^2$ would have square area. [Yamada, Lemma 2.4](https://publikacio.uni-eszterhazy.hu/3296/1/AMI_47_from211to218.pdf#page=5) We have obtained
\[
 b^f+1=2a,\qquad c^2+1=2a^2,
\]
in particular $c>a$.

If $s\mid a+1$, write $a+1=2sR_0$. With $U$ the odd output from $s$ and $A_R$ the repeated rows' abundance product, the [simple-cancellation identity](erdos1052-width8-zero-high-least-base.md) gives
\[
 Z=4(a+1)-R_0DU=4(a+1)(1-1/A_R).
\]
The term from $b^f$ alone gives $Z>2$. The full product inequality gives
\[
 Z\le2+\frac2a+\frac{4(a+1)}{a^3+1}+\frac{2(a+1)}{a^2}<3,
\]
since $a\ge2s-1\ge16381$. Thus $s$ is outside the baseline. Since $c>a$, the odd baseline has only possible factor $b$. It is nontrivial because $a^e$ is odd and low. In $a+1=(b^f+3)/2$ this forces $b=3$ and gives exactly one copy of 3 by valuation. Hence $a=5,f=2$ and $c=7$.

The order of 5 modulo 7 is six. If $a^e$ supplied 7, then $3\mid e$. For each divisor of $e$ greater than one there is a distinct primitive recipient outside the baseline of $a=5$. The only such recipients could be $s$ and 7. Thus $e=3$ or $e=9$. At 9 the valuation of $5^9+1$ at 3 is three, exceeding the demand $f=2$. At 3 the odd factors of $5^3+1$ are all 3 and 7, so there is no simple recipient $s\ge8191$. Therefore 7 is absent from the successor at $a$.

The only nonbaseline odd factor is now $s$, and the 3-valuation is one since $3\nmid e$. Thus $s=(5^e+1)/6$. For odd $e$, $5^e+7\equiv4\pmod8$, so $s+1=(5^e+7)/6$ has dyadic cost one. This contradicts the high cost of the simple row.
