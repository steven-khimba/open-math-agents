# Even growing origin above two leaves with fixed exterior

Consider the remaining stem in the [four-growing-row reduction](erdos1052-four-growing-fixed-exterior.md). Write $p^e\to q\to\{s,t\}$ with all four rows growing, $p\to\infty$, and $e$ even. The [elementary stem equations](erdos1052-width6-even-tree.md#one-direct-child-with-two-grandchildren) give, with fixed positive odd $F,G,H,J$,

$$p^e+1=2Fq,\qquad q+1=2Gst,\qquad p^e+L=Ast,\qquad A=4FG,\quad L=1+2F,\quad K=A-L>0.$$

Eventually $e$ is a power of two, and at most one leaf returns to $p$. With no returns we exclude every unbounded $e$, and for any $e$ we exclude bounded ratios of the two leaf costs or square $K$. With one return we exclude every bounded $e$. All constants may depend on the fixed exterior.

## No return and comparable leaf costs

Write $s=H2^c-1$, $t=J2^d-1$, and relabel so $c\le d$. Both costs grow. Put $y=p^{e/2}$. Then

$$y^2=f(2^c,2^d),\qquad f(X,Y)=A(HX-1)(JY-1)-L.$$

Suppose $d/c$ is bounded. Fix the parities of $c,d$, and write $u=\lfloor c/2\rfloor$, $v=\lfloor d/2\rfloor$. Factor $AHJ2^{c+d}$ out of $f$. Its residual has the form $1+O(2^{-c})$, with correction a fixed polynomial in $2^{-c},2^{-d}$ and zero constant term. Truncate the Taylor expansion of its square root to fixed degree $N$ so large that $(N+1)c>(c+d)/2+d/10$ throughout the subsequence. Multiplying back the positive leading square root gives

$$y=P(2^u,2^v)+O(2^{-d/10})$$

with a fixed real algebraic Laurent polynomial $P$. The vector consisting of $y$ and the powers of two in $P$ has height at most $2^{O(d)}$ after clearing dyadic denominators. Group any two monomial values whose exponents differ by a bounded amount, fixing the difference on a subsequence; every remaining pair has exponent difference tending to plus or minus infinity. If all polynomial terms cancelled the approximation to $y$ would be impossible. Apply the two-place [Subspace Theorem](https://doi.org/10.1016/0022-314X(77)90073-7) with the approximation and the dyadic coordinates at infinity, and all coordinate forms at 2. Because $y$ is odd, the product is the absolute error. Clearing powers of two preserves this product and gives a primitive integral vector. An exact zero error already gives the same conclusion with real algebraic coefficients. Otherwise a rational linear relation holds along a subsequence. Its coefficient of $y$ is nonzero by dominance among the remaining dyadic coordinates. In either event $y=R(2^u,2^v)$ for a fixed real Laurent polynomial $R$.

Thus $R^2-f(2^{c\bmod2}X^2,2^{d\bmod2}Y^2)$ vanishes along this family. This Laurent polynomial is nonzero, since setting $H2^{c\bmod2}X^2=1$ at a positive real $X$ gives $R^2+L>0$. Among its monomial exponents evaluated at $(2^u,2^v)$, at least two must have bounded difference on a subsequence, by dominance. Fix that difference. This gives a nontrivial integer affine relation between $u,v$. Both grow, so its integer solutions on the subsequence have $u=u_0+ak$, $v=v_0+bk$ for some positive integers $a,b$ and unbounded integers $k$. Substitution makes the Laurent identity univariate; infinitely many roots at $T=2^k$ make it identical. At the positive real $T$ for which $H2^{c\bmod2+2u_0}T^{2a}=1$, its purported square is $-L$. This excludes comparable costs for arbitrary $K$.

## No return, separated costs and square constant

Now suppose $d/c\to\infty$ and $K=k^2$ for a fixed positive odd integer $k$. Set $z=AH2^c/k^2$, so $y^2\equiv k^2(1-z)\pmod {2^d}$. The binomial series $\xi=(1-z)^{1/2}$ converges in $\mathbf Z_2$. The odd elements $y,k\xi$ agree up to sign modulo $2^{d-1}$, since exactly one of their sum and difference has valuation one. Fix this sign $\sigma$ along a subsequence.

We use the polynomial Padé lemma of Corvaja and Zannier for the square root. For degrees $h,j\ge1$ it gives integer polynomials $U,V$ of degrees $j,h$ with coefficients of magnitude $\le 4^{4(h+j)}$ such that $U(Z)-(1-Z)^{1/2}V(Z)$ has order exactly $h+j+1$ at zero and $V(0)\ne0$. Their Lemma 2.5 gives a cross determinant equal to a nonzero constant times $Z^{h+j+1}$ for this approximant and its neighbour of degrees $j+1,h+1$. Thus at least one pair gives $kU(z)-\sigma yV(z)\ne0$. [P. Corvaja and U. Zannier, *Finiteness of odd perfect powers with four nonzero binary digits*, Lemmas 2.4–2.5](https://doi.org/10.5802/aif.2774)

Take $h=\lfloor d/(4c)\rfloor$, $j=\lfloor 3d/(4c)\rfloor$ (allowing the extra one in each degree). Both go to infinity. Put $M=k^{2\max(h,j)}$ to clear the odd denominators at $z$. The nonzero integer $I=M(kU(z)-\sigma yV(z))$ has

$$\log_2 |I|\le \max\{jc,(c+d)/2+hc\}+O(h+j+c)= (3/4+o(1))d.$$

On the other hand, $U(4Z)-(1-4Z)^{1/2}V(4Z)$ has integral $2$-adic coefficients and order $h+j+1$, since $\nu_2\binom{1/2}{i}\ge-2i$. As $\nu_2(z/4)=c$, its value at $Z=z/4$ has valuation at least $c(h+j+1)$. The signed congruence with $y$ gives

$$\nu_2(I)\ge\min\{d-1,c(h+j+1)\}=d-o(d).$$

This exceeds the archimedean bound, a contradiction. Together the two cost ranges exclude every no-return fork with square $K$. If $e=2^a\to\infty$ then $p^{2^a}\equiv1\pmod{2^{a+2}}$ and $p^e\equiv K\pmod{2^c}$. Thus $K=1$, so this also excludes every no-return fork with an unbounded repeated exponent.

## A single return with bounded exponent

Suppose $s=H2^c p^v-1$, $v\ge1$, and $t=J2^d-1$. Fix $e$ on a subsequence. The group abundance obeys

$$1<\mathcal A=(1+p^{-e})(1+1/q)(1+1/s)(1+1/t)=2^C FGHJ/p^D,\qquad C=c+d+2,\quad D=e-v\ge1.$$

Here $D\ge1$ follows because $d\to\infty$ while $\mathcal A\to1$. Fix $v$ also. We have $p^v\mid At+L$, so $t\gg p^v$. When $v\ge2$ all four rows are $\gg p^2$. The bounded-denominator approximation in the [even-chain proof](erdos1052-four-growing-fixed-exterior.md#even-exponent-chain-of-length-three) contradicts this: for fixed $D,FGHJ$, the same argument works whenever the least row exceeds $p^{1+\delta}$ for a fixed $\delta>0$ (the error at the real place is then $O(p^{-\delta})$).

It remains to consider $v=1$. Put $B=H2^c$. Modulo $s=Bp-1$ we have $Bp\equiv1$ and $p^e\equiv-L$. Hence $s\mid 1+LB^e$, so $B\gg p^{1/(e-1)}$ and $s\gg p^{1+1/(e-1)}$. Put $W=At+L=kp$ with $k$ a positive integer; now $W+K=AJ2^d$. If $k\ge p^\delta$ for some fixed $\delta>0$ along a subsequence, the least physical row again exceeds a fixed multiple of $p^{1+\min(\delta,1/(e-1))}$. It therefore suffices to dismiss $k=p^{o(1)}$.

Consider the real logarithm $\Lambda=\log\mathcal A-D\log(1+K/W)$. The contributions of the three rows other than $t$ to $W\log\mathcal A$ tend to zero by the preceding bounds. Since $t=(W-L)/A$,

$$W\Lambda=A-DK+o(1).$$

The integer $A-DK$ is nonzero. For $e=2$, $D=1$ and it equals $L$. For $e\ge4$, $D=e-1\ge3$. When $G\ge3$, $A/K<2$; when $G=1,F\ge3$, $A/K=4F/(2F-1)<3$. When $F=G=1$, $A/K=4$ and $D$ is odd.

But $\exp\Lambda = [FGHJ/(AJ)^D] k^D2^{C-Dd}$. This rational number is $1+O(W^{-1})$ and differs from one. Its reduced denominator is $O(k^D)$, because the power of two is comparable to $k^{-D}$ and the other multiplier is fixed. It follows that $W^{-1}\gg k^{-D}$, contradicting $W=kp$ and $k=p^{o(1)}$. This excludes a single return for every bounded $e$.

## Exterior factors when the exponent grows and a leaf returns

Take $e=2^a\to\infty$. Each odd prime $l$ dividing $F$ would divide $p^e+1$ and hence give $\operatorname{ord}_l(p)=2e$. Since $F$ is fixed, this forces $F=1$. The same order argument for the direct child gives $q\equiv1\pmod{2e}$. At any fixed prime $l\mid G$ the congruence $p^e\equiv-3\pmod l$ forces $l\ne3$ and $\operatorname{ord}_l(-3)$ odd, since $e$ eventually contains the full dyadic part of $l-1$.

The ordered-prefix bound for four rows gives $a=O(\log\log p)$ as in the [return descent](erdos1052-width6-even-fork-returns.md#exponent-descent-for-a-returning-grandchild); introducing fixed exterior factors only adds fixed logarithmic arguments to that estimate. Since $p^v\mid At+L$, we have $t\gg p$ and $d\ge a$ eventually. Thus $t\equiv-1\pmod e$. Reducing $q+1=2Gst$ now gives

$$GH2^c p^v\equiv G-1\pmod{2^a}.$$

Consequently $G=1$ forces $c\ge a$, while $G>1$ fixes the returning cost exactly at $c=\nu_2(G-1)$ eventually.

The remaining no-return case requires fixed $e$, nonsquare $4FG-1-2F$, and an unbounded ratio of leaf costs. The remaining one-return case requires $e\to\infty$. Neither is excluded by this note.
