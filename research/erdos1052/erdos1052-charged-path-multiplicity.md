# A logarithmic bound for deleting charged paths

Let $D$ be the binary transfer of a unitary perfect number. For $r\mid D$ let $u_r=v_r(D)$, and let $E$ be any chosen set of receiving primes in the support of $D$. Define

$$
F(u)=\min\left(\sum_{j=1}^u\frac1j,\;8+6\log\log\max(3,u)\right)
\quad (u\ge1),\qquad F(0)=0,\qquad
\Lambda(E)=\sum_{r\in E}\frac{F(u_r)}{r-1}.
$$

After deleting the binary simple suppliers of the primes in $E$ and their simple ancestors, the retained simple abundance $P$ and original simple abundance $A$ satisfy

$$
P\le A\le e^{\Lambda(E)}P.
$$

Every retained simple vertex still has all of its simple children. The retained forest has no output to the receiving primes in $E$. There is no bound on width, depth, number of terminals or sizes of the transfer primes. The logarithm of the deletion factor grows only as $O(\log\log u_r)$ at a fixed receiver, rather than linearly in the number of copies transferred.

## Counting distinct suppliers before deleting their paths

Assign each simple row marked for deletion as a direct supplier to one prime $r\in E$ which it supplies. Each such row assigned to $r$ spends a different valuation unit at $r$, so at most $u_r$ rows are assigned there. Sort their primes as $p_j=2r m_j-1$, with $m_1<m_2<\cdots$. Divisibility by $2r$ follows from $r\mid p_j+1$ and oddness of $p_j$.

Along the ancestors of a marked prime $p_j$, a parent of $q$ is at least $2q-1$. The product of abundance factors along a path with the minimum step is telescopic. The total factor for this marked prime and its ancestors is at most $(p_j+1)/(p_j-1)$. Its logarithm is at most

$$
\frac{2}{p_j-1}=\frac1{r m_j-1}\le\frac1{(r-1)m_j}.
$$

The trivial bound $m_j\ge j$ gives the harmonic estimate. For $m_j>1$, apply the [Montgomery–Vaughan Brun–Titchmarsh inequality](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf) at $x=2r m_j$ in the reduced class $-1\bmod2r$. Since $\varphi(2r)=r-1$ and $r\ge3$,

$$
j\le\frac{4r m_j}{(r-1)\log m_j}\le\frac{6m_j}{\log m_j}.
$$

Thus $m_j\ge j\log j/6$ for $j\ge2$. For $u\ge2$, summing the decreasing function $1/(x\log x)$ gives

$$
1+6\sum_{j=2}^{u}\frac1{j\log j}
\le1+6\left(\frac1{2\log2}-\log\log2+\log\log u\right)
<8+6\log\log\max(3,u).
$$

In the last inequality, $\log 2>2/3$ and $\log(3/2)<5/12$. The case $u=1$ uses only $m_1\ge1$. Sum the bounds over the receiving primes. An overlap of deleted ancestry paths reduces the total removed abundance relative to this sum. Direct seed transfers add no simple row to delete.

The same proof works in the full simple forest of the odd part, even for simple rows originating below repeated rows. In that case $u_r$ can be taken as the total exponent $e_r=v_r(n)$, because all odd sources together supply at most $e_r$ copies. Removing the repeated rows themselves additionally costs at most $\sum_{r}1/r^{e_r}$ in log abundance.

## A bound using only the two receiving supports

There is a complementary bound which drops the receiving multiplicities altogether. Write $S=\operatorname{supp}D\setminus E$, assume $E\ne\varnothing$, and set $R=\min E$ and $Z_T=\prod_{r\in T}r/(r-1)$ for either support $T$. Then

$$
\frac{P}{A}\ \ge\ 1-2Z_S(Z_E-1)
-\sum_{\substack{k\ge1\\(i_s)\in\mathbf Z_{\ge0}^{S}}}
   \min\left(\frac1R,\frac2{2^k\prod_{s\in S}s^{i_s}}\right).
$$

