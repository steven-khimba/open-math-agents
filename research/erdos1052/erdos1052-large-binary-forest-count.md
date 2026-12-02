# Arbitrarily many large primes at fixed binary transfer

Let $a=v_2(n)$ for a unitary perfect number, and let $D$ be its binary transfer to the repeated odd bases. Fix a size cutoff $B\ge3$. Let $m$ count the simple primes above $B$ in the binary forest, including all depths, and let $M(B)$ count the Mersenne primes at most $B$. Then
\[
 a<2^m\left(2+\log_2\max(1,m)+\log_2D+\bigl(M(B)+\Omega(D)\bigr)\log_2B\right).
 \tag{1}
\]
For fixed $D$ and any fixed $k$, this forces at least $k$ distinct binary simple primes exceeding $2^{c_k\sqrt{a\log a}}$ for a sufficiently small $c_k>0$ and all sufficiently large $a$. At every fixed cutoff $B=a^\theta$ with $\theta>0$, there are at least $\log_2 a-O(\log\log a)$ such primes. The estimates allow arbitrary branching and width.

## Cutting by value and by cost

Let $L$ be the set of simple binary primes above $B$. It is closed under simple ancestors, since a simple child is always smaller than its parent. The boundary of $L$ consists of the simple roots outside $L$ and the simple children outside $L$ of rows in $L$. Let $H_B$ be its prime product. These boundary vertices are an antichain, all at most $B$. Each has a terminal descendant at most $B$, and the assigned terminals are distinct. At most $M(B)$ are Mersenne primes. Each remaining terminal contributes to the transfer and spends at least one of its $\Omega(D)$ valuation units. Thus
\[
 H_B\le B^{M(B)+\Omega(D)}.
 \tag{2}
\]

Take a cost $K$ occurring among the rows of $L$. Let $A\subseteq L$ consist of all rows in $L$ with cost at least $K$, and their simple ancestors. In particular $A$ is nonempty and closed under simple ancestors. Every $p\in A$ satisfies $p+1\ge2^K$, either from its own cost or because it is larger than a selected descendant. Write $C_A$ for the dyadic cost of $A$ and $C_{L\setminus A}$ for that of the other retained rows.

Cancellation of simple factors inside $A$ gives the exact equation
\[
 (2^a+1)\prod_{p\in A}(1+1/p)=2^{C_A}M_A,
 \tag{3}
\]
where $M_A$ is the product of the boundary simple primes of $A$, the seed's direct repeated output and the repeated outputs of rows in $A$. Expanding from $A$ to $L$ gives
\[
 M_A\prod_{p\in L\setminus A}(1+1/p)=2^{C_{L\setminus A}}D_L H_B,
 \qquad D_L\mid D.
 \tag{4}
\]
Both equations include roots outside the expanded set in its boundary. Equation (4) gives $M_A\le 2^{C_{L\setminus A}}D H_B$.

## Integer gap and shared cost

Equation (3) gives $2^{C_A}M_A>2^a+1$. The global dyadic budget gives $1\le C_A\le a+1$. If $C_A\le a$, the integral difference $M_A-2^{a-C_A}$ is at least one. If $C_A=a+1$, then $M_A-2^{a-C_A}\ge1/2$. In either case,
\[
 M_A-\frac{2^a+1}{2^{C_A}}\ge\frac14.
\]
In the other direction, (3) gives
\[
 M_A-\frac{2^a+1}{2^{C_A}}
 =M_A\left(1-\prod_{p\in A}\left(1-\frac1{p+1}\right)\right)
 \le M_A \sum_{p\in A}\frac1{p+1}
 \le 2^{-K}|A|M_A.
\]
Thus (4) proves the stronger, cut-specific inequality
\[
 K\le 2+\log_2|A|+\log_2(DH_B)+C_{L\setminus A}.
 \tag{5}
\]
The cost term spends only low-cost rows outside the high rows' ancestry. At $D>1$, the binary group cost is $a-\lfloor\log_2D\rfloor$, so $C_A\le a$ and the constant two in (5) improves to one.

For $m>0$, put $J=2+\log_2 m+\log_2(DH_B)$. List the retained row costs $c_1\le\cdots\le c_m$. Applying (5) at $K=c_j$ gives $c_j\le J+\sum_{i<j}c_i$, since every row outside $A$ has cost strictly below $K$. With $S_j=\sum_{i\le j}c_i$, this gives $S_j\le2S_{j-1}+J$ and then $S_m\le(2^m-1)J$. The expansion at $L$ gives $a< S_m+\log_2(DH_B)$. This proves (1), including $m=0$ directly from the expansion at $L$.

For the size consequences, use $M(B)=O(\log B/\log\log B)$ from the [smooth-seed estimate](erdos1052-unrestricted-width-cut.md#smooth-part-of-the-seed), and $m\le a+1$ from the dyadic budget. At $B=2^{c_k\sqrt{a\log a}}$, the parenthesis in (1) is $O(c_k^2a)+o_D(a)$ for fixed $c_k$. Choose $c_k$ sufficiently small that $m<k$ contradicts (1). At $B=a^\theta$ the parenthesis is $O_{D,\theta}((\log a)^2)$, proving the logarithmic count. If the transfer grows with $a$ and $\log D=O(a^{1-\eta})$ for fixed $0<\eta<1$, then (1) still gives $m\ge\eta\log_2 a-O(\log\log a)$ at $B=a^\theta$, since $\Omega(D)=O(\log D)$. These large primes may lie on the same path or at different depths. The argument does not force any of them to be a grandchild of a seed root.

## First-generation count or grandchild mass

Let $r$ count the simple seed roots, let $m_1$ count the immediate simple children above $B$, and let $G_{>B}$ be the product of all simple grandchildren above $B$. The same cut gives
\[
 a<2^{m_1}\left(2+2r+\log_2\max(1,r+m_1)+\log_2(DG_{>B})
              +(M(B)+\Omega(D))\log_2 B\right).
 \tag{6}
\]
To see this, take the retained set $L$ to be all simple seed roots and their immediate simple children above $B$. It is ancestor-closed. Its boundary primes are the smaller immediate children and the grandchildren of retained children, so their product is at most $G_{>B}B^{M(B)+\Omega(D)}$. Apply (5) at each cost $K$ among the $m_1$ retained children, selecting them by threshold together with their ancestors. The inactive part of $L$ spends at most $2r$ at seed roots, which [each have cost at most two](erdos1052-fixed-transfer-phase-carry.md), plus the costs of retained children below $K$. Thus the parenthesis in (6) bounds the constant in the recurrence for the retained children. Including the seed-root costs in the final expansion proves (6).

At fixed $D$, the [terminal count](erdos1052-fixed-transfer-upper-seed.md#why-mass-persists-for-one-full-generation) gives $r=O_D(\sqrt{a/\log a})$. For every fixed $k$, choose $B=2^{c_k\sqrt{a\log a}}$ with $c_k$ sufficiently small. If fewer than $k$ immediate children exceed $B$, equation (6) forces $\log_2 G_{>B}\ge a/2^k$ for all sufficiently large $a$. Thus there are either $k$ large immediate children or large grandchildren carrying a positive fraction of the logarithmic seed size. The bound depends on the number of large children, with no restriction on the total first-generation width.
