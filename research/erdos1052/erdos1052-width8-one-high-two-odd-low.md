# The one-high fixed triple cannot have two odd low rows

Take the [three-repeat fixed width-eight set](erdos1052-width8-three-repeats.md), with one high repeated row $c^f$ and two low odd repeated rows $a^e,b^g$. Their bases satisfy $a,b\equiv1\pmod4$ and $c\equiv3\pmod4$. There is one simple row $s$, supplied from within the fixed set. This case is impossible.

For clarity, write $H_j(x)=(x^j+1)/(x+1)$ for odd $j$. For any low odd row $x^j$ with two distinct odd recipients, the odd baseline has one of the recipients, and a primitive prime above the baseline needs the other. The distinct higher primitive layers then force $j$ prime. At the baseline prime the quotient has just the extra factor given by lifting if $j$ equals that prime. A pure power quotient $H_j(x)$ with odd $x>1$ and odd $j>1$ cannot be a square, by the negative-base square classification recalled in [Bennett and Levin, Proposition 1](https://arxiv.org/pdf/1312.4037). Also $H_j(x)\equiv1\pmod4$ if $x\equiv1\pmod4$.

## The high row supplies the simple row

The two low odd rows each need two odd recipients. Since $s$ already has its supplier, each sends to the other low base and to $c$. The baseline at each uses exactly one of those two recipients.

If both baselines use $c$, write $a+1=2c^r$ and $b+1=2c^t$. The possible extra factor $c$ in either alternating quotient is ruled out modulo 4. Thus $H_e(a)=b^i$ and $H_g(b)=a^j$ with $i,j$ odd by the square classification. Put $w=\min(r,t)$. Reducing modulo $c^w$ gives
\[
 e\equiv g\equiv-1\pmod{c^w},
\]
since all terms of each alternating sum are one in this modulus and the recipient bases are $-1$. As $e,g$ are positive odd exponents, each is at least $2c^w-1=\min(a,b)$. This contradicts the primitive order into the smaller of $a,b$.

The two low baselines cannot use each other, since each factor is smaller than its baseline base. The other arrangement, after interchange, has $a+1$ supported on $b$ and $b+1$ supported on $c$, so $c<b<a$. At $a$ the quotient is $H_e(a)=c^\ell b^\epsilon$, where $\epsilon=1$ only for $e=b$. Modulo 4 we obtain even $\ell>0$. With $\epsilon=0$ the quotient would be an impossible square, so $e=b$. The primitive recipient $c$ then has order $2b$ for base $a$, contradicting $c<b$.

## A low row supplies the simple row

Suppose $a$ supplies $s$. The low row at $b$ still needs two recipients and therefore sends to $a$ and $c$. By the [high-row reciprocity rule](erdos1052-k3-all-repeated-exclusion.md), $c$ cannot return to $b$. Since $s$ has a unique supplier and $c$ has no self-output, its sole recipient is $a$. Consequently $c$ is Mersenne and $H_f(c)=a^k$ for odd $k>0$. Reciprocity also prevents $a$ sending to $c$, so $a$ sends exactly to $b,s$.

If the baseline of $b$ uses $a$, then $a<b$. The equation is $H_g(b)=c^\ell a^\epsilon$ with $\ell$ positive even by reduction modulo 4. The square exclusion forces $\epsilon=1$ and $g=a$. The primitive order at $c$ gives $2a\mid c-1$, so $c>a$. Therefore the only possible odd factor of the baseline at $a$ is $s$, giving $a+1=2s$ and $s<a$. All three repeated bases exceed $s$, hence its successor has no odd factor and $s$ is Mersenne. In $H_e(a)=b^v s^\epsilon$ the extra factor of $s$ is therefore excluded modulo 4. The remaining pure quotient has $v$ odd. But $b\equiv-1\pmod a$ by its baseline, whereas $H_e(a)\equiv1\pmod a$, a contradiction.

If the baseline of $b$ uses $c$, then the extra factor $c$ is excluded modulo 4, so
\[
 b^g+1=(b+1)a^j
\]
for odd $j>0$. Thus $a^j=H_g(b)\equiv1\pmod b$ and $b$ cannot divide $a+1$. The baseline at $a$ again gives $a+1=2s$. The prime exponent $e$ and lifting give
\[
 H_e(a)=b^v s^\epsilon,\qquad \epsilon\in\{0,1\},\qquad v\le g .
\]
The two contributions $j,k$ from $b,c$ are within the column capacity $e$, so $e-j\ge2$ by oddness of $e,j$. In particular
\[
 b^v\ge \frac{H_e(a)}s=\frac{2(a^e+1)}{(a+1)^2}
       >\frac{25}{18}a^j,
 \qquad
 b^{g-1}< (1+1/b)a^j\le\frac65 a^j .
\]
Here $a,b\ge5$. Thus $v=g$. The displayed equation for $b$ gives $b^g\equiv-1\pmod a$, whereas $H_e(a)/s^\epsilon\equiv2^\epsilon\pmod a$. This is incompatible with $a\ge5$.

This excludes all three-odd exponent patterns when there is exactly one high repeated row.
