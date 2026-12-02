# A terminal cost bound with varying transfer directions

Let $a=2^t m$ be the binary exponent of a unitary perfect number, with odd $m$ and $t\ge1$. Let $C$ be the total dyadic cost of its binary forest. Select at most one nontrivial odd transfer factor at each of some physical rows, supported on a set $S$ of at most $s$ odd primes. Let $W$ be the product of the remaining transfer, including unselected factors at the selected rows. Put

\[
 b=C+1+\log W,\qquad
 \Pi=\prod_{q\in S}\max(1,\log q),\qquad
 L=\log\big(2+\Pi(1+\log a)\big).
\]

A simple seed tree is selected if it contains a selected row. Assume each selected tree has at most $J$ selected rows, for a fixed $J$. Apart from at most $E$ exceptional trees, each selected tree satisfies either of the following.

- It has a terminal with no odd transfer, so the terminal is a Mersenne prime. Its other charges are unrestricted.
- It is a unary chain with all its odd transfer at the terminal. The selected factor there is an $S$-supported integer $U>1$ and the remaining factor $V$ satisfies $\log V\le G$. The valuation vector of $U$ is arbitrary and may change from tree to tree. The odd $V$ may vary without a restriction on its prime support.

Allow direct transfer to be selected at the binary origin as an additional site. Then

\[
 \frac{t}{\Pi(1+G)}\ll_s
 \log b+\left(1+J\left[\sqrt{\frac{C}{\log(2+C)}}+\frac{C}{t+1}+E\right]\right)L .\tag{1}
\]

This estimate has no size bound on the odd index $m$, branching or individual costs. Its constants depend on the rank bound $s$ rather than the primes in $S$. The cofactor allowance $G\ge0$ can vary.

For example, if $S$ is fixed, $G$ is bounded, $\log a=O(t)$ and $E=o(t/\log(2+t))$, then there is an absolute-in-the-family constant $\epsilon>0$ such that $\log W\le\exp(\epsilon t)$ implies

\[
 C\gg_{S,J,G}\frac{t^2}{\log(2+t)}.\tag{2}
\]

In particular (2) applies with exact fixed transfer support, exactly one charge per tree and no bound on branching, when $m$ grows as large as $\exp(O(t))$. This removes the finite terminal-direction requirement in the [Mersenne budget argument](erdos1052-mersenne-budget-charge-sites.md). For exact support $W=1$, take $V=1$ and $E=0$. A selected tree with one charge has a Mersenne terminal unless it is unary and charged only at its terminal, so that case satisfies the hypotheses automatically.

## Lower height for a short unary terminal

Take a unary tree of the second kind with total dyadic cost $C_z\le t/2$. Let $c$ be the terminal's own cost. Composing the pure steps gives $z=2^{C_z} UV-M$, where the marker sum has $0<M\le2^{C_z-c+1}-1\le2^{C_z}-1$. The root order gives $z\equiv1\pmod{2^{t+1}}$. Reduction modulo $2^{C_z}$ forces $M=2^{C_z}-1$, so $c=1$ and every remaining step also costs one, as in the [short unary phase argument](erdos1052-high-phase-finite-charge-sites.md#short-paths-in-the-cyclotomic-layers). In particular

\[
 v_2(UV-1)\ge t+1-C_z\ge t/2.
\]

