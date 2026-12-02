# A power bound from mixed terminal transfers

Fix a finite set $S$ of $k$ repeated odd bases in a unitary perfect number. Let $I$ be the odd input into their groups from outside those groups, as in the [compressed supplier decomposition](erdos1052-compressed-suppliers.md). The group of $p\in S$ includes the simple forest of $p^{e_p}$. Write
\[
 e_p=2^{t_p}m_p,\qquad M=\max_p m_p,\qquad H=\max_p(e_p\log p).
\]

Select any collection of distinct simple trees in these groups, each a pure unary path charging repeated bases only at the terminal. Require the total cost of each selected path from origin $p^{e_p}$ to be at most $t_p+1$, and its entire odd terminal output to be supported on $S$. The terminal valuations in $S$ can vary independently. Let $J$ be the product of all remaining internal transfers, including direct transfers if omitted. Then, for effective constants $\eta,\gamma>0$ depending only on $S$,
\[
 \log I+\log J\gg_S H^\eta M^{-\gamma}.                   \tag{1}
\]
The compressed graph and the number of unselected rows are unrestricted. Thus bounded odd parts and no omitted internal transfers force input at least a power of the largest source log height, even when the source phases have very different sizes. For a whole strongly connected component, replace $I$ on the left by the overall binary transfer $D_{2^a}$ if desired.

## The cut congruence must retain its selected output

The [mixed-terminal unary congruence](erdos1052-primitive-relays.md#terminal-products-with-several-receiving-primes) shows that each selected chain from phase $t_p$ has unit costs and is of the form
\[
 z=2^C(U-1)+1\equiv1\pmod {2^{t_p+1}},
\]
where $z$ is its root, $U$ its full odd terminal output and $C$ its cost. If $q\in S$ divides $U$, all the simple rows on the chain exceed $q$. From the bottom they are $1-2^{j+1}\bmod q$, so $C<\operatorname{ord}_q(2)$. Consequently $C$ is uniformly bounded in terms of $S$. Fix $b\ge0$ so every selected $U$ is $1\bmod 2^{\max(0,t_p-b)}$. This also works for a selected direct transfer with odd part supported on $S$, because all its prime factors are $1\bmod 2^{t_p+1}$. The proof below applies to any disjoint selection of valuation units in full products on $S$ satisfying the same per-source congruence, even without the unary-path hypothesis.

Take a nonempty cut $A\subseteq S$ of repeated groups, and put $\tau=\min_{p\in A}t_p$. Let $I_A$ be all odd transfers into $A$ from outside $A$, $J_A$ all internal transfers in $A$ omitted from the original selection, and $O_A'$ all selected transfers from $A$ to $S\setminus A$. Multiplying all selected products from $A$, including their contributions outside $A$, gives
\[
 \frac{O_A'}{I_AJ_A}\prod_{p\in A}p^{e_p}
 \equiv1\pmod{2^{\max(0,\tau-b)}}.
\]
Each $p^{e_p}$ is neutral modulo $2^{\tau+1}$, so $I_AJ_A\equiv O_A'$ modulo $2^{\max(0,\tau-b)}$. Every group has strictly positive log loss, so the complete external output from $A$ is strictly less than $I_A$. In particular $I_AJ_A>O_A'$, and the rational ratio $I_AJ_A/O_A'$ is a nonidentity product of primes from the fixed set $S$ with signed exponents $O_S(\log(I_AJ_A))$. Applying [Yu's fixed-base 2-adic logarithmic-form bound](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/89/4/110761/p-adic-logarithmic-forms-and-group-varieties-ii) therefore gives, for some $L\ge1$ and $c_0>0$ depending only on $S$ and $b$,
\[
 \log I_A+\log J_A\ge c_0 2^{\tau/L}.                    \tag{2}
\]
For bounded $\tau$, reduce $c_0$ if needed using $I_A\ge3$. The selected output $O_A'$ need not itself be neutral. Keeping it on the right of the congruence permits the phase cut to split the support of a terminal.

## Choosing the phase cut

Sort the phases in decreasing order and start with the largest, $t_{\max}$. Continue adding origins in descending order while the next phase satisfies
\[
 t_{\rm next}\ge\frac{\tau}{2L}-\log_2 M,
\]
where $\tau$ is the lowest phase retained so far. At most $k-1$ additions give a final $\tau\ge t_{\max}/(2L)^{k-1}-2\log_2 M$ by the geometric series. The discarded origins have total source log height at most $k\max_{p\in S}\log p\,2^{\tau/(2L)}$. Hence $\log I_A$ is at most $\log I$ plus that amount, and $\log J_A\le\log J$. For sufficiently large $\tau$ the discarded-source contribution is at most half the right side of (2). Therefore
\[
 \log I+\log J\gg_S 2^{\tau/L}
 \gg_S \frac{2^{t_{\max}/[L(2L)^{k-1}]}}{M^{2/L}}.
\]
Using $H\le M2^{t_{\max}}\max_{p\in S}\log p$ proves (1) with $\eta=1/[L(2L)^{k-1}]$ and $\gamma=\eta+2/L$. If $\tau$ stays below the cutoff for the discarded-source comparison, the same lower bound up to its constant follows from $\log I\ge\log 3$ and the inequality for $\tau$.

When each selected terminal runs along one of finitely many fixed exponent directions, the [per-prime phase divisibility bound](erdos1052-dyadic-cycle-input.md#the-highest-phases-in-a-general-component) improves this power to $H/M^k$. Arbitrary branching or long paths can still put a large amount of transfer into $J$.
