# Binary layer supply to a growing repeated fork

Consider the [even growing fork with one return](erdos1052-even-fork-return-height.md), with one growing repeated odd base $p$, exponent $e=2^a\to\infty$, and fixed exterior factors $G,H,J$. Assume all other repeated odd prime powers are fixed. Put $D_p=e-v$ for the outside demand at $p$ and $K=GHJ$ for the fixed odd product in the fork abundance. The fixed rows cannot supply the growing prime $p$, so its outside demand comes from the binary origin and its simple descendants.

Write $\alpha=v_2(n)=k m$ with $k$ a power of two and $m$ odd. Independently of the topology of the binary forest,

$$\nu_p(\alpha)=O_K(1+\log e/\log\log e).$$

When $G=J=1$, only $O_K(\log e)$ of the outside demand can be supplied directly by $2^\alpha+1$. Thus the binary simple rows must supply $e-O_K(\log e)$ copies of $p$. No bound on their number, path lengths or branching is used.

## A dyadic mantissa is separated from one

Let $\theta=\log_2p$ and $\delta=\log_2\mathcal A$, where $\mathcal A$ is the abundance of the four physical rows of the local fork. The [fork calculation](erdos1052-even-fork-return-height.md) gives

$$0<\delta\ll 1/p,\qquad \delta=C+\log_2K-D_p\theta,$$

where $C=c+d+2$ is the total dyadic cost. It also gives $e\le(\log p)^{O(1)}$. For $1\le L\le D_p$ set $N=\lfloor L\theta\rfloor$ and $\lambda_L=L\theta-N$. Since $p$ is odd, $0<\lambda_L<1$. Then

$$D_p\lambda_L+L\delta=LC-D_p N+L\log_2K>0.\tag{1}$$

