# Dominant physical cycles require off-spine return mass

Use the exact residual row ledger of a candidate unitary perfect number. Let $p_1,\ldots,p_z$ be distinct repeated donors on a grouped directed cycle, with indices modulo $z$. For each edge choose one actual physical payment $p_{i+1}^{u_i}$ sent by the repeated row $p_i^{e_i}$ itself or by one of its simple descendants. If it is indirect, retain the repeated row and the unique simple path to the physical supplier. Denote the union of those paths, including their repeated origins and final supplier rows, by $U$. Different donor groups have disjoint simple paths by the unique parent property. Denote

$$
 W_i=u_i\log p_{i+1},\quad W_{\min}=\min_i W_i,\quad
 E_i=e_i\log p_i,\quad
 B_i=(e_i-V_{ii})\log p_i.
$$

Thus $B_i$ is the outside-self incoming height of group $i$, and $E_i-B_i$ is all its self-return mass. Let $J$ be the log weight of actual genuine input from outside these $z$ complete donor groups, including the binary transfer assigned to them. Let $L$ be the total cross-output log weight of the chosen donor groups except for the selected cycle payments. It may include cross-payments to groups outside the cycle. This is measured in the exact grouped ledger, where each group's cross-output is less than $B_i$. In particular

$$
 L\le\sum_i(B_i-W_i).
$$

Let $R_{\rm off}$ be the total self-return log weight to the cycle's repeated donors from simple rows of their own groups outside their chosen paths. Self-return packets whose sending rows are on the chosen paths are not included.

## The physical cut eliminates all on-spine returns

Every row retained in $U$ has log height at least $W_{\min}$: each simple ancestor exceeds its child and the final supplier of $p_{i+1}^{u_i}$ is larger than that payment, by the positive dyadic cost of its successor. The exact physical cut is

$$
 A_U=2^{K_U}O_U/I_U>1.
$$

The integer gap $2^{K_U}O_U-I_U\ge1$ and the high row values show

$$
 \log I_U\ge W_{\min}-\log(2(a+1))
$$

when $W_{\min}\ge\log(a+1)$; for smaller $W_{\min}$ the same inequality is trivial. Indeed $\log A_U\le (a+1)e^{-W_{\min}}$ and $A_U-1\le2\log A_U$ once $\log A_U\le1$, up to enlarging the displayed absolute factor if needed.

Every retained simple row has its true parent inside $U$, so all incoming odd payment to $U$ lands at a repeated donor. Such a payment comes from an exterior group, from an unselected cross-payment in the cycle groups, or from an off-path self-return. All selected large cycle payments are internal to $U$. Any self-return or other cross-payment whose physical sender is also in $U$ cancels in the physical cut. Consequently

$$
 \boxed{\ R_{\rm off}\ge W_{\min}-J-L-\log(2(a+1)).\ }       \tag{1}
$$

This applies even when the chosen spines themselves carry large self-return valuations or have many side branches. In particular suppose $
\max B_i=H$, $\min B_i\ge cH$ for a fixed positive $c$, and each selected physical packet has $W_i\ge(1-\epsilon)B_i$. Then $L\le z\epsilon H$ and

$$
 R_{\rm off}\ge [c(1-\epsilon)-z\epsilon]H-J-\log(2(a+1)).
$$

For bounded $z$, $J=o(H)$ and $\epsilon=o(1)$, a comparable-height near-monopoly cycle therefore requires off-spine self-return of order $H$. It cannot occur when the aggregate self-return height $\sum_i(E_i-B_i)$ is $o(H)$, or when almost all such return comes from the chosen physical paths. At least one donor has full row height exceeding its outside-self height by order $H/z$. This is a result about actual physical concentration, not about dominance of an aggregate grouped edge alone.

## Multiscale growth of off-spine self-returns

Let the positive off-spine self-return packet weights be $w_1\le\cdots\le w_m$, counting physical sending rows separately at their own donor base. For any $0<t\le W_{\min}$ enlarge $U$ by adding the simple ancestor paths of every such packet with $w_j\ge t$. Every newly added physical row has height at least $t$. The enlarged cut remains ancestor-closed at simple rows. All off-spine self-return receipts at or above $t$ are now internal, while $J$ and $L$ still bound the other possibly external categories. The same integer-gap argument gives

$$
 t\le J+L+\log(2(a+1))+\sum_{w_j<t}w_j
 \qquad(0<t\le W_{\min}).                                    \tag{2}
$$

Put $A=J+L+\log(2(a+1))$. Stop the sorted packet list before its first member at least $W_{\min}$. For each packet $w_j<W_{\min}$, evaluate (2) at $t=w_j$ to get $w_j\le A+\sum_{i<j} w_i$; ties only improve the displayed upper bound. Inductively $A+\sum_{w_j<W_{\min}}w_j\le A2^{m_<}$, where $m_<$ counts these strictly smaller packets. At $t=W_{\min}$ this yields

$$
 W_{\min}\le A2^{m_<},\qquad
 m_<\ge \log_2(W_{\min}/A).                                   \tag{3}
$$

A single huge off-spine repayment cannot bridge this hierarchy, because that repayment and its ancestors are retained at every smaller threshold. When $W_{\min}$ is exponential in a power of $a$ and $J+L$ is polynomially bounded, (3) forces many actual off-spine self-return rows. An arbitrarily branching forest is allowed, and physical rows of distinct donor groups do not merge. If $J+L$ is already a fixed fraction of the heavy cycle scale, (3) may give only a constant lower bound.

One may instead choose the largest physical packet on each aggregate edge. If that edge has grouped weight at least $W$ and at most $s_i$ physical suppliers, the chosen packet has weight at least $W/s_i$. But the other packets on the same grouped edge then still form part of $L$. This explicitly identifies why a dominant grouped cycle with many comparable physical packets need not satisfy the hypotheses for excluding a nearly pure physical cycle.

For a family of vertex-disjoint chosen cycles, their groups and off-spine physical sites are disjoint. Hence (3) also gives the aggregate cost

$$
 \sum_C\max\!\left(0,\log_2\frac{W_{\min,C}}
 {J_C+L_C+\log(2(a+1))}\right)
 \le b-\sum_C K_{U_C},
$$

where $b$ is the total residual dyadic cost. This does not require the exterior input terms of different cycles to be disjoint; the transfer lower bound is charged to physical rows belonging to its own cycle only. Overlapping cycles do not allow this unweighted summation.
