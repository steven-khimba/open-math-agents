# Even repeated origin with three growing simple rows

In the [width-six limit](erdos1052-width5-transfer-bound.md), suppose exactly one growing row is repeated, $p^e$, and $e$ is even. Each of the three growing simple primes has a unique supplier among the four growing rows. On a subsequence, all their odd outgoing products to fixed rows are constant, since the total demand of the fixed rows bounds these products. The simple-to-simple edges strictly decrease the simple prime. We exclude the asymmetric fork in which two rows are direct children of $p$ and just one of these has a child. We also obtain restrictions on the fork with a single direct child and two grandchildren.

## Two direct children with one grandchild

Write $q,r$ for the direct children, with $s$ the child of $q$. Both $q$ and $r$ divide $p^e+1$ and are $1\bmod4$. With fixed positive odd $F,G,H,J$, the exact equations are

$$
 p^e+1=2Fqr,\qquad r+1=2G p^v,\qquad
 q+1=2H s p^u,\qquad s+1=2^d Jp^k.
$$

Here $v\ge1$ eventually since $r$ grows. Then $r\equiv-1\pmod p$, and $2Fq\equiv-1\pmod p$. If $u>0$, then $p\mid 2F-1$. This fixed positive integer cannot have growing prime divisors. Thus $u=0$. If $k>0$, then $s\equiv-1\pmod p$ and $q\equiv-2H-1\pmod p$, which forces $p\mid 2F(2H+1)-1$. Hence $k=0$ eventually. It follows that

$$
 q=2^{d+1}HJ-(2H+1).
$$

The relation $2Gp^v\equiv1\pmod r$ and $p^e\equiv-1\pmod r$ gives $r\mid (2G)^e-(-1)^v$. This is a fixed-base exponential bound $r\le (2G)^e+1$. As $r$ grows we have $e\to\infty$. From $q=(p^e+1)/(2Fr)$, it also follows uniformly that $q>p^{e/3}+1$ eventually, and $d\gg_F e\log p$ with constants allowed to depend on all four fixed factors.

If an odd prime $\ell$ divides $e$, then $p^{e/\ell}+1$ divides $p^e+1$. Its dyadic valuation is one because $e/\ell$ is even. The factor $q$ is too large to divide it. Since $p^{e/\ell}+1$ grows, its remaining factors must include $r$ and the equality is $p^{e/\ell}+1=2F' r$ for some $F'\mid F$. Modulo $p$, this gives $p\mid1+2F'$, impossible for growing $p$. Therefore $e=2^t$ with $t\to\infty$.

The order of $p$ modulo $q$ is now exactly $2^{t+1}$, so $q\equiv1\pmod{2^{t+1}}$. The bound for $d$ implies $d\ge t$ eventually. The displayed expression for $q$ gives $q\equiv-(2H+1)\pmod{2^{t+1}}$, forcing $2^t\mid H+1$. This contradicts unbounded $t$ and excludes the whole asymmetric fork.

## One direct child with two grandchildren

For the remaining fork the equations are

$$
 p^e+1=2Fq,\qquad q+1=2Gst p^u,\qquad s+1=2^cHp^v,\qquad t+1=2^dJp^w.
$$

The direct child $q$ is low, so both dyadic coefficients on the first two rows are two. As before $u>0$ would force $p\mid1+2F$, hence $u=0$. Substituting for $q$ gives $p^e+1+2F=4FGst$. If $v,w>0$ then $s\equiv t\equiv-1\pmod p$, forcing $p\mid 4FG-1-2F$. This fixed integer is positive. Thus at least one grandchild makes no return to $p$. Also $e$ must be a power of two eventually: any odd prime $\ell\mid e$ would force $p^{e/\ell}+1$ to divide $2F$, since it is smaller than the sole growing prime factor $q$.

Suppose both grandchildren make no return, and $e=2^a\to\infty$. Both $c$ and $d$ then grow. Modulo $2^{\min(c,d)}$ we have $p^{2^a}\equiv 4FG-1-2F$. An odd base satisfies $p^{2^a}\equiv1\pmod{2^{a+1}}$. Since all three exponents grow, $4FG-1-2F=1$, hence $F=G=1$. Now if $c\ne d$, expanding $4st=p^e+3$ gives $v_2(p^{2^a}-1)=2+\min(c,d)$. Factoring the left side, or applying lifting of the exponent, shows that

$$
 \min(c,d)=a+v_2(p^2-1)-3.
$$

These conditions leave the single-child fork open, including its case with one returning grandchild. The asymmetric fork exclusion is a written argument and has no Lean formalisation here.

### Bounded difference of the two costs

Suppose both grandchildren make no return and $|c-d|$ stays bounded. Relabel and pass to a subsequence so $d=c+k$ with $k\ge0$ fixed. Put $x=2^c$, $y=p^{e/2}$ and $J'=2^kJ$. The identity in this fork becomes

$$
 y^2=Ax^2-Bx+K,\qquad A=4FGHJ',\quad B=4FG(H+J'),\quad K=4FG-1-2F.
$$

Here $K>0$ and $B^2-4AK=(4FG)^2(H-J')^2+16FGHJ'(1+2F)>0$. In $\mathbf Q(\sqrt A)$ let $z_\pm=2Ax-B\pm2\sqrt A\,y$. These algebraic integers have product $B^2-4AK$, a fixed positive integer. They are positive in the displayed real embedding when $x$ is large, since their sum is positive. Both are units outside the places above that integer and the archimedean places. Enlarge this fixed set by the places above $2AB$. The equation

$$
 \frac{z_+}{4Ax}+\frac{z_-}{4Ax}+\frac{2B}{4Ax}=1
$$

now has three positive $S$-unit terms, because $x$ is a power of two. No nonempty subsum vanishes. The [Evertse–Schlickewei–Schmidt unit equation theorem](https://annals.math.princeton.edu/2002/155-3/p04) gives only finitely many triples. The third term determines $x$, contradicting the growth of the grandchild $s=Hx-1$. Thus in any surviving no-return fork both costs and their absolute difference tend to infinity on a subsequence. This exclusion permits any even exponent $e$.