Apply [Yu's $p$-adic logarithm bound](https://doi.org/10.1515/FORUM.2007.009) over $\mathbb Q$ at $p=2$, in the form of [Gherga and Siksek, Theorem 5.4](https://msp.org/ant/2025/19-4/ant-v19-n4-p02-s.pdf#page=19). The bases are the odd primes actually dividing $U$ and, if $V\ne1$, the single odd integer $V$ with coefficient one. Multiplicative independence is unnecessary for this form of the bound, and $UV-1\ne0$ since $UV>1$. The product of logarithmic heights is at most $\Pi(1+\log V)$, up to constants depending on $s$. All exponents on the primes are at most $\log U/\log3$. Taking the coefficient parameter at least three, and using the direct size bound when all exponents are below three, gives

\[
 \frac{t}{\Pi(1+G)}\ll_s \log(2+\log U).\tag{3}
\]

Thus short terminals have a positive exponential lower bound on $\log U$ for fixed support and bounded cofactor height. No restriction to a single exponent direction is used.

## Comparing only the sites before the first short terminal

The non-short sites number at most

\[
 r_0\ll 1+J\left(\sqrt{\frac{C}{\log(2+C)}}+\frac{C}{t+1}+E\right).
\]

For the first term inside the brackets choose a distinct Mersenne terminal in each selected tree of the first kind. Their distinct prime exponents cost at least $\gg u^2\log(1+u)$ in total, by the [Mersenne terminal count](erdos1052-mersenne-budget-charge-sites.md#paying-for-the-trees-that-have-an-uncharged-terminal). The unary trees with cost larger than $t/2$ are $O(C/(t+1))$ in number. Add the exceptional trees and the possible binary site. Assign a tree satisfying both labelled alternatives to the Mersenne class.

Sort all selected heights $H_i=\log D_i$ in increasing order and put $b_j=b+\sum_{i\le j}H_i$. The [ordered transfer estimate, inequality (4)](erdos1052-ordered-transfer-cost.md#a-logarithmic-comparison-at-each-site) gives $H_{j+1}\ll_s\Pi b_j(1+\log a)$ for every proper prefix. In particular $b_j\le b\exp(O_s(jL))$. If there is a short terminal, choose the first such terminal in the order, breaking ties arbitrarily. Its height satisfies

\[
 \log(2+H_j)\le \log b+O_s((r_0+1)L),
\]

because every site before it is non-short. Combine with (3), which is a lower bound specifically on its **selected** transfer $U$. If there is no short terminal, the whole sequence has at most $r_0$ sites. The binary abundance identity then gives $a\ll b_{r_0}$, yielding (1) as well, since $t\le \log_2 a$ and $\Pi(1+G)\ge1$. This avoids any estimate on the number of short variable-direction terminals.

To obtain (2), suppose $C\le\eta t^2/\log(2+t)$ for a small fixed $\eta>0$. Then $L=O(\log(2+t))$, and the right side of (1) is $O_{S,J,G}((\epsilon+\sqrt\eta+\eta+o(1))t)$. Choosing $\epsilon$ and $\eta$ small gives a contradiction. This argument also allows moving receiving primes: if $|S|\le s$, its maximum prime is at most $t^K$ for some fixed $K$, $G=O(1)$ and $\log a=O(t)$, then $\Pi=O((\log(2+t))^s)$. Under $E=o(t/(\log(2+t))^{s+1})$ and $\log W\le\exp(\epsilon t/(\log(2+t))^s)$ for sufficiently small $\epsilon$, equation (1) gives $C\gg t^2/(\log(2+t))^{2s+1}$. These bounds still allow larger dyadic cost and trees whose terminals are all charged in a genuinely branching shape.

## Why the local congruence alone loses the linear scale

For all growing $t$ one can choose positive integers $x,y=o(2^t)$ such that $9^x5^y\equiv1\pmod{2^t}$. This shows that the local condition $U\equiv1\pmod{2^t}$ with support $\{3,5\}$ cannot force $\log U\gg2^t$, as it does along any fixed exponent direction. The construction imposes neither primality of a unary path nor seed divisibility.

For $M=2^{t-2}$, let $\ell_t\in[0,M)$ be the unique exponent with $5^{\ell_t}\equiv9\pmod{2^t}$. Existence and uniqueness follow from $\operatorname{ord}_{2^t}(5)=M$ and $9\equiv1\pmod4$. If the minimum of $\max(x,y)/M$ for positive solutions of $x\ell_t+y\equiv0\pmod M$ failed to tend to zero, take a contradicting subsequence with $\ell_t/M\to\alpha$. For irrational $\alpha$, a fixed positive multiple $x\alpha$ can have fractional part arbitrarily close to one from below. Taking $y$ as the positive residue of $-x\ell_t$ modulo $M$ disproves such a lower bound. If $\alpha=p/q$ is rational, then $\Delta_t=q\ell_t-pM=o(M)$ and $|\Delta_t|\to\infty$. Otherwise a fixed $\Delta$ occurs on a further subsequence and $9^q\equiv5^\Delta\pmod{2^t}$ there, giving the impossible rational equality $9^q=5^\Delta$. When $\Delta_t<0$, take $x=q$ and $y=-\Delta_t$. When $\Delta_t>0$, set $k=\lfloor(M-1)/\Delta_t\rfloor$, $x=qk$ and $y=M-k\Delta_t$. In both cases $x,y=o(M)$ and the congruence holds, completing the contradiction.