For $K=1$ the right side is a positive integer. For $K>1$, [Matveev's estimate for a nonzero real logarithmic form](https://www.mathnet.ru/eng/im314) in the two fixed bases 2 and $K$ bounds the right side below by $c_K e^{-B_K}$ for positive constants $c_K,B_K$, where the power is of the exponent $e$. The two integer coefficients are $O_K(e)$: this follows for $LC-D_pN$ directly from (1), since $D_p\lambda_L+L\delta=O(e)$. The contribution $L\delta=O(e/p)$ is negligible compared with any fixed inverse power of $e$. Consequently there are fixed positive constants $c_1,B_1$ with

$$\lambda_L\ge c_1 e^{-B_1}\qquad(1\le L\le D_p) .\tag{2}$$

For $K=1$ one may take $\lambda_L\ge1/(2e)$ for all sufficiently large $p$.

## A count of layers with small seed correction

For odd $d\mid m$, let $F_d=\Phi_{2d}(2^k)$ denote its binary seed factor, and put $R_d=\log_2F_d-k\varphi(d)$. The [cyclotomic product](erdos1052-compressed-suppliers.md#the-budget-of-a-layer) gives

$$R_d=\sum_{h\mid d}\mu(d/h)\log_2(1+2^{-kh}),\qquad
 |R_d|\le 3\,2^{-k d/\operatorname{rad}(d)}.$$

Count charged layers satisfying

$$k d/\operatorname{rad}(d)\ge (e+3)\log_2p.\tag{3}$$

Only a bounded number of charged layers send any factor to a fixed repeated prime, because those receiving powers are fixed. In every remaining charged layer the transfer is $p^L$ with $1\le L\le D_p$. The simple abundance $\mathcal B_d$ of this layer obeys $\log_2\mathcal B_d=C_d-k\varphi(d)+L\theta-R_d$ for its simple dyadic cost $C_d$. Both $\lambda_L$ and $1-\lambda_L$ are at least $1/(2p^L)$, by the distances of the integer $p^L$ from its adjacent powers of two. Condition (3) makes the correction smaller than either distance. Since $0\le \log_2\mathcal B_d<1$, dyadic rounding gives $\log_2\mathcal B_d=\lambda_L-R_d$. In particular this abundance has logarithm at least $(c_1/2)e^{-B_1}$ by (2).

Remove every simple row supplying $p$ and all its simple ancestors. A supplying row $x$ is at least $2p-1$, and its ancestors, in increasing order above it, satisfy $x_{i+1}-1\ge2(x_i-1)$. The logarithmic abundance removed is $O(L/p)$ by summing along at most $L$ such paths. Direct copies of $p$ in $F_d$ contribute no physical simple rows. The remaining forest is closed under simple children, sends no repeated factors, and retains logarithmic abundance at least $(c_1/4)e^{-B_1}$ for large $p$.

Every terminal of this pure remainder is a Mersenne prime. If the least terminal exponent is $b$, assign each row to any terminal descendant. Rows assigned to one terminal lie along its ancestor path, so their logarithmic abundance is at most a constant times $1/(2^b-2)$ with that terminal's exponent. Distinct terminal exponents and the geometric tail bound then give $\log_2\mathcal B_{\rm pure}=O(2^{-b})$. Thus every counted layer has a pure terminal with exponent $O_K(\log e)$. These exponents are prime, and the terminal rows are distinct between layers, by uniqueness of the supplier of a simple prime. The elementary prime counting bound yields

$$\#\{\text{charged layers satisfying (3)}\}
 \le O_K(1+\log e/\log\log e),$$

with an additive constant allowed for charges to fixed bases. In particular a counted $p$-only layer with a single simple seed root cannot supply $p$ only at the bottom of an entirely unary tree, because that would leave an empty pure remainder. With a single simple seed root and at least one indirect supplier, a surviving Mersenne terminal must lie in a pure descendant subtree off the deleted supplier paths.

## Consequences for direct and odd-index supply

Every noninitial prime-power layer $d=q^j$ with $j\ge2$ is [charged](erdos1052-charged-layer-determination.md#a-uniform-multiplicity-budget-in-the-odd-binary-exponent), at every binary phase. Therefore the combined number of indices $q^j\mid m$ with $j\ge2$ and $kq^{j-1}\ge(e+3)\log_2p$ is $O_K(1+\log e/\log\log e)$. At $q=p$ all indices $j\ge2$ satisfy the last inequality for large $p$, because $e\le(\log p)^{O(1)}$. This proves the claimed bound on $\nu_p(\alpha)$ whether or not $p$ divides the seed. When $k\ge(e+3)\log_2p$, the same bound applies to the number of all charged layers.

For $G=J=1$, the [exact return valuation](erdos1052-even-fork-return-height.md#the-return-and-its-cofactor) is $v=\nu_p(2^{d+2}-1)$. Here $d+2<p$ eventually, by $d=O(e\log p)$. If $p$ divides the binary seed, write $h=\operatorname{ord}_p(2)/2$. The full order $2h$ divides $d+2$, with quotient prime to $p$, so lifting gives $v=\nu_p(2^{2h}-1)=\nu_p(2^h+1)$. Binary lifting now gives

$$\nu_p(2^\alpha+1)=v+\nu_p(\alpha).$$

Since $v=O(\log e)$, this is $O_K(\log e)$, as claimed. If $p$ does not divide the seed the conclusion holds directly. With general $G,H,J$ the layer result bounds the increment in the direct valuation above its first half-order; it leaves the first valuation to control.

## The signed-spine phase bound at $G=1$

Write $T=\nu_2(\alpha)$, $\ell=\nu_2(p^2-1)-1$, and let $\epsilon\in\{1,-1\}$ have $\epsilon p\equiv1\pmod4$. Suppose each binary tree supplying $p$ meets the [signed-spine condition](erdos1052-even-fork-return-dyadic-supply.md#a-high-phase-binary-supplier-must-spend-dyadic-cost). Its single supplying site has odd output $M_i p^{h_i}$ with $M_i$ supported on fixed exterior bases, there are no other repeated outputs along the spine, and the product of off-spine simple roots at each row is $1$ or $-1$ modulo $2^{T+1}$. Let $C_*$ be the largest path cost among these spines and let $M=\prod M_i$, a bounded positive integer. If $T+1\le\ell$, the phase bounds below are vacuous. Otherwise $2^{T+1}\nmid p-1$, so there is no direct binary supply and $\sum h_i=e-v$. Applying the signed-spine congruence and multiplying, when $C_*\le T$, gives

$$\epsilon_0 M p^{e-v}\equiv1\pmod{2^{T+1-C_*}}$$

for some sign $\epsilon_0$. Lifting gives $\nu_2(p^{e-v}-\epsilon^{e-v})=\ell+\nu_2(v)$ since $0<v<e=2^a$. When $M=1$, or when $\ell$ tends to infinity, the valuation of $\epsilon_0 M p^{e-v}-1$ is at most $\ell+\nu_2(v)+O(1)$. In the equality-sign case $\epsilon_0 M\epsilon^{e-v}=1$ this follows from lifting. In the other cases it follows from the bounded valuation of the fixed nonzero integer $\epsilon_0 M\epsilon^{e-v}-1$, once $\ell$ exceeds that bound. Therefore

$$ C_*\ge T+1-\ell-\nu_2(v)-O(1). $$

The [new bound on the returning base phase](erdos1052-even-fork-return-free-exterior-phase.md) gives $\ell=O(\sqrt{a\log p})$, or $O(\log(2a))$ for signed-binary-sparse $p$.

When both $\ell$ and $v$ are bounded, the same spine hypotheses instead give $C_*\ge T-O(1)$ for arbitrary fixed exterior cofactors $M_i$. Otherwise pass to fixed $\ell,v,\epsilon,\epsilon_0,M$ with $T+1-C_*\to\infty$. The congruence and $p^e\to1$ in $\mathbf Z_2$ imply $p^v\to\epsilon_0 M$. Take a 2-adic accumulation point $r$ of $p$, so $r^v=\epsilon_0 M$ and $r$ is algebraic. With $X=2^\ell$, the [exact normalised fork equation](erdos1052-even-fork-return-free-exterior-phase.md#exact-expansion-by-inversion) tends to $\log(\epsilon r)=-H X r^v$, a nonzero rational of valuation $\ell\ge2$. [Mahler's 2-adic Hermite–Lindemann theorem](https://carmamaths.org/resources/mahler/docs/014.pdf) would make its exponential transcendental, although that exponential is the algebraic number $\epsilon r$. This proves the bounded-phase claim. When $M>1$ and $v$ is unbounded, the signed-spine estimate above still allows bounded $\ell$.
