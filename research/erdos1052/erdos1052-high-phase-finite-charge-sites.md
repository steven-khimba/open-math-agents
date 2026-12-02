# Finite charge sites for high-phase binary unary paths

Write $a=2^t m$ with $m$ odd for the binary source exponent in a unitary perfect number. Let $D$ be its total transfer into repeated odd bases. Consider an unbounded sequence of $a$ with $t\to\infty$. Let $S$ be a fixed finite set of odd primes and suppose the logarithm of the transfer outside $S$ is $o(a)$. Assume that each binary simple tree carrying positive $S$-transfer is a pure unary path, with all transfer occurring at the bottom. Its odd terminal output is assumed to be $Q^h$ for $h\ge1$, with $Q$ in a fixed finite set of odd integers greater than one. In particular this covers a single receiving prime per path in $S$, and permits several receivers when their terminal valuation vector is a positive integral multiple of one of finitely many fixed vectors.

If the sum of the dyadic costs of these paths is $O(t)$ and $m$ is bounded, then

\[
\log D=o(a).
\]

The number of sites carrying the fixed-support indirect transfer is a consequence of the cost bound and the path congruences. No upper bound on the number, width, or height of the other trees is required. With macroscopic transfer $\log D\ge\delta a$ for fixed $\delta>0$ and bounded $m$, any unbounded sequence satisfying the support and path hypotheses must therefore have total cost of the $S$-positive trees growing faster than $t$, and hence faster than $\log a$. If the cost of the entire binary group is $O(t)$, the binary abundance identity already forces macroscopic transfer as $a\to\infty$, so that regime is finite. The same conclusion $\log D=o(a)$ also holds for some unbounded $m$, including when the part of $m$ coprime to each possible terminal base $Q$ is $O(\sqrt m)$.

## Short paths in the cyclotomic layers

Let $z\mid 2^a+1$ be the simple root of one of the specified paths, and let $x$ be its bottom. Write $x+1=2^c Q^h$, where $c\ge1$ is the terminal dyadic cost. Each edge above the bottom has the form $y\mapsto2^b y-1$ with $b\ge1$, and $C$ denotes the total dyadic cost including $c$. The root order is $\operatorname{ord}_z(2)=2^{t+1}d$ for some $d\mid m$, so $z\equiv1\pmod{2^{t+1}}$ and $z\mid 2^{2^t d}+1$.

Call a path short when $C\le t+1$. The argument in [Several paths and the source phase](erdos1052-primitive-relays.md#several-paths-and-the-source-phase) applies with $Q^h$ as the odd terminal output. In detail, composing the edge maps gives $z=2^C Q^h-A$, with $0<A+1\le2^{C-c+1}\le2^C$. Equality in the first upper bound holds precisely when every edge has unit cost. Reduction modulo $2^C$ forces $A+1=2^C$. Thus $c=1$, all edges have unit cost, and

\[
z=2^C(Q^h-1)+1,\qquad Q^h\equiv1\pmod{2^{t+1-C}}.
\]

For every odd prime $q\mid Q$ the row at depth $j$ above $x$ is $1-2^{j+1}\pmod q$. All these rows exceed $q$, starting with $x=2Q^h-1$. There are $C$ rows. Thus $C<\operatorname{ord}_q(2)$ for every $q\mid Q$, and the finite set of choices of $Q$ gives a fixed upper bound on $C$ for all short paths.

Also $z\equiv1-2^C\pmod q$. Since $d\mid z-1$, no prime $q\mid Q$ divides $d$. Thus $d$ divides $m_Q$, the largest divisor of $m$ coprime to $Q$.

For odd $Q>1$, put $\nu(Q)=v_2(Q^2-1)-1$. Odd lifting gives $v_2(Q^h-1)\le\nu(Q)+v_2(h)$, with equality for even $h$. Hence

\[
h\ \ge 2^{\max(0,t+1-C-\nu(Q))}\ge c_0 2^t
\]

for a positive constant $c_0$ depending only on the finite set of $Q$. In particular $\log z\ge c_1 2^t$ for such a constant $c_1>0$. This proof permits the same $Q$ with arbitrary positive $h$.

Put $e'=2^t d$. The root also satisfies $\log z=o(e')$ along any sequence of short paths with $t\to\infty$. To see this, pass to a subsequence with $Q$ and $C$ fixed whenever a positive lower bound for $\log z/e'$ is asserted. Apply the [separated-source comparison](erdos1052-moving-support-transfer-gcd.md#keeping-the-source-coordinate-separate) to $X=2^{e'}$, $Y=Q^h$ and the fixed polynomial $2^C Y-(2^C-1)$. The large common prime is $z$, $v_2(Y)=0$, and $h\log Q=O(e')$ because $Q^h\le z\le 2^{e'}+1$. This contradicts the asserted positive lower bound. Consequently no sequence of short paths with bounded $d$ survives as $t\to\infty$, even if the source odd part $m$ itself is unbounded. In particular all short paths disappear for bounded $m$.

## Count the remaining sites

For sufficiently large $t$ all paths with positive $S$-transfer cost at least $t+2$. Distinct simple trees are disjoint, and each specified tree has exactly one physical transfer site. Hence total cost $O(t)$ bounds the number of these sites, and the cost of each carrying tree is $o(a)$. The first case of the [moving-support transfer bound](erdos1052-moving-support-transfer-gcd.md) now gives $\log D=o(a)$. It also accounts for arbitrary other trees with no $S$-transfer, and for direct transfer from $2^a$ to repeated bases in $S$, whose logarithm is $O_S(\log(2+a))$ by odd lifting.

