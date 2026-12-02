# Perfect-power input cuts at varying support

Let $a=v_2(n)$ in a unitary perfect number with repeated odd components. In the [compressed supplier graph](erdos1052-compressed-suppliers.md), each repeated origin includes its simple descendants. Denote the full binary transfer by $D$ and the binary simple cost by $C$, so
\[
 2^{a-C}<D\le2^a+1.
\]

Choose any nonempty set $A$ of repeated origins. Let $D_A$ be its input from the binary group and $I_{\rm odd,A}$ its input from the other odd groups outside $A$. Put $I_A=D_A I_{\rm odd,A}$. Select some internal valuation units within $A$, and write $J_A$ for all omitted internal transfer. Assume the repeated exponents $e_q$ at $q\in A$ and the total selected internal input at each such $q$ are multiples of an integer $L\ge2$. The support and its rank can vary. No shape constraint is imposed on the simple forests. Then column balance gives the positive integer identity
\[
 D_A E_A = I_AJ_A = K_A^L,\qquad E_A=I_{\rm odd,A}J_A,
 \qquad K_A>1\text{ odd}.                                   \tag{1}
\]
Indeed subtract the selected internal valuation from each demand. The residual is exactly the sum of incoming external and omitted internal valuations. The input $I_A$ is greater than one because the repeated groups all lose positive log weight, and their internal supplies cancel in the group sum.

## The gap in the binary budget

Assume $L\mid a$ and put $M=2^{a/L}$, which is an even integer. If $K_A<M$, then
\[
 C+\log_2(D/D_A)>L\log_2\frac{M}{M-1}.                     \tag{2}
\]
In fact $2^{a-C}/(D/D_A)<D_A\le D_A E_A\le(M-1)^L$. If $K_A>M$, then
\[
 \log_2 E_A\ge L\log_2\frac{M+1}{M}-\log_2(1+2^{-a}),       \tag{3}
\]
since $D_A\le2^a+1$ and $D_A E_A\ge(M+1)^L$. Oddness makes equality $K_A=M$ impossible. These bounds use integer spacing, with no fixed-prime estimates. The [Lean proof](erdos1052-common-multiple-transfer.lean) checks the integer inequalities in `perfect_power_input_gap`, taking (1) as a hypothesis.

For example, write $a=2^t m$ with $m$ odd. If every origin in $A$ has phase $v_2(e_q)\ge t-b_0$ and each selected valuation from origin $p$ to receiver $q$ is divisible by $2^{\max(0,v_2(e_p)-b_1)}$, we may use $L=2^{\max(0,t-b_0-b_1)}$ whenever the exponent is positive. For bounded $m,b_0,b_1$, both right sides are of order $a$ as $a$ grows. Thus $\log(D/D_A)=o(a)$ and $\log E_A=o(a)$ force $C\gg a$, even if the whole receiving support grows. When $a=2^t$ and $L=a$, the first alternative is absent because $K_A\ge3$. Then even a cut receiving little of the binary output has $\log_2 E_A\ge a\log_2(3/2)-\log_2(1+2^{-a})$.

## Restricting the primes that receive input

The per-column version of (1) gives the exact divisibility
\[
 \prod_{q\mid I_A}q^{L\lceil v_q(I_A)/L\rceil-v_q(I_A)}\mid J_A.               \tag{4}
\]
Both $\operatorname{rad}(I_A)^L$ and $\operatorname{rad}(I_AJ_A)^L$ divide $I_AJ_A$. If $A$ is a whole strongly connected component, the [acyclic graph of contracted components](erdos1052-compressed-suppliers.md#large-components-require-cycles-upstream) gives $I_A\le D\le2^a+1$. Therefore, if $L\gg a$ and $\log J_A=O(a)$, every prime in $I_AJ_A$ is at most
\[
 \exp\left(\frac{a\log 2+\log(1+2^{-a})+\log J_A}{L}\right),
\]
a fixed bound even though the component can have arbitrarily many repeated bases. If all strongly connected components satisfy these uniform hypotheses, all binary transfer is supported on a fixed set of small primes, and there are boundedly many components: each has a nontrivial input, and their receiving sets are disjoint.

Any prime $q$ supplied directly by $2^a$ has $q\equiv1\pmod{2^{t+1}}$ by its order. If a set $B$ of those primes receives in the component $A$, then
\[
 \log_2 J_A\ge L\sum_{q\in B}\log_2q-\log_2I_A
 \ \ge L(t+1)|B|-a-\log_2(1+2^{-a}).                        \tag{5}
\]
Thus in the linear-budget alignment regime, high binary phase precludes even one direct seed prime into such a component. Without the linear budget, one direct prime still requires omitted transfer of logarithmic size $\gg a\log a$ when $L\gg a$.

If $D$ is squarefree and $A$ is a source component of the contracted repeated graph, $I_A=D_A$ and (4) requires $D_A^{L-1}\mid J_A$. Thus no source component with squarefree binary transfer can have all its internal transfer aligned and all its exponents divisible by $L\ge2$. More generally, over source components satisfying a common such $L$, the omitted log budgets add to at least $(L-1)$ times the sum of their binary input log weights. All this holds at arbitrary width and support.

## Bounding a component from its split receivers

For a strongly connected component $A$, suppose in addition that each selected internal valuation from an individual origin to an individual receiver is a multiple of $L$, and $e_i/L\le M_0$ for all repeated origins in $A$. Let $B_0=\operatorname{supp}(I_AJ_A)$, which is nonempty. Call a base outside $B_0$ split if it is supplied by at least two distinct internal origins. Let $s$ be the number of such split bases, with no bound assumed on the other vertices or on outgoing degree. Every repeated base in $A$ satisfies
\[
 \log q\le M_0^{s+1}\max_{p\in B_0}\log p.                 \tag{6}
\]
Indeed choose a simple directed path from a base in $B_0$ to $q$ and start at its last vertex in $B_0$. Every later receiver has no outside input or omitted internal supply, so any edge into it supplies at least $L$ copies. Writing $H_i=(e_i/L)\log i$, such an edge $i\to j$ gives $H_j<M_0H_i$ since the source's full outgoing log weight is strictly below $e_i\log i$. At a receiver with a unique supplier it gives the stronger $H_j<H_i$ because that edge supplies the full exponent. The simple path has at most $s$ split vertices. Its starting height is at most $M_0\max_{p\in B_0}\log p$, proving (6).

Consequently, when $L\gg a$, $\log J_A=O(a)$ and $M_0,s$ are bounded, the component's entire repeated support is bounded independently of width. Conversely an unbounded repeated base in this alignment regime forces an unbounded number of split receivers. This includes components with a single internal supplier per receiver outside the input support, even if they have arbitrary outgoing branching and simple descendant trees. These bounds do not control components at low or unaligned phases and do not establish the uniform binary exponent bound.
