# External input bounds for branching transfer trees

Fix a finite set $S$ of repeated odd primes. A group consists of its repeated origin $p^{e_p}$ and all its simple descendants, with $t_p=v_2(e_p)$. Write $I$ for the odd input into these groups from other groups, including the binary origin. In their simple trees select any collection of odd transfer factors at physical rows, combining factors at the same row into one. Require all selected factors to be supported on $S$. Unselected factors may supply arbitrary repeated bases. Let $J$ be the product of all remaining internal transfers to $S$ from these groups. Internal direct transfers can be left in $J$ or selected, in which case they are automatically $1\bmod 2^{t_p+1}$ at their origin $p^{e_p}$.

The following operation allows the selected sites to branch, occur at interior rows, and send to several receiving primes. In each simple tree with selected sites, designate one marked factor $Q$ and replace every other selected factor by any positive odd representative of its residue modulo $2^{t_p+1}$. These replacements are only used to compute a congruence. Do not change any unselected factors. After replacement the root is an affine function $LQ-V$ of the designated factor. Let $c=v_2(L)$, which is the total cost of the path from the marked row to the simple root, inclusive. Assume $c\le t_p$. Denote by $R$ the product of the odd representatives in that tree, by $U$ its full unselected transfer, and by $C$ its full original dyadic cost. Define the odd rational correction
\[
 K_{\rm tree}=\frac{R(V+1)}{L}.
\]

## The corrected residue and its sign

Every modified subtree has positive odd value at positive odd $Q$ because its local multiplier is even. Each off-path subtree therefore has root no greater than the product of all its dyadic multipliers and surviving odd factors. Multiplying these disjoint bounds along the active path gives $L\le 2^C U R$. Also $V\ge1$ by the affine recurrence along that path. As the original simple root divides $p^{e_p}+1$, its order implies that the root is $1\bmod2^{t_p+1}$. The modified root remains in that class. Dividing $LQ\equiv V+1\pmod {2^{t_p+1}}$ by $2^c$ proves that $(V+1)/2^c$ is odd and gives
\[
 \text{full selected transfer of the tree}\equiv K_{\rm tree}\pmod {2^{t_p+1-c}},
 \qquad K_{\rm tree}\ge \frac{2^{1-C}}{U}.                 \tag{1}
\]
The congruence includes all the original marked factors, since the product of the replaced ones is congruent to $R$.

