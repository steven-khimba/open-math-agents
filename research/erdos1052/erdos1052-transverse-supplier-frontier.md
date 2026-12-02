# The frontier cost of transverse transfer

Fix two repeated bases $S=\{p,q\}$ and group their repeated origins with their simple forests. Write $e_i=2^{t_i}m_i$ for their exponents, with the odd parts $m_i$ uniformly bounded. Let $I$ be the external odd input into the pair, $J$ the omitted internal transfer, and $W=\log I+\log J$. Set $H=\max_i e_i\log i$. For a whole strongly connected component, $I\le D_{2^a}$ where $D_{2^a}$ is the binary transfer.

As in the [neutral determinant bound](erdos1052-neutral-transfer-determinants.md), partition part of the transfer from each origin into disjoint nontrivial products supported on $S$. A chosen product from phase $t_i$ must be $1\bmod2^{\max(0,t_i-b)}$ for fixed $b$. Assume each product is supplied by at most $r$ distinct simple rows. The products may mix receiving directions, occur at interior rows, and use arbitrarily many branches. Direct supply can be counted in $J$.

For a nonempty cut $A\subseteq S$, let $I_A,J_A,O'_A$ be its external input, omitted internal transfer and selected external output. Write $W_A=\log I_A+\log J_A$, $\tau_A=\min_{i\in A}t_i$, and $d_A$ for the signed exponent vector of $I_AJ_A/O'_A$. A selected product from $A$ is transverse when its exponent vector is not parallel to $d_A$. Fix any finite set of primes $R\supseteq S$. Retain the repeated origins in $A$, and for each transverse product, retain a simple row giving its largest factor in that product together with that row's simple ancestors. Ties are arbitrary. One may also retain any other simple rows and their ancestors provided their logarithmic heights exceed the threshold below. Let $Z_A$ be the product of the unretained simple children of retained rows, times the previous odd output at retained rows to repeated primes outside $R$. This counts every such boundary factor with its physical multiplicity.

Put $F_H(z)=z(1+\log^+(H/z))$ for $z\ge1$, with $\log^+(x)=\max(0,\log x)$. For the full pair $S$ and the singleton $A_h$ of higher phase, the bounds are
\[
 2^{\tau_A}\ll rW_A F_H(1+\log Z_A),\qquad
 H\ll Wr^2 F_H(1+\log Z_S) F_H(1+\log Z_{A_h}).             \tag{1}
\]
The implied constants depend on $S,R,b$ and the bound on the odd parts. When the source phases differ by a bounded amount, the stronger estimate is
\[
 H\ll Wr F_H(1+\log Z_S).                                  \tag{2}
\]
For example, bounded $r$ and frontier logarithms bounded by a fixed power of $\log H$ exclude growing $H$ with $W\le H^{1-\epsilon}$ for any fixed $\epsilon>0$. No bound on the width of the forest or on the number of chosen products enters these estimates.

## Retaining the transverse suppliers

If the cut has no transverse product, the [aligned case](erdos1052-neutral-transfer-determinants.md#two-bases-with-different-phases) already gives $W_A\gg2^{\tau_A}$ and the first assertion of (1). Otherwise write $\sigma_A=\max(1,\tau_A-b)$ and set
\[
 m_A=2^{\max(0,\sigma_A-\min_{i\in S}(v_2(i^2-1)-1))}.
\]
Each transverse determinant with $d_A$ is a nonzero multiple of $m_A$. Since $O'_A<I_A$, we have $\lVert d_A\rVert_1\le2W_A/\log3$. An exponent vector of a chosen product $Q$ has norm at most $\log Q/\log3$. The determinant therefore implies $\log Q\ge m_A(\log3)^2/(2W_A)$. Its strongest simple supplier gives a factor of log size at least
\[
 T_A=\frac{m_A(\log3)^2}{2rW_A}.
\]
That row and all its ancestors have log height at least $T_A$. The repeated origins have this lower bound too, since $m_A\le2^{\tau_A}$ and $W_A\ge\log3$.

After multiplying the retained successors, all retained simple primes cancel via their unique suppliers. Cancel as well all valuations that the retained rows send to repeated origins in $A$. The abundance $\mathcal A$ of retained physical rows is exactly
\[
 \mathcal A=\frac{2^c U Z_A}{P},\qquad 1<\mathcal A<2,
\]
where $c$ is its dyadic cost, $U$ is the product of retained outputs to repeated primes in $R\setminus A$, and $P$ is the remaining demand on $A$. Thus $P,U$ are supported on fixed bases, $\log P\le2H$, and every factor in the positive integer numerator is at most $2P$. [Matveev's weighted estimate](https://www.mathnet.ru/eng/im314) for the positive form $\log\mathcal A$ uses the fixed bases $\{2\}\cup R$ and the last base $Z_A$ with coefficient one. This gives
\[
 -\log\log\mathcal A\ll_R F_H(1+\log Z_A).
\]
If $Z_A=1$ the ordinary bound on the fixed bases gives the same inequality. This is the weighted coefficient estimate used in the [two-sided supplier bound](erdos1052-two-sided-chains.md#the-bound-from-the-descendants).

On the other hand $\log\mathcal A\le N\exp(-T_A)$ with $N$ the number of retained physical rows. Every such odd row has cost at least one, and the total cut cost satisfies $C_A\log2\le\log I_A+\log2\le2H+\log2$. So $\log N=O(\log(2+H))$, which is absorbed by $F_H(1+\log Z_A)$. Comparing the two bounds and using $m_A\gg_{S,b}2^{\tau_A}$ proves the first assertion of (1).

For the full pair the phase is $t_{\min}$ and the cut budget is $W$. The higher-phase singleton has budget at most $W+O(2^{t_{\min}})$, since only the other group's outgoing log weight can add to its input, and that is bounded by its entire log height. Apply the full bound first and substitute it in the higher-phase bound to prove the second assertion of (1), using $H\ll2^{t_{\max}}$. With comparable phases apply the full bound alone to obtain (2).

## Bounds on allowable omitted branches

Each frontier simple root is at most the product of its omitted subtree's dyadic multipliers and odd repeated outputs. Thus $Z_A\le 2^{C_{\partial}}D_{\partial}O_{\mathrm{mov}}$, where $C_{\partial},D_{\partial}$ are the combined dyadic cost and odd repeated output of the omitted subtrees under that frontier, and $O_{\mathrm{mov}}$ is the retained output outside $R$. Its log size is at most $\log I_A$, since it is part of the full output from $A$. This comparison does not require factoring any moving frontier prime.

Another convenient hypothesis is that each frontier simple root is polynomially bounded in $H$ at both cuts. The number of frontier roots is at most $C_A\ll1+W_A$, so $\log Z_A=O(W_A\log H)$. The one-cut bound then gives $2^{\tau_A}\ll r W_A^2(\log H)^2$. Combining the full and higher-phase cuts now gives
\[
 W\gg\frac{H^{1/4}}{r^{3/4}(\log H)^{3/2}},
\]
and with comparable phases it gives $W\gg H^{1/2}/(r^{1/2}\log H)$. This allows arbitrarily many omitted subtrees. In a different regime, if no omitted subtree contains a selected transfer, then $\log Z_A=O(W_A)$: the omitted odd output divides $J_AO_A/O'_A$, with $O_A<I_A$ the full external output. The same calculation improves the log factors to $(\log H)^{3/4}$ and $(\log H)^{1/2}$ respectively.

The argument detects moving factors on the ancestry frontier. A substantial unselected branch can have log height comparable to a large transverse supplier and can still satisfy the estimates.
