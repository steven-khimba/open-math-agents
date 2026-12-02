# Quadratic phase bounds at balanced transfer depths

Let $z$ be a simple root of the successor of an odd repeated origin $p^{e_p}$ in a unitary perfect number. Put $t=v_2(e_p)$, so $z\equiv1\pmod{2^{t+1}}$. Mark a nontrivial odd transfer factor $Q_v$ at each of a collection of distinct simple rows in its tree. Write $D=\prod_v Q_v$. These marked factors may have several receiving primes. All unmarked multipliers stay at their actual values.

Suppose all rows cost one, every odd transfer in the tree is marked, and the marked rows have the same depth $d$ from $z$, with the root at depth zero. For at least two marks, let $u_1,u_2$ be the two smallest values of $v_2(Q_v-1)$. Then
\[
 v_2(D-1)\ge\min(t-d,u_1+u_2).                              \tag{1}
\]
For a single mark the result holds with the second argument omitted. When there are just two marks and $t-d>u_1+u_2$, equality holds in (1). The bound is independent of the number of branches and the number of marked sites.

In particular, suppose the selected trees of a fixed repeated-prime component have this balanced structure, each tree's marks are powers of one $Q$ from a fixed finite set of odd integers, and $d\le b$ and $u_1+u_2\ge t-b$ for fixed $b$. This includes every such tree whose individual factors are $1\bmod 2^{\lceil t/2\rceil}$. The total transfer of each tree is $Q^h$ and (1) with odd-base lifting gives $2^{t-O(1)}\mid h$, at sufficiently high phases. Its valuation at every receiving prime has the same divisibility. Hence the [highest phase cut](erdos1052-dyadic-cycle-input.md#the-highest-phases-in-a-general-component) gives
\[
 \log I+\log J\gg H/M^k,                                   \tag{2}
\]
where $I$ is the external input, $J$ the omitted internal transfer, $H$ the largest origin log height, $M$ the largest odd part of an origin exponent, and $k$ the number of repeated origins. The phases need not be comparable. Relative to the single-path divisibility test, (2) permits arbitrary branch width and requires each marked factor to be neutral at only about half the available precision.

## The exact expansion

Write $Q_v=1+x_v$. At each row, retain the even multiplier formed by its full power of two and any unmarked odd factors, and set all $x_v=0$ to obtain positive odd values at every row. Let $z_0$ be the resulting root. For a nonempty set $B$ of marked rows, let $P_B$ be the union of their paths to $z$, inclusive. Expansion of the successor recurrences shows that the coefficient of $\prod_{v\in B}x_v$ in $z$ is the product of the retained multipliers on $P_B$ and the dummy row values at the immediate children outside $P_B$. Indeed the term must select the product at every ancestor in $P_B$, and only the constant value at its other children. All dummy values are odd. Consequently that coefficient has 2-adic valuation equal to the sum of the costs on $P_B$.

In the unit-cost case with no unmarked transfer, every dummy value is one. The expansion becomes
\[
 z-1=\sum_{\varnothing\ne B}2^{|P_B|}\prod_{v\in B}x_v.       \tag{3}
\]
At equal marked depth $d$ every singleton coefficient is $2^{d+1}$, and every nonsingleton coefficient has an extra factor of two. Divide (3) by $2^{d+1}$. Its linear sum is $0\bmod2^{\min(t-d,1+u_1+u_2)}$. Since the terms of degree at least two in $D=\prod_v(1+x_v)$ are divisible by $2^{u_1+u_2}$, equation (1) follows. With two marked sites and $t-d>u_1+u_2$, the product $x_v x_w$ is the unique surviving term modulo the next power of two, proving equality.

## Variable costs and unequal depths

The exact expansion also allows arbitrary costs and unmarked factors, with a weight for each marked site. Let $c$ be the least path cost from a mark to $z$, inclusive. For each mark let $w_v$ be its singleton coefficient divided by $2^c$. This is a positive integer. A nonsingleton path union has cost at least $c+1$, since it strictly contains at least one path of cost at least $c$. Putting $u=\min_v v_2(Q_v-1)$ yields
\[
 \frac{z-z_0}{2^c}\equiv\sum_v w_v(Q_v-1)\pmod {2^{2u+1}}.
\]
Take $c\le t$, set $\sigma=\min(t+1-c,2u)$, and define the odd integer $K=1+(1-z_0)/2^c$. It is odd because the expansion implies $z_0\equiv z\equiv1\bmod2^{c+1}$. The weighted product satisfies
\[
 \widetilde D=\prod_v Q_v^{w_v}\equiv K\pmod{2^\sigma}.        \tag{4}
\]
In fact its linear term is the displayed linear sum, while every higher term has valuation at least $2u$. One may replace $w_v$ by the least positive representative of its class modulo $2^{\max(0,\sigma-v_2(Q_v-1))}$ without changing (4), by lifting at the odd base $Q_v$. With unit costs and no unmarked transfer, the original weights are $2^{d_v-d_{\min}}$ at depths $d_v$.

