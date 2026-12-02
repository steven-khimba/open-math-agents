# Receiver phase budgets for nonaligned transfers

Let $n$ be unitary perfect with binary exponent $a$. Use the [compressed groups](erdos1052-compressed-suppliers.md) of its repeated odd bases. Let $A$ be any nonempty set of such groups and $i_q$ the exterior valuation supplied at a repeated base $q\in A$. A packet is the valuation $m$ supplied at $q$ by one physical row from inside $A$. The whole odd dyadic cost is $a+1$. There is no restriction on the widths, depths or branching of the groups.

## Required unaligned supply at each receiving phase

Choose any $0\le t_q\le v_2(e_q)$ separately for each receiving base $q$, write $L_q=2^{t_q}$, and let $\rho_q$ be the least nonnegative residue of $-i_q$ modulo $L_q$. The valuation balance implies
\[
 \sum_{\text{internal packets }m\text{ at }q}(m\bmod L_q)\ge\rho_q.       \tag{1}
\]
In particular any actual packet divisible by $L_q$ can be left out when accounting for this lower bound. If $A$ is a source strongly connected component of the repeated graph and the binary transfer $D$ is squarefree, any base of $A$ receiving binary input has $i_q=1$ and $\rho_q=L_q-1$.

There is a stronger accounting of the binary positions. Write $s_2(j)$ for the number of ones in the binary expansion of a nonnegative integer $j$. For every $1\le l\le t_q$,
\[
 \sum_{m}s_2(m\bmod 2^l)\ \,\ge\ \,s_2((-i_q)\bmod 2^l).                \tag{2}
\]
To see this, add the truncated packets in base two. Let $b_j$ count their ones at bit $j$ and let $h_j$ be the integer carry into bit $j$, with $h_0=0$. If $\epsilon_j$ is bit $j$ of $(-i_q)\bmod 2^l$, then $b_j+h_j=\epsilon_j+2h_{j+1}$ for $0\le j<l$. Hence the excess in (2) is exactly $\sum_{j=1}^{l-1}h_j+2h_l$. For squarefree source input, all of the first $l$ digits of the residual are one. This requires at least $l$ packet bits in these positions, and equality means each position is supplied once with no carries. This applies when the packets come from different simple or repeated rows and when their other recipients vary.

## A bound for packets with small actual exponent and cofactor

Let $B$ be any set of receiving bases $q\in A$ with $q>K$ for an integer $K\ge1$. Count a simple supplier $p$ at $q$ if
\[
 p+1=2^c q^m W,\qquad 1\le m\le M,\qquad 1\le W\le K,\qquad W\text{ odd}.
\]
Only count unaligned packets from inside $A$. Let $G_q$ be their total valuation, $C_*$ the sum of their costs $c$, and $E_q$ the total actual valuation of the remaining unaligned internal packets at $q$. A counted row supplies at most one base in $B$. Fixing $(q,m,W)$, each of its $n_{q,m,W}$ counted primes has a distinct positive $c$, so these rows cost at least $n_{q,m,W}^2/2$. Consequently Cauchy–Schwarz gives
\[
 \sum_{q\in B}G_q^2
 \le 2\left\lfloor\frac{K+1}{2}\right\rfloor
            \left(\sum_{m=1}^M m^2\right) C_* .                       \tag{3}
\]
By (1), $G_q+E_q\ge\rho_q$, so
\[
 \|(E_q)_{q\in B}\|_2
 \ge \|(\rho_q)_{q\in B}\|_2
       -\sqrt{2\lfloor(K+1)/2\rfloor\left(\sum_{m=1}^M m^2\right) C_*}.
                                                                        \tag{4}
\]
For example, consider a squarefree binary input into a source component where some receiving $q>K$ has $L_q\gg a$. With $K$ bounded and $M=o(a^{1/3})$, all the counted supply at this base is $o(a)$, since $C_*\le a+1$. At least $L_q-1-o(a)$ copies must come from other unaligned packets. This includes repeated suppliers, simple suppliers with larger actual exponents or larger odd cofactors, and any combination of these types. The estimate does not bound their number or the size of one exceptional packet unless that number is separately controlled.

## Large side subtrees with no repeated transfers

