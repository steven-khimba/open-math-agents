# A low simple donor cannot also supply the high base

Take the [three-repeat fixed width-eight set](erdos1052-width8-three-repeats.md), with an even row $a^e$, a low odd row $b^g$, and a high row $c^f$. Suppose $b^g$ supplies the simple row $s$ and also sends to the high base $c$. This is impossible.

Indeed $c$ cannot return to its donor $b$ by [reciprocity](erdos1052-k3-all-repeated-exclusion.md), and $s$ already has its supplier. Thus $c$ sends only to $a$ and is Mersenne. Similarly $a^e$ cannot supply $c$ and can send only to $b$. Write
\[
 a^e+1=2b^i,\qquad
 b^g+1=2s a^j c^k,\qquad
 a^u=H_f(c)=\frac{c^f+1}{c+1},
\]
where $i,k,u>0$, $j\ge0$, and $j+u\le e$. The singleton exponent $e$ is a power of two, $f$ is prime by the distinct higher primitive layers at $c$, and $u$ is odd by the negative-base square exclusion. [Bennett and Levin, Proposition 1](https://arxiv.org/pdf/1312.4037)

The baseline of $b$ cannot use $a$. Otherwise reducing $a^e+1=2b^i$ modulo $a$ with $b\equiv-1$ would give $a=3$. The high singleton row then could not supply $a$, since its primitive order $2f$ does not divide two. Thus the nontrivial baseline of the low odd row uses $s$ or $c$, or both.

## Even input valuation greater than one

By [Cohn's lemma](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FC63F15647E84273C77B910D003C0192/S0017089500031207a.pdf/perfect_pell_powers.pdf#page=1), and the [quartic argument](erdos1052-width8-zero-high-even-common-recipient.md) for $i=2$, the possibilities with $i>1$ are $e=i=2$ and the exception $(a,e,b,i)=(239,2,13,4)$. Here $u=1$ since $u$ is odd and $u\le e=2$, so $a=H_f(c)$. The exceptional $a=239$ never occurs: for $c=3$ the values $H_5(3)=61$, $H_7(3)=547$ straddle it; for $c=7$ the values $H_3(7)=43$, $H_5(7)=2101$ straddle it; and the next Mersenne base has $H_3(31)=931>239$. Thus $a^2+1=2b^2$, in particular $b<a<\sqrt2\,b$.

- If both $s,c$ are in the baseline then $j>0$ is needed for a primitive recipient. Thus $j=1$ and $H_g(b)\le a\max(s,c)$, because $g$ is prime and lifting can add only one copy of one baseline prime. But $b+1=2s c^r$ with $r\ge1$ gives $\max(s,c)\le(b+1)/6$, making the quotient smaller than $b^2-b+1$.
- If the baseline uses only $c$, write $b+1=2c^r$. Since $a=H_f(c)\equiv1-c\pmod{c^2}$, reducing the Pell equation modulo $c^2$ rules out $r\ge2$. Then $b=2c-1$ and $a<3c$, whereas $H_f(c)\ge c^2-c+1>3c$ for $c\ge5$. With $c=3$ we have $b=5,a=7,f=3$. If $j=0$, the sole higher recipient at $b$ is $s$, so $g$ is prime. At $g=3$ we get $s=7$ already occupied. For other $g$, $s=H_g(5)\equiv1\pmod4$, and the total fixed cost is only five. If $j=1$, the order of 5 modulo 7 gives $3\mid g$, and at most two nonbaseline recipients give $g=3$ or 9. The first leaves no $s$, while the second forces $s=5167$ from $5^9+1=2\cdot3^3\cdot7\cdot5167$. Its successor has odd factors 17 and 19 outside the closed set.
- If the baseline uses only $s$, then $b+1=2s$. If $j=0$, the quotient $H_g(b)=c^k s^\epsilon$ would be an impossible square when $\epsilon=0$ by reduction modulo 4. Thus $g=s$, and the primitive order at $c$ gives $c>b$ since $2s=b+1$. Then $H_f(c)>a$, impossible. If $j=1$, the row at $a$ is saturated by $b$ and $c$. Since $s<b$, its successor has the form $s+1=2^z c^v$. If $v>0$, then $b\equiv-3\pmod c$ and $a\equiv1\pmod c$, giving $2\equiv18\pmod c$ in the Pell equation. Thus $s=2^z-1$, with $z$ prime. The existing [Pell calculation](erdos1052-width8-two-repeats.md#reciprocal-direct-supply-and-an-odd-fork-at-one-repeated-origin) for $a^2-2(2^{z+1}-3)^2=-1$ leaves $z=2$, giving $s=3,b=5,a=7$. Since $a=H_f(c)$, this forces $c=3$ already occupied.

## Input valuation one

Now $a^e+1=2b$. If the baseline uses only $c$, it gives $a^e+3=4c^r$. This forces $a\ne3$ by valuation. The classification of $X^2+3=4Y^r$ yields $r=1$ or $(a,e,c,r)=(37,2,7,3)$, since an even $r$ is ruled out by difference of squares. [Chakraborty, Hoque and Sharma, Proposition 3.1](https://arxiv.org/pdf/1812.11874) When $r=1$, $a^e=4c-3$ is below $c^2-c+1$ for $c\ge7$, contradicting $a^u=H_f(c)$ with $u\le e$. Here $c\ge7$ already follows from $a\ge5$. In the exception $u=1$ and $H_f(7)\ge43>37$.

If both $s,c$ are in the baseline then $j>0$ and $g$ is prime, with only $a$ as primitive recipient. We have
\[
 H_g(b)\le a^j\max(s,c)\le a^{e-1}(b+1)/6
          <b(b+1)/(3a)<b^2-b+1,
\]
again impossible. The baseline is therefore $b+1=2s$.

If $j=0$, reduction modulo 4 forces an extra $s$ in $H_g(b)=c^k s^\epsilon$ as before, and the primitive order gives $c>b$. Then $H_f(c)\ge c^2-c+1>2b-1=a^e$. Hence $j>0$ in what follows, and $s+1=(a^e+7)/4$ with $s<b$.

For $e=2$, we have $u=j=1$, and $a$ is saturated. The simple successor is $s+1=2^z c^v$. Its expression $(a^2+7)/4$ cannot be divisible by $c$, since $a=H_f(c)\equiv1\pmod c$. Thus $a^2+7=2^{z+2}$, and the [Ramanujan–Nagell theorem](https://projecteuclid.org/journals/arkiv-for-matematik/volume-4/issue-2-3/The-Diophantine-equation-x272n/10.1007/BF02592006.pdf#page=1) gives $a\in\{1,3,5,11,181\}$. None equals $H_f(c)$ for a Mersenne base $c$, by comparing $H_3,H_5,H_7$ at 3 and 7 and $H_3(31)$ as above.

For $e\ge4$, reduction modulo 16 makes $s$ low, so $s+1=2a^w c^v$ and $a^e+7=8a^w c^v$. If $w>0$ then $a=7$. The primitive order at $a=7$ forces $f=3$, and the negative-argument quotient theorem then forces $u=1$ (the large-power clause excludes exponent $f=3$). Hence $c=3$. Valuation at 7 gives $w=1$ and $7^{e-1}+1=8\cdot3^v$. Modulo 3 this forces $v=0$, which cannot hold for $e\ge4$.

Thus $w=0$. Since $k>0$ and $j>0$, the capacities give $v\le f-1$ and $e\ge u+1$. Therefore
\[
 a H_f(c)\le a^e <8 c^{f-1}.
\]
The lower bound $H_f(c)>(1-1/c)c^{f-1}$ now gives $a<12$. The primitive order $2f\mid a-1$ leaves only $a=7,f=3$ and $a=11,f=5$. The first again gives $c=3$, but $7^e+7=8\cdot3^v$ is impossible modulo 7. The second has $c\ge7$ (at 3, $H_5(3)=61$ is not a power of 11), and then $11(1-1/c)>8$, contradicting the same bound. This completes the exclusion.
