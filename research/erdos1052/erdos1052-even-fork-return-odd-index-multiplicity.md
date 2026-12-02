# Counting all odd binary prime factors in a returning-fork family

Keep the hypotheses of the [binary layer supply argument](erdos1052-even-fork-return-binary-layers.md). Thus the sole growing repeated base is $p$, its exponent is $e=2^a\to\infty$, its outside demand is $D_p=e-v$, and the fixed odd product in its local fork is $K=GHJ$. Write the binary exponent as $\alpha=k m$ with $k$ a power of two and $m$ odd. Then counting repetitions gives

$$\Omega(m)=O(1+\log e/\log\log e),$$

with constants depending on the fixed exterior. This allows arbitrary branching and depths in the binary forest. The bound concerns the number of factors, and leaves their prime sizes open.

## Prime-power layers with a nonzero form

The [squarefree-layer count](erdos1052-even-fork-return-squarefree-layers.md) already gives the same order of bound for $\omega(m)$. We count the remaining prime-power indices $d=q^j\mid m$ with $j\ge2$. Every one is [charged](erdos1052-charged-layer-determination.md#a-uniform-multiplicity-budget-in-the-odd-binary-exponent). Discard the bounded number spending transfer at a fixed repeated prime. The rest each send $p^L$ with $1\le L\le D_p$. Let $B_d$ be the simple abundance of such a layer and set $B=kq^{j-1}$. Its cyclotomic log correction, in base two, is

$$R_d=\log_2(1+2^{-qB})-\log_2(1+2^{-B}),\qquad |R_d|\ll 2^{-B}.$$

Write $\delta=\log_2\mathcal A$ for the log-abundance of the four physical fork rows. Combining the local and binary abundance identities as in the squarefree count gives

$$D_p\log_2B_d+L\delta=N+L\log_2K-D_p R_d>0.$$

Here $N$ is an integer and $\delta=O(1/p)$. Take $B_0=C_K\log_2 e$ for a sufficiently large fixed $C_K$. There are only $O_K(\log e/\log\log e)$ pairs $(q,j)$ with $B<B_0$, since their $q^{j-1}$ are distinct prime powers at most $B_0$. This count follows by bounding the primes by $O(B_0/\log B_0)$ and the higher powers by $O(\sqrt{B_0}\log B_0)$.

When $B\ge B_0$ and $N+L\log_2K\ne0$, its absolute value is at least $e^{-O_K(1)}$, by a positive integer gap for $K=1$ or by [Matveev](https://www.mathnet.ru/eng/im314) in the two fixed bases 2 and $K$. Its coefficients are $O_K(e)$ by the abundance identity. The term $D_p R_d$ is negligible relative to this lower bound, so the form is positive. Also $L\delta=O(e/p)$ is negligible, as $e\le(\log p)^{O(1)}$. Thus $\log_2 B_d\ge e^{-O_K(1)}$. Pruning all $p$ suppliers and their ancestors costs $O(e/p)$ and forces a different pure Mersenne witness of exponent $O_K(\log e)$ for every such layer, as in the [binary layer supply argument](erdos1052-even-fork-return-binary-layers.md#a-count-of-layers-with-small-seed-correction). There are $O_K(\log e/\log\log e)$ witnesses.

## Prime-power layers with a zero form

The remaining case $N+L\log_2K=0$ requires $K=1$, since $K$ is odd and $L>0$. Put $P=\log_2 p$. If $B_0\le B\le P/3$ and $x=2^B$, the layer abundance is

$$\log_2 B_d=\log_2(1+1/x)-\log_2(1+x^{-q})-(L/D_p)\delta.$$

Prune the $p$ suppliers and their ancestors as above and denote the pure remainder by $A_d^*$. Its natural-log abundance satisfies $0.99<x\log A_d^*<1$ for large $p$. The upper bound follows from the displayed identity. For the lower bound the removed logarithm is $O(e/p)$, and $x e/p\le e p^{-2/3}\to0$. Also $x\log(1+x^{-q})=O(x^{-2})$ and $x\log(1+1/x)\to1$.

The [pure negative-layer terminal test](erdos1052-compressed-suppliers.md#consecutive-pure-layers-of-prime-power-index) uses only this strict logarithmic window and closure under simple children, so it applies to the pruned remainder even though its seed product has changed. In detail every row exceeds $x$. Odd $B$ makes all possible terminal exponents at least $B+2$, whose path bounds sum to less than $0.99/x$. For even $B$ the tails from exponents at least $B+3$ contribute less than $0.334/x$, forcing the terminal $2x-1$. That terminal contributes less than $0.502/x$. If it lacks a parent with successor below $8(2x-1)$, its additional path contributes less than $0.126/x$. The parent multiplier of $2x-1$ must therefore be 2, 4, or 6. The multiplier 4 gives a composite parent modulo 3, and 6 would supply a factor 3 below $x$. Thus $4x-3$ must be prime. These give the same forbidden residues for $B$ modulo 3 and 5 as in the linked terminal test. Its consecutive-scale argument then says that $B=kq^{j-1}$ and $qB$ cannot both satisfy these terminal conditions.

For each $q$, the indices with $B_0\le B\le P/3$ are consecutive. A zero form never occurs at two adjacent indices in this interval. Hence their total number over all $q$ is bounded by the number of nonzero forms and discarded fixed-exterior layers there, plus $\omega(m)$. This is $O(\log e/\log\log e)$ by the established counts.

Finally, when a zero form occurs at $B>P/3$, positivity gives $L\delta\le D_p|R_d|\ll e2^{-B}$. The returning leaf $s=H2^cp^v-1$ alone gives $\delta\gg 2^{-c}p^{-v}$. Thus $B\le vP+c+\log_2 e+O(1)\le (v+2)P$ for large $p$. Here $K=1$ implies $G=1$, so $c=o(P)$ by the [returning-fork expansion](erdos1052-even-fork-return-free-exterior-phase.md#the-quantitative-phase-bound). For a fixed $q$ there are at most $1+\log(3(v+2))/\log q$ possible powers in that interval. Write $w=\omega(m)$. Summing over the distinct $q\mid m$ uses

$$\sum_{q\mid m}\frac1{\log q}=O\left(1+\frac{w}{\log(2+w)}\right).$$

For example, split the primes at $\sqrt w$. With $w=O(\log e/\log\log e)$ and $v=O(\log e)$, the resulting total is $O(\log e/\log\log e)$. This closes the count of all repeated powers in $m$.
