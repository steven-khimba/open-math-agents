# One growing repeated row and three growing simple rows with fixed exterior

Consider a fixed-width sequence with four growing residual rows, one repeated prime power $p^e$ with $p\to\infty$ and three simple primes. On passing to a subsequence, the rows outside this group and the odd factors that each growing successor sends to them are fixed. Every growing simple prime has one supplier in the group. Simple-to-simple edges strictly decrease the prime, so each simple prime is a descendant of the repeated origin. There are four possible rooted tree shapes. Additional edges returning to $p$ are allowed.

For arbitrary such fixed exterior, odd $e$ is impossible. For even $e$ the only shape left is a single direct child that supplies two simple leaves. These conclusions apply in particular when the exterior has two fixed repeated origins. They are qualitative exclusions of unbounded families.

## Odd exponent

The [chain proof](erdos1052-terminal-cost-simple-chain.md#odd-repeated-exponent-at-any-fixed-chain-length) allows arbitrary fixed odd factors. The proofs of the [fork below one direct child, star without returns, and asymmetric fork](erdos1052-width6-odd-tree.md) use the exterior only via fixed odd factors: all their displayed bounds in $F,G,H,J$ permit arbitrary fixed values. The common ordered-prefix bound uses only the four-row abundance identity and the fixed exterior. The one place imposing the width-six bound $HK\le27$ is the returning star with a single returning leaf. The following congruence replaces that step.

Use the notation of the [returning-star argument](erdos1052-width6-odd-tree.md#three-direct-children-with-a-return). In its remaining case $p+1=2Kt$, $\Phi=(p^e+1)/(p+1)=Hsu$, $s$ returns, and $Hu+1=jp$. The bound $u<4p$ makes $j$ bounded and positive, and $j$ is even. By quadratic reciprocity the returning direct leaf has dyadic cost one, so $s=2G p^v-1$ with $G$ fixed odd and $v\ge1$. Consequently

$$
 1-p\equiv\Phi=(jp-1)(2G p^v-1)
 \equiv 1-\bigl(j+2G\mathbf1_{v=1}\bigr)p\pmod {p^2}.
$$

Thus $p$ divides $j+2G\mathbf1_{v=1}-1$, a bounded positive odd integer. This excludes the last case for an arbitrary fixed exterior. For the other returning-star cases the reciprocal estimates and smooth-shift comparisons use only fixed $F,K$.

## Even exponent, chain of length three

Write the growing rows in order as $p^e,q,r,s$. Since $e$ is even, $p^e+1$ has dyadic cost one and each of its odd prime factors is $1\bmod4$. In particular $q$ also has cost one. The equations are

$$
 p^e+1=2Fq,\qquad q+1=2Gr p^u,\qquad
 r+1=2^c Hs p^w,\qquad s+1=2^dJp^v
$$

with fixed odd $F,G,H,J$. A return $u>0$ forces $p\mid1+2F$. After discarding this case a return $w>0$ forces $p\mid K$, where $K=1+2F+4FG$. Hence $u=w=0$ eventually. Put $B=4FGH$. Substitution gives

$$p^e+K=B2^c s.$$

A bounded $c$ is excluded by the [bounded nonterminal cost lemma](erdos1052-terminal-cost-simple-chain.md#bounded-costs-before-the-terminal), so take $c\to\infty$. If $\ell$ is an odd prime dividing $e$, then $p^{e/\ell}+1$ is a divisor of $p^e+1$ smaller than $q=(p^e+1)/(2F)$ for sufficiently large $p$, uniformly for $\ell\ge3$. It would divide $2F$, which is impossible. Thus $e=2^h$. Since $p^{2^h}\equiv1\pmod{2^{h+2}}$ for $h\ge1$, the equation forces $2^{\min(c,h+2)}\mid K+1$. Hence $h$ stays bounded, and we fix $e$ on a subsequence.

For every fixed $\epsilon>0$ we now have $2^c\ll p^{1+\epsilon}$. Indeed, given a sequence violating this bound, pass to a subsequence converging in $\mathbf Z_2$ to $\alpha$. Then $\alpha^e=-K$ and $\alpha$ is a simple root. Since $(p^e+K)/(p-\alpha)$ tends $2$-adically to $e\alpha^{e-1}\ne0$, one has $|p-\alpha|_2\ll2^{-c}$. Apply the two-place Subspace Theorem to the primitive pair $(p,1)$, using coordinate forms at infinity and $X-\alpha Y,Y$ at $2$. Their product is $p|p-\alpha|_2\ll p^{-\epsilon}$. Finitely many proper rational lines cannot contain infinitely many distinct pairs $(p,1)$. We use the same theorem in the next two paragraphs. [H. P. Schlickewei, *On linear forms with algebraic coefficients and Diophantine equations* (1977)](https://doi.org/10.1016/0022-314X(77)90073-7)

If $e\ge4$, take $\epsilon=1/2$. Then $s\gg p^{e-3/2}\gg p^2$, and the three preceding physical rows exceed $s$. Cancelling the rows of the chain gives

$$1<A=\prod_{x\in\{p^e,q,r,s\}}(1+1/x)=2^C FGHJ/p^D=1+O(p^{-2}),$$

where $C=2+c+d$, $D=e-v$. We must have $D\ge1$ since $C\to\infty$; also $D\le e$. Fix $D$ and $t=C\bmod D$, put $Y=2^{(C-t)/D}$ and $\beta=(2^t FGHJ)^{1/D}$. Then $Y\asymp p$ and $|p-\beta Y|\ll p^{-1}$. On the primitive vector $(p,Y)$ use $X-\beta Y,Y$ at infinity and coordinate forms at $2$. The product is $|p-\beta Y|$. The resulting rational lines would make $p/Y$ constant along a growing subsequence, which is impossible for reduced fractions with distinct growing prime numerators.

It remains to consider $e=2$. If $v>0$, then $s\ge2p-1$ and $p\mid B2^c+K$ from $s\equiv-1\pmod p$. Yet $0<B2^c+K\le(p^2+K)/(2p-1)+K<p$ for large $p$. Thus $v=0$, so $d\to\infty$ and $p^2=BJ2^{c+d}-B2^c-K$. Fix $t=(c+d)\bmod2$ and set

$$n=(c+d-t)/2,\qquad m=c-n,\qquad\beta=\sqrt{BJ2^t}.$$

Then $p/2^n\to\beta$, and the preceding $2$-adic bound gives $c\le(1+1/8)n+O(1)$. Expanding the positive square root now gives

$$\left|p-\beta2^n+\frac{B}{2\beta}2^m\right|\ll 2^{-n}+2^{2c-3n}\ll 2^{-n/2}.$$

Apply the Subspace Theorem to $(p,2^n,2^m)$ with the indicated linear form and the last two coordinates at infinity, and all coordinate forms at $2$. Their product is the absolute value on the left. If $m<0$, scaling by $2^{-m}$ makes the vector primitive and preserves the product. For $m\ge0$ the vector is already primitive. Its height is $O(2^{2n})$ in either case. The theorem gives a fixed nontrivial rational linear relation on a subsequence. Its coefficient at $p$ is nonzero because $n-m=d-t\to\infty$. Hence $p=a2^n+b2^m$. Division by $2^n$ gives $a=\beta$. Rationalising the exact square gives

$$b=\frac{p-\beta2^n}{2^m}=-\frac{B+K2^{-c}}{p/2^n+\beta}\longrightarrow-\frac B{2\beta}.$$

Squaring the rational linear relation exactly would now give $b^2 2^{2m}=-K$. This is impossible and finishes the chain.

## Even exponent, branching

In a star all three direct leaves have dyadic cost one, so each growing leaf must return to $p$. Reducing $p^e+1=2F qrs$ modulo $p$ would give $p\mid1+2F$. The [two-direct-child asymmetric fork](erdos1052-width6-even-tree.md#two-direct-children-with-one-grandchild) is already excluded with arbitrary fixed $F,G,H,J$.

The remaining shape is $p^e\to q$, $q\to s,t$. Here $e$ is eventually a power of two and at most one grandchild returns by the [single-child fork restriction](erdos1052-width6-even-tree.md#one-direct-child-with-two-grandchildren). Even when all exterior factors are one, the [return-multiplicity argument](erdos1052-width6-even-fork-returns.md) permits an unbounded exponent with one returning grandchild. This prevents a deduction of bounded width-eight transfer with at most three repeated origins from these tree exclusions alone.
