# External input to repeated origins at high dyadic phase

Let $p_i^{e_i}$ be a fixed set of repeated odd origins in a unitary perfect number. A group includes the simple forest of its repeated origin. Let $I$ be the product of repeated-prime valuation units entering these groups from other groups, including the binary origin. The [compressed supplier identity](erdos1052-compressed-suppliers.md#each-repeated-origin-strictly-loses-size) gives $I>1$: every repeated group loses positive logarithmic weight, and internal transfers cancel in the group sum. When the chosen groups form a strongly connected component of the whole graph, exact flow gives $I\le D_{2^a}$.

## The real gap on a cycle

Start with two distinct fixed bases $p,q$. For each of them choose any part $s_i'$ of its self-return valuation $s_i$, and set $n_i=e_i-s_i'$, $U_i=n_i\log p_i$ and $U=\max_i U_i$. Write $R=\max_i (s_i-s_i')\log p_i$. If the odd parts of $n_p,n_q$ are at most $M$, then
\[
 \log I+R\gg_{p,q} U M^{-K_{p,q}}                         \tag{1}
\]
for an effective constant $K_{p,q}$. The simple forests furnishing either cross-transfer may have arbitrary width and depth. The analogous bound holds for every pair on a directed cycle of distinct fixed repeated bases when the only internal edges are the designated cycle edges and possible self-returns.

For two bases, let $x$ and $y$ be the cross-transfer log weights $p\to q$ and $q\to p$, and let $i_p,i_q$ and $o_p,o_q$ be the external log inputs and outputs. Let $\delta_p,\delta_q>0$ be the logarithmic losses of the groups. After cancelling all self-transfer, balance at $p$ gives $y+i_p=x+o_p+\delta_p$, and balance at $q$ gives $x+i_q=y+o_q+\delta_q$. Thus the difference of the two heights after full self-cancellation is $o_p+\delta_p-i_q$, whose absolute value is at most $\log I=i_p+i_q=o_p+o_q+\delta_p+\delta_q$. Restoring the unselected part of the self-return increases the bound by at most $R$. For a longer cycle sum the matching differences along the cyclic interval between the two bases. Both nonnegative partial sums are bounded by the same component budget $\log I$.

If the two resulting heights differ by at least $U/2$ then (1) follows immediately. Otherwise factor $2^h$ from their difference, where $h=\min(v_2(n_p),v_2(n_q))$. The difference divided by $2^h$ is $u\log p-v\log q$ for positive integers $u,v$. At least one of $u,v$ is at most $M$, and the comparability of the heights bounds both by $O_{p,q}(M)$. The form is nonzero by unique factorisation. [Matveev's real logarithmic-form bound](https://www.mathnet.ru/eng/im314) is $|u\log p-v\log q|\gg_{p,q}M^{-B_{p,q}}$ for fixed bases, and $2^h\gg_{p,q} U/M$. This gives (1).

In particular, if the exponents are powers of two and self-return is absent, external input is a positive fraction of the largest log height. For $p=3,q=5$ it satisfies $\log I>U/4$. Indeed, if $e_3/e_5\le1$, use $3^4<5^3$, and if $e_3/e_5\ge2$, use $5^2<3^3$. For this two-base component the largest exponent then has $e_i\log p_i<4\log D_{2^a}$.

### Choosing the self-return to cancel

Write $e_i=2^{t_i}m_i$ with $m_i$ odd. Suppose the selected self-return at $p_i$ is supplied by short pure unary paths as in the [primitive relay lemma](erdos1052-primitive-relays.md#several-paths-and-the-source-phase). Here short means cost at most $t_i+1$, and the terminal odd part is $p_i^h$. There is a constant $b_i$ depending only on $p_i$ such that each selected return exponent is divisible by $2^{\max(0,t_i-b_i)}$. Indeed those paths have cost at most $\operatorname{ord}_{p_i}(2)-1$, and the lemma bounds $v_2(h)$ using this cost and $\nu(p_i)=v_2(p_i^2-1)-1$. One may take $b_i=\operatorname{ord}_{p_i}(2)+\nu(p_i)-2$. Thus $n_i$ is divisible by that same power and has odd part at most $2^{b_i}m_i$. It is also at least $e_i/(2^{b_i}m_i)$, since it is a positive integer multiple of the power. Consequently bounded $m_p,m_q$ force either external input or unselected self-return of logarithmic size $\gg_{p,q,m_p,m_q}\max(e_p\log p,e_q\log q)$. This allows arbitrary simple cross-transfer and any number of selected per-origin paths. Divisibility of the selected self-return sum is enough for the same consequence, regardless of how its suppliers realise that divisibility.

## A congruence for a set of high-phase groups

Let $T=\min_i v_2(e_i)$, and choose a collection of distinct simple-root trees among the groups. Each chosen tree is a unary chain with a single charged terminal, and the complete odd output of each terminal is supported on the chosen repeated bases. Let $C_*$ be a bound on the individual costs of these chosen chains. Assume $C_*\le T+1$, and write $J$ for the product of the internal transfer units in the chosen group cut that the chosen chains do not supply. Internal direct transfers can be counted in $J$, or included among the selected transfers because each of their prime factors is $1\bmod 2^{T+1}$.

The [mixed-terminal path congruence](erdos1052-primitive-relays.md#terminal-products-with-several-receiving-primes) gives $D_{\rm sel}\equiv1\pmod{2^{T+1-C_*}}$ for the product of all selected terminal outputs, even if the terminal has several receiving primes. Also $p_i^{e_i}\equiv1\pmod{2^{T+1}}$ by the order of odd units. Column balance therefore gives
\[
 I J=\frac{\prod_i p_i^{e_i}}{D_{\rm sel}}\equiv1\pmod {2^{T+1-C_*}}.      \tag{2}
\]
In particular, if the receiving support is fixed, [Yu's 2-adic logarithmic-form bound](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/89/4/110761/p-adic-logarithmic-forms-and-group-varieties-ii) yields
\[
 T+1-C_*\ll_{\{p_i\}} \log(2+\log I+\log J).             \tag{3}
\]
Indeed $I J$ is a product of the fixed odd primes with coefficients $O(\log(IJ))$ and $IJ>1$. Apply the fixed-base bound to $IJ-1$, which is nonzero. Thus at fixed support a large phase gap requires input or omitted internal transfer whose log weight grows at least exponentially in that phase gap. For instance, if all internal suppliers are selected and $C_*=O(1)$, a whole strongly connected component with fixed repeated support has $2^T\ll (2+\log D_{2^a})^{O(1)}$. This test applies when internal traffic has branching, by charging any unselected traffic to $J$.

### When each terminal output has a fixed exponent direction

Suppose in addition each chosen terminal output is $Q^h$ for $Q$ in a fixed finite set of odd integers greater than one. The set may contain products of several repeated primes. For every $r\mid Q$ a chosen chain has cost $C<\operatorname{ord}_r(2)$, because on its unit-cost chain the physical row at depth $j$ would be $1-2^{j+1}\bmod r$, and all the physical rows exceed $r$. Hence we may replace $C_*$ by a fixed constant even if only $C\le T+1$ was assumed. The congruence $Q^h\equiv1\pmod{2^{T+1-C}}$ and lifting give $2^{\max(0,T+1-C-\nu(Q))}\mid h$. Thus there is a fixed $b$ such that **each** receiving valuation contributed by every selected path is divisible by $2^{\max(0,T-b)}$. For sufficiently large $T$ no repeated origin directly supplies one of these fixed primes, since that direct edge would require the receiving prime to be $1\bmod2^{T+1}$.

The valuations of the full column demand are also divisible by $2^T$. Therefore every exponent of $IJ$ in (2) is divisible by $2^{\max(0,T-b)}$. Since $IJ>1$, this strengthens (3) in the restricted geometry to
\[
 \log I+\log J\ge 2^{\max(0,T-b)}\min_i\log p_i.          \tag{4}
\]
This estimate allows any number of selected chains. In this fixed-direction case it also holds if a chosen terminal supplies primes outside the group cut: only the valuations sent to bases in the cut are selected, and their divisibility holds one prime at a time.

## The highest phases in a general component

Let $k$ be the number of repeated groups in the chosen set, $H=\max_i e_i\log p_i$ and $m_i\le M$ the odd parts of their exponents. Select genuine unary paths with terminal products in the same fixed exponent directions as in (4), now with the source-specific cost condition $C\le t_i+1$ at phase $t_i=v_2(e_i)$. Put all other internal transfers into $J$, including direct transfers for this purpose. Then
\[
 \log I+\log J\gg_{\{p_i\},\{Q\}} H M^{-k}.              \tag{5}
\]
The chosen groups may have arbitrary compressed graph, different source phases and any number of simple rows. As above, a selected terminal may supply a base outside the cut as well. If the odd parts are uniformly bounded, a fixed positive fraction of the largest group's log height must enter from outside the cut or travel through unselected internal suppliers.

To prove (5), take $b\ge0$ giving the bound $2^{\max(0,t_i-b)}$ for every selected valuation from origin $i$. Sort the phases in decreasing order. Start with the maximum one and keep successive origins until the first gap larger than an integer $\kappa$, or retain all of them if there is no such gap. Choose the smallest nonnegative $\kappa$ for which
\[
 2^\kappa\ge 2^{b+1} M k\frac{\max_i\log p_i}{\min_i\log p_i}.
\]
Let $\tau$ be the lowest retained phase. Each unretained phase is less than $\tau-\kappa$, and their sources can together send log weight at most $M k 2^{\tau-\kappa}\max_i\log p_i$. Apply (4) to the retained cut with phase $\tau$: the selected internal valuations meet its divisibility condition, and its own external input is positive by the group losses. This input is at most the original input plus the total log weight from the unretained origins. Its omitted internal transfer is at most $\log J$. Subtracting the bound for the unretained origins gives
\[
 \log I+\log J\ge\tfrac12\,2^{\tau-b}\min_i\log p_i.
\]
Finally $H\le M2^{\tau+(k-1)\kappa}\max_i\log p_i$ because the retained chain of phase gaps reaches the highest phase. Since $2^\kappa=O_{\{p_i\},\{Q\}}(M)$, this proves (5). For a whole strongly connected component, $\log I$ can be replaced by $\log D_{2^a}$ in all of these upper constraints on $H$. Long or branching paths and terminal directions varying without bound can contribute to $J$.
