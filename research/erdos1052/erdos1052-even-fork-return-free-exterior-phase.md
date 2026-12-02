# Dyadic expansion at a returning fork with $G=1$

Take the [one-return growing fork](erdos1052-even-fork-return-height.md) with $G=1$, $e=2^a\to\infty$, $p\to\infty$, and fixed positive odd $H,J$. Write $s=H2^cp^v-1$ and $t=J2^d-1$. Then

$$p^e+3=4st,\qquad d\sim e\log_2p,\qquad v=O(a),\qquad a=O(\log\log p).$$

Put $P=\log_2 p$, $\ell=\nu_2(p^2-1)-1$ and $X=2^\ell$. The conclusions are

$$\ell=O(\sqrt{aP}),\qquad c=O(\sqrt{aP}),\qquad e\gg v^2\sqrt{P/a}.$$

Also, a family with bounded signed binary weight for $p$ must have unbounded $v$ and $\ell=O(\log(2a))$. All conclusions allow either leading square class.

## Exact expansion by inversion

The previous bound gives $c<d$ eventually. Expanding $p^e+3=4st$ at 2 then gives $c+2=\nu_2(p^e-1)=a+\ell$, so $c=a+\ell-2$. Let $\epsilon\in\{1,-1\}$ be the sign with $p\equiv\epsilon\pmod4$. Thus $\epsilon p\equiv1\pmod X$ with exact distance valuation $\ell\ge2$. Set $C=H\epsilon^v$, $y=\epsilon p=1+Xw$. The exact identity is

$$
 F(X,w):=\frac{(1+Xw)^e-1}{eX}+C(1+Xw)^v
      =J2^{d-c}(H2^cp^v-1).
$$

The polynomial in $w$ on the left has coefficients in $\mathbf Z_2$, and $F(X,w)\equiv w+C\pmod2$. In fact the coefficient of $w^k$ in the first term for $k\ge2$ has valuation at least $(k-1)\ell-\nu_2(k)\ge1$, using $\binom ek/e=\binom{e-1}{k-1}/k$. The coefficients of the nonconstant terms in the second term are also even. Therefore