Take a nonempty cut $A\subseteq S$. Write $I_A$ for its full odd input, $O_A$ its full odd output to the exterior, $O'_A$ the selected part of that output, $J_A$ its omitted internal transfer and $C_A$ its total dyadic cost. Let $K_A$ be the product of the corrections for all selected trees rooted in $A$. Put $\sigma_A$ equal to the minimum of the $t_p+1$ for origins in $A$ and the $t_p+1-c$ for selected simple trees rooted there. Column balance and (1) give
\[
 \frac{I_AJ_A}{O'_A}K_A\equiv\prod_{p\in A}p^{e_p}\equiv1\pmod{2^{\sigma_A}}. \tag{2}
\]
The left side is strictly greater than one. Indeed, let $r$ be the number of selected simple trees in $A$ and $C_*$ their total dyadic cost. Their $U$ products divide $J_A O_A/O'_A$, because each unselected transfer either stays inside the cut or leaves it. The [group cost identity](erdos1052-compressed-suppliers.md#each-repeated-origin-strictly-loses-size) is $I_A/O_A=2^{C_A}/\mathcal A_A$, where $1<\mathcal A_A<2$ is the abundance of the cut's physical groups. Therefore
\[
 \frac{I_AJ_A}{O'_A}K_A\ge \frac{2^{r+C_A-C_*}}{\mathcal A_A}>1.                \tag{3}
\]
Every repeated root in $A$ costs at least one unit, so $C_A-C_*\ge1$. This removes the potential exact cancellation between the correction and the input ratio, even when individual corrections are smaller than one or have moving support.

## Effective bounds with moving or fixed corrections

Write $W_A=\log I_A+\log J_A$ and $Z_A=1+h(K_A)$, where $h$ is absolute logarithmic height. The ratio $I_AJ_A/O'_A$ is supported on $S$, since every receiving base in $A$ lies in $S$ and every selected transfer is supported on $S$. Also $O'_A\le O_A<I_A$, so the absolute signed exponents of this ratio are $O_S(1+W_A)$. Applying [Yu's weighted 2-adic estimate](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf#page=3) to the nonzero expression in (2) minus one gives
\[
 \sigma_A\ll_S Z_A\left(1+\log^+\frac{1+W_A}{Z_A}\right).                     \tag{4}
\]
For (4), order the fixed prime bases first and the moving rational $K_A$ last with coefficient one. This is the same coefficient-one optimisation as in the [exact cut-gap bound](erdos1052-dyadic-gap.md#large-retained-cost-forces-a-large-exact-gap). If $K_A=1$ the ordinary fixed-base logarithmic bound suffices.

In particular, suppose the per-tree corrections all lie in a fixed finite set of positive rationals and $c\le\theta t_p+b$ at every selected tree, for fixed $0\le\theta<1$ and $b$. There are at most $C_A$ selected trees in the cut. Hence their correction product has height $O(C_A)$ and all its prime factors lie in a fixed finite set. Since $C_A\log 2\le\log I_A+\log 2$, the ordinary fixed-base 2-adic estimate applied to (2) now gives
\[
 W_A\gg 2^{\tau/L_0},\qquad \tau=\min_{p\in A}t_p,                           \tag{5}
\]
with an effective fixed $L_0\ge1$. Here $\sigma_A\ge(1-\theta)\tau+1-b$, and bounded phases are absorbed using $I_A\ge3$.

The [phase cut with a power input bound](erdos1052-mixed-direction-phase-cuts.md#choosing-the-phase-cut) now applies unchanged to (5). Explicitly, let $M=\max_p \operatorname{odd}(e_p)$, let $H=\max_p e_p\log p$, and put $k=|S|$. Start with the maximum phase and add successively lower phases while the next one is at least $\tau/(2L_0)-\log_2 M$, with $\tau$ the current minimum. The discarded sources together have log height $O_S(2^{\tau/(2L_0)})$. These sources are the only extra possible input to the selected cut beyond $I$. Consequently (5) gives
\[
 \log I+\log J\gg H^\eta M^{-\gamma},
 \quad \eta=\frac{1}{L_0(2L_0)^{k-1}},\quad \gamma=\eta+2/L_0.                 \tag{6}
\]
The shapes, heights and number of vertices in the trees are unrestricted by (6) beyond the affine path cost and the correction hypothesis. For a whole strongly connected component, replace $I$ on the left by the overall binary transfer $D_{2^a}$ if desired.

The same comparison also gives a bound for moving correction products. Keep the path bound $c\le\theta t_p+b$ but set $Z=1+\max_{A\subseteq S}h(K_A)$, which admits cancellation within each origin's product. The function $z\mapsto z(1+\log^+(B/z))$ is nondecreasing for fixed $B>0$. Thus (4) with $Z$ replacing $Z_A$ gives $W_A\ge c_0 2^{\tau/L}$ with $L=C_0 Z\ge1$ and positive constants $c_0,C_0$ depending only on $S,\theta,b$. Repeating the phase cut, the discarded-source comparison works when $\tau/L$ exceeds a fixed constant. When it does not, use $\log I\ge\log 3$ as before. In both cases
\[
 \log I+\log J\gg 2^{t_{\max}/[L(2L)^{k-1}] - 2\log_2 M/L}.               \tag{7}
\]
For example, bounded $M$ and $Z=O((\log H)^\alpha)$ with $\alpha<1/k$ force $\log I+\log J\ge\exp(c(\log H)^{1-k\alpha})$ for some $c>0$ at large $H$. This is a stronger lower bound than logarithmic growth even though the correction support may move.

## Examples with genuine branching

Suppose all rows in a selected tree cost one, every odd transfer in it is selected, and all its selected factors except the designated one are individually $1\bmod2^{t_p+1}$. Replacing those factors by one collapses every subtree off the active path to value one. It reduces the affine expression to $2^cQ-(2^c-1)$, regardless of the original number or position of its branches and other marks. Therefore $K_{\rm tree}=1$. These trees can have arbitrarily many branches and charged sites for purposes of (6).

For an exact local example take source $5^{194448}$, with $t_p=4$. The prime root $388897$ divides $5^{194448}+1$ and has distinct simple children $337,577$ because $388898=2\cdot337\cdot577$. Their odd transfers are $13^2$ and $17^2$. The latter is $1\bmod32$. After replacing it by one the affine root is $4\cdot13^2-3=673\equiv1\pmod{32}$. Thus the full selected output is $1\bmod8$ as predicted. This is a local branching tree and source divisibility.

Another finite-correction regime is obtained by adjusting the non-designated marks to bounded odd residues and bounding the adjusted off-path products and the active path costs. Formula (4) retains a quantitative cut constraint when those corrections vary. The argument still leaves families with many genuinely non-neutral marks of large residue representatives and correspondingly large correction height.
