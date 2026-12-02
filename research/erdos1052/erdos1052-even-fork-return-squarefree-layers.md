# Squarefree binary layer count for a returning fork

Keep the hypotheses of the [binary layer supply argument](erdos1052-even-fork-return-binary-layers.md). Thus the sole growing repeated base is $p$, its exponent is $e=2^a\to\infty$, its outside demand is $D_p=e-v$, and the fixed odd product in its local fork is $K=GHJ$. Write the binary exponent as $\alpha=k m$ with $k$ a power of two and $m$ odd. Then uniformly in the binary forest,

$$\omega(m)=O_K(1+\log e/\log\log e).$$

If $k$ exceeds a sufficiently large fixed multiple of $\log e$, the bound improves to $\omega(m)\le\log_2\log e+O_K(1)$. The constants also allow a bounded number of layers spending fixed exterior transfer. This argument allows arbitrary branching and does not assume the selected layers have large squareful parts.

## Combining the local and binary abundance identities

Put $\delta=\log_2\mathcal A$ for the log-abundance of the four physical fork rows, and write $C$ for their total dyadic cost. Thus

$$0<\delta=C+\log_2K-D_p\log_2p\ll1/p.$$

A charged binary layer at index $d\mid m$ which sends no factors to fixed repeated primes has transfer $p^L$ with $1\le L\le D_p$. Write $B_d$ for its simple abundance and let $R_d$ be the log of its seed factor divided by $2^{k\varphi(d)}$, in base two. Combining the two exact abundance identities gives

$$D_p\log_2 B_d+L\delta=N+L\log_2K-D_p R_d\tag{1}$$

for an integer $N$. The left side lies in $(0,O(e))$. Every layer that spends fixed exterior transfer can be discarded at an additive cost bounded by the fixed receiving exponents.

Whenever a collection of the remaining layers satisfies $\log_2 B_d\ge2^{-Z}$ with $e/p=o(2^{-Z})$, deleting all paths from $p$ suppliers to the seed roots leaves a pure forest of log-abundance at least $2^{-Z}/2$. As in the [high-layer proof](erdos1052-even-fork-return-binary-layers.md#a-count-of-layers-with-small-seed-correction), this forces a Mersenne terminal of exponent $Z+O(1)$. Such terminals are distinct between layers. The number of layers in the collection is therefore $O(1+Z/\log(2+Z))$.

## Large dyadic part

For a squarefree $d$ with $\mu(d)=1$, the cyclotomic formula gives

$$0<R_d=\sum_{h\mid d}\mu(d/h)\log_2(1+2^{-kh})\ll 2^{-k}.$$

The term at $h=1$ dominates because all other indices are at least three. In (1), $N+L\log_2K$ is thus positive. It is at least $e^{-O_K(1)}$ by the positive integer gap if $K=1$, and otherwise by [Matveev's estimate](https://www.mathnet.ru/eng/im314) in the two fixed bases 2 and $K$. Its coefficients are $O_K(e)$ by (1). When $k\ge C_K\log_2 e$ for sufficiently large $C_K$, subtracting $D_pR_d$ and $L\delta$ costs less than half that lower bound. After division by $D_p$ this gives $\log_2 B_d\ge e^{-O_K(1)}$. The terminal count above applies with $Z=O_K(\log e)$.

For $k\ge4$ every [positive noninitial layer is charged](erdos1052-pure-prime-square.md#consequences-for-transfer-and-the-k2-branch). The even nonempty subsets of the $\omega(m)$ distinct odd prime factors give $2^{\omega(m)-1}-1$ such squarefree layers when $m>1$. Applying the count and allowing the boundedly many fixed exterior charges gives $\omega(m)\le\log_2\log e+O_K(1)$.

## Smaller dyadic part

Suppose $k<C_K\log_2 e$. For a squarefree $d$ with $\mu(d)=-1$ and least prime factor $q$, write

$$R_d=-\log_2(1+2^{-k})+R'_d,\qquad 0<R'_d\ll 2^{-kq}.$$

The term at $h=q$ in $R'_d$ is positive, while all negative terms have indices at least $q^2$. The sum of the latter is smaller than the $q$ term, using the geometric tail and $q\ge3$. Then (1) gives a strictly positive logarithmic form

$$N'+L\log_2K+D_p\log_2(2^k+1)
 =D_p\log_2 B_d+L\delta+D_pR'_d>0,$$

where $N'$ absorbs the integer $-kD_p$. Its integer coefficients are $O_K(e(k+1))$. Matveev in 2, $K$ and $2^k+1$ gives a lower bound $2^{-O_K(k\log e)}$, with the trivial base omitted when $K=1$. The last base has log height $O(k)$, and $\log(e(k+1))=O(\log e)$. If $q\ge C'_K\log_2 e$ with $C'_K$ sufficiently large, $D_pR'_d$ is less than a quarter of that bound. The same holds for $L\delta\ll e/p$ because $k=O_K(\log e)$ and $e\le(\log p)^{O(1)}$. Thus $\log_2 B_d\ge2^{-O_K(k\log e)}$, and $Z=O_K(k\log e)$ suffices for the terminal count.

Let $r$ be the number of primes dividing $m$ above $C'_K\log_2 e$. Their odd subsets give $2^{r-1}$ negative squarefree layers when $r>0$. These layers are charged at every binary phase. At $k=1$ all noninitial layers are charged. At $k=2$ [the sole squarefree negative exception is index 3](erdos1052-pure-prime-square.md#pure-negative-squarefree-layers-at-k2), below the cutoff. At $k\ge4$ the [pure negative condition](erdos1052-pure-prime-square.md#consequences-for-transfer-and-the-k2-branch) requires $315\mid d/\operatorname{rad}(d)$, impossible for squarefree $d$. Consequently the terminal count bounds $r\le2\log_2\log e+O_K(1)$ even after allowing fixed exterior charges. The primes below the cutoff contribute $O_K(\log e/\log\log e)$ by the elementary prime counting bound. This proves the asserted uniform estimate.