For a cut $A$ of fixed repeated origins, let $I_A,J_A,O'_A$ be respectively its external input, omitted internal transfer and selected external output. Assume all selected factors are supported on the fixed ambient prime set. Direct transfers at an origin can be omitted or included as neutral factors, since each prime dividing its successor is $1\bmod 2^{t_p+1}$. Write $P_A=\prod(\widetilde D/D)$ and $K_A=\prod K$ over the selected trees rooted in $A$. Let $\sigma_A$ be the minimum of their $\sigma$ and the $t_p+1$ for origins in $A$. Then
\[
 \frac{I_AJ_AK_A}{O'_A P_A}\equiv1\pmod{2^{\sigma_A}}.         \tag{5}
\]
The quotient cannot be one if $P_A\le2^{C_A-1}$, where $C_A$ is the cut's total dyadic cost. Indeed $I_A/O'_A>2^{C_A-1}$ by the [group cost identity](erdos1052-compressed-suppliers.md#each-repeated-origin-strictly-loses-size), and $|K_A|\ge1$. For example, a sufficient condition imposed separately at each origin is $\prod(\widetilde D/D)\le2^{C_p-1}$, with $C_p$ the group's cost. This allows unbalanced trees when their excess weights are small enough.

The quotient of (5) without $K_A$ is supported on the fixed ambient set. Its signed coefficients have size $O(1+\log I_A+\log J_A)$ under the same bound on $P_A$. Hence the [weighted estimate for affine corrections](erdos1052-branching-affine-phase-cut.md#effective-bounds-with-moving-or-fixed-corrections) applies to (5) with moving last base $K_A$. A fixed prime support for $K_A$ gives the ordinary bound $\sigma_A\ll\log(2+\log I_A+\log J_A)$. To see why its coefficient bound is still uniform, write $C_T$ and $U_T$ for the original cost and unselected odd output of a selected tree. Its dummy root satisfies $z_0\le2^{C_T}U_T$, and $|K|\le z_0$. Multiplying over the cut gives $|K_A|\le2^{C_A}J_A O_A/O'_A$, where $O_A$ is complete external output. Finally $2^{C_A}O_A<2I_A$. Thus $\log|K_A|=O(1+\log I_A+\log J_A)$. Whenever each selected tree has $\sigma\gg t$ up to fixed additive error, the [phase cut](erdos1052-mixed-direction-phase-cuts.md#choosing-the-phase-cut) gives a power lower bound in $H$ with bounded $M$.

## A sharp two-leaf example

There is a local prime fork at phase $37$ with receiver factors $Q_1=7$ and $Q_2=438530697733987$. The simple children are $13$ and $877061395467973$, and their simple parent is $22803596282167297$. All three successors have cost one, the terminal transfers are exactly $Q_1$ and $Q_2$, and the root divides $5^{11401798141083648}+1$ to valuation one. Neither child divides the same successor directly. These primes and congruences can be checked with PARI/GP. Both individual perturbations have valuation one, and their product minus one has valuation exactly two. This tests that a high source phase alone cannot replace the quadratic precision in (1) for branched trees.

The same obstruction exists to arbitrarily high precision among integer branching recurrences even with fixed receiving primes. Take $Q_1=7$ and $Q_2=19^j$, choosing a positive odd $j$ so that $19^j\equiv7/13\pmod {2^T}$ for any $T\ge3$. Such $j$ exists because $19\equiv7/13\equiv3\pmod8$ and $19^2$ generates $1\bmod8$ modulo $2^T$, by lifting. The root is $52\cdot19^j-27\equiv1\pmod{2^{T+2}}$ but $7\cdot19^j-1\equiv36/13\pmod{2^T}$ has valuation two. This modular construction imposes neither primality of its rows nor the full unitary perfect balance.