Another bound permits unrestricted cofactors. Count a simple row $p$ supplying $q^m$ directly as the only repeated output of its entire simple descendant subtree, including $p$. In particular the subtree may branch and all proper descendant rows have no repeated output. The counted subtrees are disjoint, since one counted row cannot have another counted row as a proper descendant.

Write $C_p$ for the dyadic cost of the whole subtree. Multiplying its row equations and cancelling all proper descendants gives $p A_p=2^{C_p}q^m$, where $A_p>1$ is the product of the subtree abundances. Therefore $p+1\le 2^{C_p}q^m$. At fixed $(q,m)$, the even integers $(p+1)/q^m$ are distinct. If there are $n_{q,m}$ marks with this pair, their ordered even integers are at least $2,4,\ldots,2n_{q,m}$, so
\[
 \sum_{\text{counted }p}C_p
 \ge \sum_{q,m}\bigl(n_{q,m}+\log_2(n_{q,m}!)\bigr).                  \tag{5}
\]
In particular, at one $q$ let $N_q=\sum_{m=1}^M n_{q,m}$. Its counted cost is at least
\[
 N_q\bigl(\log_2(N_q/M)+1-\log_2 e\bigr)                              \tag{6}
\]
when $N_q>0$. This follows by integrating $\log x$ under $\log(n!)$ and using convexity of $x\log x$, with $0\log0=0$. The total valuation of these packets is at most $MN_q$. If $M=o(\log a)$, (6) and the total cost $a+1$ give $MN_q=o(a)$ uniformly at each receiving base. Indeed, if $MN_q\ge\epsilon a$ along some sequence then $N_q/M\ge\epsilon a/M^2$ and the parentheses in (6) are at least $(\log_2 a)/2$ for all sufficiently large $a$. The resulting cost exceeds $a+1$.

Thus a squarefree binary recipient in a source component with $L_q\gg a$ also requires $L_q-1-o(a)$ copies from outside this larger class of small unaligned packets. It may do so with large valuations, mixed repeated outputs, or simple suppliers having other repeated charges downstream. No bound on those alternatives is assumed.

## Stability of binary spacing with signed phase defects

There is a complementary extension of the [common-alignment input cut](erdos1052-perfect-power-input-cuts.md). Let $I_A$ be exterior input and $J_A$ any omitted internal transfer. Write $D_A$ for binary input to $A$, $D$ for total binary transfer, and $E_A=I_AJ_A/D_A$. Let $L\ge2$ divide $a$. Put $h_q=v_q(I_AJ_A)$ and for each $q$ choose a signed residue $d_q\equiv h_q\pmod L$ with $-L<d_q<L$. Set
\[
 B_A=\prod_{q\in A}q^{d_q},\qquad
 K_A=\prod_{q\in A}q^{(h_q-d_q)/L},\qquad M=2^{a/L}.
\]
The number $K_A$ is an odd positive integer, because $h_q\ge0$ and each $h_q-d_q$ is a multiple of $L$ greater than $-L$. Then $D_AE_A=B_AK_A^L$. If $C$ is the binary simple cost, the exact bounds $2^{a-C}<D\le2^a+1$ give
\[
 \begin{aligned}
 K_A<M&\implies C+\log_2(D/D_A)+\log_2 B_A>L\log_2\frac{M}{M-1},\\
 K_A>M&\implies \log_2 E_A-\log_2 B_A
     \ge L\log_2\frac{M+1}{M}-\log_2(1+2^{-a}).
 \end{aligned}                                                         \tag{7}
\]
The alternatives are exhaustive by parity. In the first case use $2^{a-C}/(D/D_A)<D_A\le B_A(M-1)^L$, and in the second use $D_AE_A\ge B_A(M+1)^L$. A signed residue is measured through the single quantity $\log_2 B_A$, so cancellations between receiving directions are retained. For example, with $a/L$ bounded and with $\log E_A$, $\log(D/D_A)$ and $|\log B_A|$ all $o(a)$, the binary simple cost is still $\gg a$. For instance, take any growing set of receiving bases with $\sum_q\log q=o(a)$, demands $e_q\equiv 1$ or $-1\pmod L$, and selected internal valuation a multiple of $L$ at each receiver. Choosing $d_q=1$ or $-1$ gives $|\log B_A|=o(a)$ even though every such demand is odd. With larger supports, small signed defect could also result from cancellations. Controlling it in an unrestricted cut remains open.
