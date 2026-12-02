# The even repeated origin followed by three simple rows

At width six, an unbounded-transfer family cannot have four growing rows consisting of an even repeated prime power followed by a chain of three simple primes. The proof uses the fixed anchors and the two-place Subspace Theorem. It gives a qualitative bound and has no Lean formalisation here.

## The exact successor equations

Write the chain as $p^e,q,r,s$ with $e$ even and $p,q,r,s$ growing primes. The two fixed rows form the [closed pair](erdos1052-two-row-mersenne-anchor.md), either $9,5$ or $27,7$. They supply their own simple prime. The only possible odd output to the pair from any growing row is a power of three, and the total exponent is at most three. The first three links are forced by the following divisibilities, once $p>7$.

* The even power $p^e$ is $1$ modulo $8$ and $1$ modulo $3$. Thus $p^e+1=2q$ and $q\equiv1\pmod4$. If an odd prime $\ell$ divides $e$, then $p^{e/\ell}+1$ is a proper divisor of $2q$ strictly between $2$ and $q$. Hence $e$ is a power of two.
* Since $q+1=(p^e+3)/2$ is divisible by neither $3$ nor $p$, its odd part is exactly $r$. Its dyadic valuation is one, giving $r=(p^e+3)/4$.
* Similarly $r+1=(p^e+7)/4$ has neither $3$ nor $p$ as a factor. Thus $p^e+7=2^A s$ with $A=2+v_2(r+1)$. If $4\mid e$, then $p^e\equiv1\pmod{16}$ and $A=3$. The [bounded nonterminal cost lemma](erdos1052-terminal-cost-simple-chain.md#bounded-costs-before-the-terminal) excludes this case. Consequently $e=2$, and the same lemma makes $A\to\infty$ in any candidate family.

At the terminal we have $s+1=2^d Jp^v$ with $J\in\{1,3,9,27\}$, $d\ge1$ and $v\ge0$. If $v>0$, then $s\ge2p-1$ and $p\mid 2^A+7$, whereas $2^A=(p^2+7)/s<p-7$ for all sufficiently large $p$. Hence $v=0$. Fixing $J$ on a subsequence and using that $s$ grows gives $d\to\infty$. We obtain

$$
p^2=J2^{A+d}-2^A-7,\qquad A,d\to\infty.
$$

## Excluding the sparse square

We apply the rational-vector form of the $S$-adic Subspace Theorem with $S=\{\infty,2\}$. For a primitive integral vector $x$, a product of absolute values of independent algebraic linear forms at both places smaller than $\lVert x\rVert_\infty^{-\delta}$ for some fixed $\delta>0$ confines the vectors to finitely many proper rational linear subspaces. [H. P. Schlickewei, *On linear forms with algebraic coefficients and Diophantine equations* (1977)](https://www.sciencedirect.com/science/article/pii/0022314X77900737)

Suppose first $A>2d$ on an infinite subsequence. Since $-7\equiv1\pmod8$, it has two square roots in $\mathbf Q_2$. For odd $p$, one of the two differences from these roots has valuation one and the other has valuation $A-1$, because $v_2(p^2+7)=A$. Fix the choice $\alpha$ giving the latter on a subsequence. For $(p,1)$ take the coordinate forms at infinity and $X-\alpha Y,Y$ at two. Their product is $p2^{1-A}$. From $p^2<J2^{A+d}<J2^{3A/2}$ we obtain $p2^{1-A}\ll_J p^{-1/3}$. The theorem puts $(p,1)$ on finitely many lines, contrary to growing $p$.

It remains to consider $A\le2d$. Fix the parity $\varepsilon$ of $A+d$, write $A+d=2n+\varepsilon$, and put $\beta=\sqrt{J2^\varepsilon}$ and $m=A-n$. The ratio $(2^A+7)/(\beta^2 2^{2n})$ tends to zero as $d$ grows. Expanding the positive square root to first order, with remainder bounded by a constant times the square of this ratio, gives

$$
\left|p-\beta2^n+\frac{2^m}{2\beta}\right|
\ll_J 2^{-n}+2^{2A-3n}
\ll_J 2^{-n/3}.
$$

The last estimate follows from $3A\le4n+2\varepsilon$. For $x=(p,2^n,2^m)$ take at infinity the forms $X_1-\beta X_2+X_3/(2\beta),X_2,X_3$, and at two the three coordinate forms. Both sets are linearly independent. The powers of two cancel between the places, and $|p|_2=1$, so the product equals the displayed left side. It is positive, since equality on squaring would require $2^{2m}/(4\beta^2)=-7$. Multiply the vector by $2^{-\min(0,m)}$ to get primitive integer coordinates. The product is unchanged by the product formula. The height is $O_J(2^{2n})$, since $p\ll_J2^n$ and $-n\le m\le n+1$. The Subspace Theorem applies, for example with $\delta=1/10$.

On an infinite subsequence there is thus a fixed rational linear relation among $p,2^n,2^m$. Its coefficient on $p$ must be nonzero, since $n-m=d-\varepsilon$ grows. Write the relation as $p=a2^n+b2^m$. Dividing by $2^n$ gives $a=\beta$ in the limit. Rationalising the difference then gives

$$
b=\frac{p-\beta2^n}{2^m}
=-\frac{1+7/2^A}{p/2^n+\beta}
\longrightarrow-\frac1{2\beta}.
$$

These coefficients are fixed, so the resulting exact equality forces $2^{2m}/(4\beta^2)=-7$ on squaring. This final contradiction excludes the length-three chain.
