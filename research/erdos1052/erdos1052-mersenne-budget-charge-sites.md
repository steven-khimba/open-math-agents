# The Mersenne terminal budget bounds charged sites at high phase

Let $a=2^t m$ be the binary exponent of a unitary perfect number, where $m$ is odd and $t\ge1$. Let $C$ be the total dyadic cost of its binary forest. Select odd transfer factors at some physical rows, supported on a fixed finite set $S$, and let $W$ be the product of all remaining binary transfer, including any unselected factors at selected rows and any unselected direct transfer. A tree is selected when it contains a selected physical row. The elementary count below gives a bound independent of branching, lengths of paths and the range of intermediate dyadic costs.

Assume each selected simple tree has at most $J$ selected physical rows for a fixed $J$. Every such tree either has an uncharged terminal or is a unary chain whose only nontrivial odd transfer is at its terminal, where the full odd output is $Q^h$, $h\ge1$, for $Q$ in a fixed finite set of odd integers greater than one. An uncharged terminal has successor a pure power of two. Trees containing both selected and unselected transfer are allowed in the uncharged-terminal alternative. If direct transfer is selected at the binary origin, count it as one extra physical site.

Let $m_Q$ be the prime-to-$Q$ part of $m$, and put $M_* =\min(\sqrt m,\max_Q m_Q)$, taking $M_*=0$ if there are no unary terminal directions. Then the number $r$ of selected physical sites satisfies

\[
 r\ll_{J,Q}1+\sqrt{\frac{C}{\log(2+C)}}+\frac{C}{t+2}+M_*.\tag{1}
\]

In particular, when $m$ is bounded and $C=O(t)$,

\[
 C+1+\log W\ \ge\ a\exp\!\big(-O_{S,J,K,Q}(\sqrt{t\log(2+t)})\big).\tag{2}
\]

More generally, along a family with $a\to\infty$, if $M_*=o(\log a/\log\log a)$ and $\log W\le a^{1-\delta}$ for a fixed $\delta>0$, then

\[
 C\gg_{S,J,Q,\delta}\frac{t\log a}{\log\log a}.\tag{3}
\]

For $m=o((t/\log(2+t))^2)$, one has $\log a\asymp t$, and (3) becomes $C\gg t^2/\log(2+t)$. Another admissible case is an arbitrarily large prime-power $m$ whose prime divides all unary terminal directions. Then $m_Q=1$ for every $Q$. The transfer assumption includes $W=1$, and in particular full transfer supported on fixed primes with exactly one charge per selected tree. For those trees the dichotomy only restricts the choice of terminal directions when the tree is unary and its charge is at the bottom. A branching tree with one charge always has a distinct uncharged terminal, and a unary tree charged at an internal vertex also has an uncharged terminal.

## Paying for the trees that have an uncharged terminal

Choose one uncharged terminal from each such tree. The trees are disjoint, because a simple odd prime has exactly one supplier. The chosen primes are distinct Mersenne primes $2^b-1$ with distinct prime exponents $b$. Each $b$ is a contribution to $C$. If there are $u$ chosen primes, Chebyshev's bound gives

\[
 C\ge\sum_{i=1}^{u}p_i\gg u^2\log(1+u),
\]

where $p_i$ denotes the $i$-th prime. This is the [terminal count](erdos1052-fixed-transfer-upper-seed.md#why-mass-persists-for-one-full-generation) applied only to the selected trees, using their cost in place of the general $a+1$ budget. It follows that $u=O(\sqrt{C/\log(2+C)})$.

## Counting the remaining unary trees

Let $c$ be the terminal's dyadic cost and $C_z$ the cost of the whole unary tree. There are at most $C/(t+2)$ trees with $C_z\ge t+2$. For $C_z\le t+1$, composition of the pure upstream steps gives

\[
 z=2^{C_z}Q^h-M,\qquad 0<M\le 2^{C_z-c+1}-1\le2^{C_z}-1.
\]

Here $M$ sums the powers of two at the cumulative subtraction positions. Its first upper bound is attained only if the costs above the terminal are all one. The order of 2 modulo the simple seed prime $z$ has exact dyadic part $2^{t+1}$, so $z\equiv1\pmod{2^{t+1}}$. Consequently $M=2^{C_z}-1$, which also forces $c=1$. The physical rows are all of the form $1+2^j(Q^h-1)$ for $1\le j\le C_z$, and

\[
 2^{t+1-C_z}\mid Q^h-1.
\]

For every prime $q\mid Q$ these rows exceed $q$. A row with $j=\operatorname{ord}_q(2)$ would be $0\bmod q$, so $C_z<\operatorname{ord}_q(2)$. In particular $C_z$ is bounded in terms of the finite choices of $Q$. By dyadic lifting, $h$ is a multiple of $2^{t-L}$ for a fixed $L$ when $t\ge L$. These are the [short unary phase constraints](erdos1052-high-phase-finite-charge-sites.md#short-paths-in-the-cyclotomic-layers).

For a fixed $Q$, two such paths have different $h$, because their terminal primes $2Q^h-1$ are distinct. If there are $u_Q$ of them, their total exponent is at least $2^{t-L}u_Q(u_Q+1)/2$. The full binary transfer has $\log_2D<a+1$, so $u_Q=O_Q(\sqrt m)$. Also $z-1=2^{C_z}(Q^h-1)$ is coprime to $Q$, and the odd order index $d\mid m$ of $z$ divides $z-1$. Thus $d\mid m_Q$. Since $Q^h\le z\le 2^{2^t d}+1$, one has $h=O_Q(2^t m_Q)$. The same dyadic spacing of distinct $h$ gives the separate bound $u_Q=O_Q(m_Q)$. Summing over the finite choices and multiplying the number of selected trees by $J$ proves (1). There is no need to eliminate the short unary trees individually, even for growing $m$.

## Applying the ordered transfer estimate

Use the [ordered physical transfer estimate](erdos1052-ordered-transfer-cost.md) at the binary origin with these exact selected sites. All selected factors have fixed prime support. Its bound becomes

\[
 a\le (C+1+\log W)\exp\big(O_S(1+r\log(2+r))\big).
\]

If there are no selected sites, the binary group identity already gives $a\ll C+\log W$. For bounded $m$ and $C=O(t)$, (1) gives $r\log(2+r)=O_{J,K,Q}(\sqrt{t\log(2+t)})$ when $C\le Kt$, proving (2).

For (3), put $T=\log a$ and suppose instead that $C\le\varepsilon tT/\log T$, where $\varepsilon>0$ is a fixed small constant. The function $x/\log(2+x)$ is increasing. As $t\le T/\log 2$, its upper bound at $\varepsilon T^2/((\log 2)\log T)$ gives $\sqrt{C/\log(2+C)}\ll \sqrt\varepsilon\,T/\log T$ for all sufficiently large $T$. Also $C/(t+2)\le\varepsilon T/\log T$, and $M_*=o(T/\log T)$. It follows that $r\log(2+r)\ll_{J,Q}(\sqrt\varepsilon+\varepsilon+o(1))T$. As $\log(C+1+\log W)\le(1-\delta)T+O(1)$ for $0<\delta<1$, choosing $\varepsilon$ sufficiently small contradicts the ordered estimate. A larger $\delta$ may be replaced by any $0<\delta'<1$. This proves (3). Outside or unselected logarithmic transfer of size $a^{1-o(1)}$ remains possible under these bounds. The proof places no restriction on the individual charged-tree costs.
