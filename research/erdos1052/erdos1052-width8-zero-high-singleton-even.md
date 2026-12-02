# The least even row must branch in the one-even zero-high case

Take the [zero-high three-repeat configuration](erdos1052-width8-zero-high-least-base.md). Let $b^f$ be the even row at the least repeated base, let $a^e$ be the odd row that supplies the high simple row $s$, and let $c^g$ be the other repeated row. Suppose $g$ is odd, so $b^f$ is the only even repeated row. Then $b^f$ has both $a$ and $c$ as odd recipients.

The simple row satisfies $s\ge8191$ by the fixed-cost screen. Its unique supplier is $a^e$, and the [high-row reciprocity rule](erdos1052-k3-all-repeated-exclusion.md) prohibits a return from $s$ to $a$. The low odd row $c^g$ must have at least two odd recipients, one in the baseline $c+1$ and one outside it by Bang–Zsigmondy. They are necessarily $a,b$. Exactly one is in the baseline and $g$ is prime by the distinct higher primitive layers. In particular $a,c\equiv1\pmod4$.

Suppose $b^f$ has just one odd recipient $q\in\{a,c\}$, so $b^f+1=2q^h$. Then $f$ is a power of two by the primitive layers. [Cohn's classification](https://doi.org/10.1017/S0017089500031207) gives $h\le2$, since the exceptional $(b,f,q,h)=(239,2,13,4)$ violates $q>b$. If $h=2$, the [quartic classification](https://publikacio.uni-eszterhazy.hu/3296/1/AMI_47_from211to218.pdf#page=5) gives $f=2$. Then $2q^2=b^2+1$ contradicts $q>b$. Thus $h=1$ and
\[
 b^f=2q-1.
\]

In either orientation, the baseline at $c$ must be $c+1=2b^r$ for some $r>0$. Indeed, if $c+1$ is supported on $a$, then $c\ge2a-1$ and the alternating quotient $H_g(c)=(c^g+1)/(c+1)$ is $b^v a^\epsilon$ with $v\le f$ and $\epsilon\in\{0,1\}$ by lifting at $a$ (the extra factor occurs only when $g=a$). If $\epsilon=0$ then $b^v\ge c^2-c+1>2c-1$. If $\epsilon=1$ then $g=a\ge5$ and $b^v>c^{g-2}/a\ge 2c^3/(c+1)>2c-1$. This exceeds $b^f$ when $q=c$, and also when $q=a$ since $c\ge2a-1$. Therefore there is an odd factor $b$ in the baseline, and its sole odd support is as claimed.

## The singleton recipient is $c$

Now $c+1=(b^f+3)/2$ is divisible by $b$, so $b=3$. The valuation of $3^f+3$ at 3 is one, forcing $c+1=6$, $c=5$, and $f=2$. The alternating quotient at $c=5$ supplies $a$, apart from the extra 3 at $g=3$ by lifting. At $g=3$ the quotient is $21$, giving $a=7$ and contradicting $a\equiv1\pmod4$. At $g\ge5$ the quotient is exactly a power of $a$. [Bennett and Levin, Proposition 1](https://arxiv.org/pdf/1312.4037) rules out an exponent greater than one at negative argument $-5$, so
\[
 a=\frac{5^g+1}{6}\ge521.
\]
Only $c$ supplies $a$, to exponent one, so the fixed input $D$ includes $a^{e-1}\ge a^2$. If $d=v_2(s+1)$, the fixed balance implies $D<2^{d+3}$, giving $s\ge2^d-1>a$. Hence $s$ cannot divide $a+1$. The baseline at $a$ has only possible odd factors 3 and 5, but $a+1=(5^g+7)/6\equiv2\pmod5$, and at most one copy of 3 remains after the baseline of $c$ fills one of the two. This would give $a+1\le6$, impossible.

## The singleton recipient is $a$

Here $b^f+1=2a$. If $s$ divides $a+1$, write $a+1=2s R_0$ with $R_0$ an odd integer. With $U$ the odd output from $s$ and $A_R$ the repeated rows' abundance product, the [simple-cancellation identity](erdos1052-width8-zero-high-least-base.md) gives the integer
\[
 Z=4(a+1)-R_0 D U=4(a+1)(1-1/A_R).
\]
The term from $b^f$ alone gives $Z>4(a+1)/(b^f+1)=2+2/a>2$. As $c^g+1$ contains both $a,b$, the product inequality gives
\[
 Z\le2+\frac2a+\frac{4(a+1)}{a^3+1}+\frac{2(a+1)}{ab}.
\]
This is below three for $b\ge5$ and $a\ge13$, and also for $b=3$ and $a\ge41$. In the remaining case $b=3,a=5,f=2$, the formula $c+1=2\cdot3^r$ with $r\le f$ and $c\ne a$ gives $c=17$, so the upper bound with $4(a+1)/(17^3+1)$ for the last term is again below three. There is no integer $Z$ between two and three.

Thus $s$ is outside the baseline. For $b\ne3$, the identity $a+1=(b^f+3)/2$ shows that its only possible odd baseline factor is $c$. The baseline already has cost one and is nontrivial, so $b^f+3=4c^\beta$ with $\beta>0$. Even $\beta$ would give two positive integers of product three by difference of squares and force $b^{f/2}=1$. At odd $\beta>1$, the only possible $X^2+3=4Y^\beta$ with $3\nmid X$ has $(X,Y,\beta)=(37,7,3)$, contrary to $c\equiv1\pmod4$. [Chakraborty, Hoque and Sharma, Proposition 3.1](https://arxiv.org/pdf/1812.11874) Thus $\beta=1$ and $b^f+7=8b^r$ by $c+1=2b^r$. This forces $b=7$, $r=1$ by valuation, $f=2$ and $a=25$, which is composite.

For $b=3$, the baseline at $a$ contains one copy of 3 and $(3^{f-1}+1)/4=c^\beta$ with $\beta\ge0$. At $f=2$ there is only one further copy available for $c+1=2\cdot3^r$, giving $c=5=a$. At $f\ge4$ the alternating quotient at negative base $-3$ is greater than one, and Bennett and Levin force $\beta=1$. Then $c+1=2\cdot3^r$ would give $3^{f-1}+5=8\cdot3^r$, impossible modulo 3.

Both possible single recipients of $b^f$ are therefore excluded. In this one-even case the two other repeated bases must both receive from $b^f$.