The binary abundance identity gives $\log_2 D>a-C_{\rm bin}$ because $2^{C_{\rm bin}}D/2^a>1$, where $C_{\rm bin}$ is the total binary cost. Thus $C_{\rm bin}=O(t)$ forces $\log D\ge(a-O(t))\log2$ in any sequence with $a\to\infty$, in contradiction to the bound just proved. Bounded $a$ leaves only finitely many candidates by the [bounded-exponent result](https://lefttosolve.com/p/Erdos1052.erdos_1052.R3.H1).

## An unbounded odd part

The comparison also gives a positive function $\eta(t)\to0$, depending only on the finite set of terminal bases $Q$, with $h\le\eta(t)2^t d$ for every short path. For example take $2^{-t}$ plus the supremum of $h/(2^{t'}d)$ over short paths at phases $t'\ge t$, interpreting the supremum of the empty set as zero. The supremum tends to zero by the separated-source comparison and $h\log Q\le\log z$. In particular the elementary lower bound $h\ge c_0 2^t$ rules out all layers with $d<c_0/\eta(t)$.

A short path spends its whole $Q^h$ in the transfer ledger. Its exponent is a multiple of $2^{t-L}$ for a fixed integer $L$ when $t\ge L$, by the phase bound above. For fixed $Q$, two such paths have distinct $h$ because their bottom primes $2Q^h-1$ are distinct. If $r_Q$ short paths use $Q$, their total exponent is at least $2^{t-L}r_Q(r_Q+1)/2$. Summing over the finite terminal bases and using $\log D\le(a+1)\log2$ gives $\sum_Q r_Q^2=O(m)$. Thus the total number of short paths is $O(\sqrt m)$, and each contributes at most $O(\eta(t)2^t m_Q)$ to $\log D$. Write $M=\max_Q m_Q$. Their total logarithmic transfer is bounded by

\[
O\left(a\eta(t)\frac{M}{\sqrt m}\right).
\]

This gives the same conclusion $\log D=o(a)$ under the other hypotheses whenever $\eta(t)M=o(\sqrt m)$. The short paths may now occur, but their transfer is negligible. The paths of cost at least $t+2$ still give only a bounded number of selected sites. Since $M\le m$, this includes the ineffective slowly growing range $m=o(\eta(t)^{-2})$. Another sufficient condition is $M=O(\sqrt m)$, which admits arbitrarily large $m$. For example, if every selected terminal base is divisible by a fixed prime $q$ and $m=q^k m'$ with $m'$ coprime to $q$ and $m'\le q^k$, then $M\le m'\le\sqrt m$. When $m=q^k$, every short path of this kind has $d=1$ and eventually disappears.

## Arbitrary terminal valuations on fixed support

Keep the fixed set $S$, the $o(a)$ bound for the logarithmic outside transfer, the pure unary terminal-only geometry of $S$-positive trees, and their total cost bound $O(t)$. Now allow any terminal output $T=UW$, with $U>1$ supported on $S$ and $W$ coprime to every member of $S$. No finite set of terminal valuation directions is needed if the short paths satisfy

\[
\sum_{\text{short }S\text{-positive paths}} d=O(m),
\tag{1}
\]

where each root's layer index $d$ is counted with multiplicity. Under (1) the conclusion is again $\log D=o(a)$.

The short-path congruences still give $z=2^C(UW-1)+1$ and $C<\operatorname{ord}_q(2)$ for every prime $q$ of $U$. In particular $C$ is uniformly bounded since $U>1$ and $S$ is fixed. The same calculation gives $\gcd(d,U)=1$. Set $\rho_a=\sqrt{\log(D_{\rm out})/a}+a^{-1/2}$, where $D_{\rm out}$ is the total binary transfer outside $S$. It tends to zero. On paths with $\log W>\rho_a 2^t d$, the bound $T\le z\le 2^{2^t d}+1$ shows $\log T=O(\log W/\rho_a)$. These paths have total logarithmic transfer $O(\log D_{\rm out}/\rho_a)=o(a)$ because their trees are disjoint.

For each remaining short path put $e'=2^t d$ and use the coprime source and root polynomials

\[
X+1,\qquad 2^C W\prod_{q\in S}Y_q-(2^C-1),\qquad X=2^{e'},\quad Y_q=q^{v_q(U)}.
\]

The $Y_q$ are odd units in a fixed finite set of places with logarithmic heights $O(e')$. The coefficient heights are $O(C+\log W)=o(e')$ and $z$ is a common prime divisor. The separated-source comparison gives $\log T\le\log z=o(e')$ uniformly over these remaining short paths along the sequence. Uniformity follows by selecting a violating path at each index of a counterexample subsequence. By (1) their total logarithmic transfer is $o(2^t m)=o(a)$. Only $O(1)$ long paths remain to be marked, as before, and the moving-support bound applies to their $S$-transfer.

A sufficient condition for (1) is that the prime-to-$U$ part of $m$ is $O(m/t)$ for every short terminal. Indeed $d$ divides that part and the total cost bound permits $O(t)$ short paths. For example, each short terminal can supply a fixed $q\in S$ with $q^{v_q(m)}\gg t$, while $m$ has any size and any other prime factors. The arbitrary terminal argument leaves open cases where the weighted layer sum is large.