To see this, start the removed ancestry paths at the marked suppliers having no marked descendant. They are pairwise incomparable and each can be assigned a distinct terminal descendant $t$. If its starting row is $p$, its path has inverse abundance at least $(p-1)/(p+1)$. Since $p+1\ge2R$ and $p\ge t$, its relative deficit is at most $\min(1/R,2/(t+1))$. All removed vertices belong to these paths. The combined relative deficit is at most the sum, since $(1-x)(1-y)\ge1-x-y$ for deficits in $[0,1]$ and overlaps can only improve the bound.

Every terminal successor is even and supported on $\{2\}\cup E\cup S$. The total of $2/(t+1)$ over the possible successors with a factor in $E$ is at most $2Z_S(Z_E-1)$ by geometric series. The other successors give the displayed sum, which is convergent by the same calculation. This extends the [terminal-deletion estimate](erdos1052-uncapped-terminal-tail.md#extra-large-receiving-primes-with-small-reciprocal-mass) to an arbitrary split of the transfer support. One can take the better of this bound and $e^{-\Lambda(E)}$.

If $E=\operatorname{supp}D$, then $S$ is empty and the sum becomes at most $(\lfloor\log_2(2R)\rfloor+2)/R$. In fact the terms with $2^k\le2R$ each contribute $1/R$, and the geometric tail is less than $2/R$.

## Consequences from existing abundance gaps

Suppose simple forests with the retained transfer support avoid $[L,U)$, with $1<L<U\le2$. Put $W=D/2^{\lfloor\log_2D\rfloor}$. Since $A=W/(1+2^{-a})$ for $a=v_2(n)$, a candidate with

$$
L e^{\Lambda(E)}<W\le U
$$

must have

$$
2^{-a}>\frac{W}{L e^{\Lambda(E)}}-1.
$$

Indeed the retained abundance is less than $U$ and therefore below $L$, but it is at least $W e^{-\Lambda(E)}/(1+2^{-a})$. This lets an existing gap for a small retained support tolerate additional primes with many copies.

For a concrete unrestricted-width consequence, let $\eta=1/20000000000$, the [pure forest gap below two](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests). No transfer with $W\ge2-\eta/4$ and $\Lambda(\operatorname{supp}D)\le\eta/8$ can occur at $a\ge38$. In fact $2^{-a}<\eta/8$, and

$$
P\ge\frac{(2-\eta/4)e^{-\eta/8}}{1+\eta/8}
>(2-\eta/4)(1-\eta/4)>2-\eta .
$$

The logarithmic bound alone gives a useful explicit range. For a prime-power transfer $D=p^u$, the exclusion applies whenever $p-1\ge128/\eta$ and

$$
\log\log\max(3,u)\le\frac{\eta(p-1)}{192}.
$$

Here the two terms in $\Lambda$ are at most $\eta/16$ and $\eta/32$, and $D\le2^a+1$ already forces $a\ge38$. The admissible transfer multiplicity can grow doubly exponentially with $p$. For $p\ge10^{14}$ the terminal bound excludes the same mantissa window for every $u\ge1$. Indeed the pure erasure deficit is bounded by

$$
\frac{\log_2(2p)+2}{p}+\frac2{p-1}
<\frac{50}{10^{14}}+\frac2{10^{14}-1}<\frac{\eta}{8}.
$$

Both terms decrease beyond $10^{14}$. The resulting $P\ge A(1-\eta/8)$ yields the same contradiction to the pure gap.

Finally let $r$ be the least repeated odd base, $a\ge38$ and $r-1\ge8/\eta$. Use the full odd simple forest and erase every repeated receiver. The original odd abundance is $2/(1+2^{-a})$, the retained pure abundance is at most $2-\eta$, and the discarded repeated prime powers contribute log abundance at most $1/(r-1)\le\eta/8$. Thus every such solution satisfies the necessary condition

$$
\sum_{p\ \mathrm{repeated}}\frac{F(e_p)}{p-1}
\ \ge\ \log\frac{2}{(2-\eta)(1+2^{-a})}
        -\sum_{p\ \mathrm{repeated}}\frac1{p^{e_p}}
\ >\ \frac{\eta}{4}.
$$

This condition uses the actual receiving multiplicities and allows arbitrarily many repeated bases. A uniform bound on the binary exponent is still required for the full problem.