$$\nu_2(F(X,w)-F(X,w'))=\nu_2(w-w')\qquad(w,w'\in\mathbf Z_2).$$

Let $\Phi(X)=1+\sum_{j\ge1}b_jX^j$ be the formal branch of $\Phi^e+C e X\Phi^v=1$ with $\Phi(0)=1$. Introduce $u=C e X\Phi^v$, so that $u=C e X(1-u)^{v/e}$ and $\Phi=(1-u)^{1/e}$. The Lagrange inversion formula gives

$$
 b_j=-\frac{C^j e^{j-1}}j[u^{j-1}](1-u)^{(vj+1)/e-1}
     =-\frac{C^j}{j!}\prod_{k=1}^{j-1}(ke-vj-1).
$$

The explicit product shows that $j!b_j$ is integral and $\nu_2(b_j)\ge -(j-1)$. For even $j$ every factor is odd, so $\nu_2(b_j)=-\nu_2(j!)$ and $b_j\ne0$. At the actual $X$, the series converges and $w_*= (\Phi(X)-1)/X$ is in $\mathbf Z_2$. Evaluating the formal identity gives $F(X,w_*)=0$. Hence $\nu_2(p-\epsilon\Phi(X))=d-c+\ell=d-a+2$. For the truncation $\Phi_N$ at degree $N$ we obtain

$$
 \nu_2(p-\epsilon\Phi_N(X))\ge
 \min\{d-a+2,\,(N+1)(\ell-1)+1\}.
 \tag{1}
$$

## The quantitative phase bound

First $\ell=o(P)$. Otherwise take a subsequence with $P/\ell$ bounded and fix an even $N$ exceeding its bound. For each fixed $j$, the coefficient product above gives $b_j\sim-C^j e^{j-1}/j$, since $v=O(a)$. Consequently $\lvert\Phi_N(X)\rvert$ is asymptotic to $\lvert b_N\rvert X^N$ and exceeds $p$ for large members. The difference $N!(p-\epsilon\Phi_N(X))$ is a nonzero integer of size $2^{N\ell+O_N(a)}$. Its valuation by (1) is at least $(N+1)\ell-O_N(1)$. This contradicts $a=o(\ell)$ on that subsequence.

For the stronger bound, suppose that $\ell/\sqrt{aP}$ tends to infinity on a subsequence. In particular $\ell/a\to\infty$. Write $B=H2^c$, and divide $e$ as $e=Mv+r$ with $0\le r<v$. Modulo $s= Bp^v-1$ one has $Bp^v=1$ and $p^e=-3$, so the positive integer $p^r+3B^M$ is a multiple of $s$. Thus $3B^M\ge Bp^v-1-p^{v-1}\ge Bp^v/2$ for large $p$, and

$$e\ge\frac{v^2P}{\log_2B}-O(v).\tag{2}$$

Here $\log_2B=\ell+a+O_H(1)=(1+o(1))\ell$. Put $A_0=a+\log_2(2H)+2$ and let $N$ be the largest even integer at most $\min(\ell/(10A_0),3e/(2v))$. Then $N\to\infty$ and $N\ell\ge(7/5)P$ eventually. Indeed, the first cutoff times $\ell$ is much larger than $P$. The second is at least $(3/2-o(1))vP$ by (2), and flooring loses $O(\ell)=o(P)$.

For $j\le N$, $(v j+1)/e\le 3/2+o(1)<2$, so the product for $b_j$ gives $|b_j|\le H^j e^{j-1}/j$. The even index $N$ makes $|e-vN-1|\ge1$. The second factor has magnitude at least $e/3$ eventually, and for $k\ge3$ use $\lvert ke-vN-1\rvert\ge(k-2)e$. This gives

$$ |b_N|\gg H^N e^{N-2}/N^3.$$

The leading term $b_N X^N$ dominates the sum of all earlier degrees, since their relative sum is $O(N^4/X)=o(1)$ as $\ell/a\to\infty$. Thus $|\Phi_N(X)|>p$. On the other hand, $D_N=N!$ clears the denominators and $\log_2D_N\le N(a+1)$. Therefore

$$ 0<|D_N(p-\epsilon\Phi_N(X))|\le 2^{N\ell+\ell/4}$$

for all sufficiently large members, by $N\le\ell/(10A_0)$ and $P\le (5/7)N\ell$. The exponent $(N+1)\ell$ is $o(d)$, since $N\le3e/(2v)$ and $\ell=o(P)$. Formula (1) gives valuation at least $N\ell+\ell-N>N\ell+\ell/4$, a contradiction. This proves $\ell=O(\sqrt{aP})$. It gives the same bound on $c=a+\ell-2$, and then (2) gives $e\gg v^2\sqrt{P/a}$.

## Signed binary weight

Write $\Phi(X,E,v)$ for the formal expansion with the parameter $e$ replaced by $E$ in the displayed formula for $b_j$. Treat $C$ as fixed by passing to a subsequence with fixed signs and parity. Suppose $p$ has at most $K$ signed binary terms. We show that $\ell/\log(2a)$ cannot tend to infinity.

For the window argument, multiply a fixed truncation by a fixed common denominator $D$. Suppose its terms are grouped at integer centres separated by at least $\Delta$, where $\Delta\to\infty$. A nonzero group centred at $w$ has absolute size $2^{w+o(\Delta)}$ and dyadic valuation at least $w-o(\Delta)$. The lower groups have total absolute size at most $2^{w-\Delta+o(\Delta)}$, and the higher groups vanish modulo $2^{w+\lfloor\Delta/3\rfloor}$. The retained sum through this group thus has magnitude $2^{w+o(\Delta)}$. If $p$ has no signed digit within $\lfloor\Delta/3\rfloor$ of $w$, its higher digits vanish at the same modulus and its lower prefix multiplied by $D$ has magnitude at most $2^{w-\Delta/3+O_D(1)}$. These two integers cannot agree modulo $2^{w+\lfloor\Delta/3\rfloor}$. When (1) is valid to that precision, the nonzero group therefore forces a signed digit in its window. Such windows are disjoint.

Pass to a limit of $a/\ell$ in $[0,\infty]$. The monomials in any fixed truncation have exponents $j\ell+i a$, with $0\le i<j$, and coefficients polynomial in $v$, of height $O(\log(2a))$ for each fixed pair. The coefficients with $i=0$ are all nonzero, since

$$ b_j(0,v)=-\frac{C^j}{j!}(-v j-1)^{j-1}.$$

If the limit is 0 or a positive irrational, the distinct monomial exponents in a fixed truncation differ by more than any fixed multiple of $\log(2a)$. For limit 0, pairs of equal $j$ are separated by a multiple of $a$, and the other gaps have order $\ell$. Thus one can force any fixed number of disjoint windows using the terms with $i=0$. Choose $N$ sufficiently larger than the largest selected $j$ so that (1) covers them. If the limit is infinity, all terms with $i>0$ lie above that truncation's tested precision. The terms with $i=0$ again force any fixed number of windows, since $\ell/\log(2a)\to\infty$.

If the limit is a positive rational $r/s$ in lowest terms, put $\ell=s m+\beta$, with $0\le\beta<s$, and pass to fixed $\beta$. Then $a=r m+\alpha$ with $\alpha=o(m)$. Put $T=2^m$, $U=2^\alpha$, and collect the formal series as

$$ \Psi_{U,v}(T)=\Phi(2^\beta T^s,U T^r,v)=\sum_{\lambda\ge0}P_\lambda(U,v)T^\lambda. $$

Each $P_\lambda$ is a fixed rational polynomial. On the sequence its height is $o(m)$ for each fixed $\lambda$. Thus any nonzero group among a fixed initial range of $\lambda$ occupies a separate window at exponent $\lambda m$ and forces a corresponding signed digit, by the observation. More explicitly, its absolute magnitude after multiplication by the common fixed factorial denominator is $2^{\lambda m+o(m)}$, and its valuation is at least $\lambda m-o(m)$, because all coefficient denominator heights are $o(m)$. These statements hold also when $\alpha<0$. Choose the truncation to cover the required windows using (1). At most $K$ coefficients in any fixed positive range of $\lambda$ can be nonzero for large sequence members.

Consider the ideal of $\mathbb Q[U,v]$ generated by all products of $K+1$ distinct positive-degree coefficient polynomials $P_\lambda$. By Noetherianity it is generated by a finite subset of these products. For large sequence members the generators all vanish, and hence at most $K$ coefficients of the *whole* specialised series can be nonzero. This would make that series a polynomial. For every fixed $U>0$ and positive integer $v$ this is impossible. The formal implicit equation becomes the analytic identity near $T=0$

$$\exp\bigl(U T^r\log\Psi(T)\bigr)=1-C2^\beta U T^{r+s}\Psi(T)^v.$$

The local analytic branch exists by the implicit function theorem applied to $(\Psi-1)/T^s$, and its first nonconstant term is $-C2^\beta T^s$. If $\Psi$ were a polynomial it would have a complex zero away from zero. Continuation around that zero changes $\log\Psi$ by a nonzero integral multiple of $2\pi i$, so it multiplies the left side by a nonconstant factor as a germ. The polynomial on the right is single-valued, a contradiction. This completes the proof that bounded signed weight forces $\ell=O(\log(2a))$.

When $v$ is bounded, pass to fixed $v$. The same window argument works whenever $\ell\to\infty$, since the monomial coefficient polynomials then take fixed values even in the case $a/\ell\to\infty$. It remains to consider bounded $\ell$. Pass to fixed $\ell$ and $\epsilon$. A subsequence of integers with at most $K$ signed binary terms converges in $\mathbf Z_2$ to an integer $r$: fix the signs and pass to each exponent being eventually fixed or tending to infinity. Here $r$ is odd and $\epsilon r\equiv1\pmod4$. Using the exact equation for $F$, and $e\to0$ in $\mathbf Z_2$, we obtain

$$\log(\epsilon r)=-H X r^v.$$

Indeed the first term defining $F$ tends to $\log(\epsilon r)/X$, by the 2-adic exponential, and the right side defining $F$ tends to zero. The right side in the displayed logarithm identity is a nonzero rational of valuation $\ell\ge2$. [Mahler's 2-adic Hermite–Lindemann theorem](https://carmamaths.org/resources/mahler/docs/014.pdf) makes its exponential transcendental, contrary to its value $\epsilon r$. Thus $v$ and the signed binary weight cannot both remain bounded.
