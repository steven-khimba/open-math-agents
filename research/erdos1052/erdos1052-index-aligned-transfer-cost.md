# A cost for transfer primes that divide the seed-root order

Let $r$ be a simple binary seed root in a unitary perfect number. Let $C$ be the dyadic cost of its whole simple tree, and $D_r$ the odd transfer sent from that tree to repeated bases. Select any nonempty collection of odd transfer factors at physical rows of this tree, with total product $Q\mid D_r$. Retain the selected rows and their simple ancestors towards $r$. At a deepest retained row $i$, let $Q_i>1$ be its selected transfer factor. Here deepest means that no selected row lies strictly below it in the tree. Define
\[
 M=\gcd(Q,r-1),\qquad S=\sum_{i\text{ deepest}}Q_i^{-1}.
\]
Then
\[
 M-1\le 2^C D_r S.\tag{1}
\]
At a simple root in cyclotomic layer $d$ for $a=kd'$ with dyadic part $k$, the exact order of two is $2kd$. Thus $M$ can be replaced by $\gcd(Q,d)$ without testing the residue of $r-1$. The estimate allows arbitrary branching, depth and numbers of sites.

## The positive leading deficit

For each retained node form its leading value $L_v$ by omitting the subtracted one in its successor recurrence and substituting the leading values of retained children. Leave nonretained child values exact. At the root,
\[
 L_r=2^{C_{\rm ret}}Q P,
\]
where $P$ is the product of nonselected repeated output at retained rows and of the simple roots of their omitted subtrees. Each omitted subtree root is at most the product of its dyadic multipliers and repeated outputs, by the recurrence. These subtrees are disjoint, so $L_r\le2^C D_r$.

Inducting from the deepest retained rows gives
\[
 0<1-r/L_r\le\sum_{v\text{ retained}}L_v^{-1}.
\]
In fact, at each retained node divide its actual recurrence by its leading value and use $1-\prod_j x_j\le\sum_j(1-x_j)$ for $0\le x_j\le1$. Assign each retained node to one deepest retained descendant. The assigned nodes for a deepest row $i$ lie on its ancestry path. Along the path upwards each leading value grows by a factor at least two, and $L_i\ge2Q_i$. The total reciprocal sum assigned to $i$ is therefore at most $1/Q_i$. It follows that $L_r-r\le 2^C D_r S$.

Now $L_r-r+1$ is a strictly positive multiple of $M$, since $Q\mid L_r$ and $r\equiv1\pmod M$. This proves (1). Using actual leading values also gives $M-1\le L_r S$ when boundary mass is known more precisely.

## Consequences for one large receiver and for simultaneous roots

Suppose a single physical row in the tree sends a selected factor $q^h$, where $q$ is a repeated odd prime. If $q^j\mid r-1$ with $1\le j\le h$, equation (1) gives
\[
 q^j-1\le 2^C(D_r/q^h).\tag{2}
\]
Thus a large return prime costs its shared order power in dyadic cost or in other transfer. The number of rows above and beside the site does not enter (2). For several selected $q$-return sites of total valuation $H$, let $h_*$ be the least selected valuation among the $s$ deepest sites. If $q^j\mid r-1$ with $j\le H$, then
\[
 C+\log_2(D_r/q^H)\ge (j-H+h_*)\log_2 q-\log_2(3s/2).
\]
In particular, when the order absorbs the full return $q^H$, each large deepest return block imposes a local cost. The inequality weakens when the total selected return is much larger than its shared order valuation.

The bounds can be multiplied over any set of simple seed roots because their trees are disjoint. In particular, suppose all binary transfer is supplied through simple trees, each charged tree has just one site with nontrivial return $Q_r$, and $Q_r\mid r-1$ there. Using (2) with $Q_r$ in place of $q^h$, each tree satisfies $Q_r-1\le2^{C_r}$. For $u$ charged roots and total simple binary cost $C_{\rm bin}$ this gives
\[
 \log_2D\le C_{\rm bin}+u\log_2(3/2).
\]
Since $C_{\rm bin}=a-\lfloor\log_2 D\rfloor$ at $D>1$, such aligned transfer satisfies
\[
 2\log_2D<a+1+u\log_2(3/2).
\]
When $u=o(a)$, this rules out transfer approaching the full logarithmic size $a$. The alignment condition is substantive. A receiving prime can divide the odd index of $a$ without dividing the half-order of its particular supplier's root.

## The minus side of the binary exponent

Apply the same leading-value construction to the entire binary origin and its simple forest, with actual root value $2^a$. For any selected product $Q$ and deepest selected factors $Q_i$, it gives
\[
 \gcd(Q,2^a-1)-1\le 2^{C_{\rm bin}}D\sum_i Q_i^{-1}.\tag{4}
\]
The binary row has dyadic cost zero, which does not change the geometric bound. If it is assigned to an odd deepest row with $h$ odd vertices on its path, it contributes at most $2^{-h}/Q_i$ to the sum of reciprocal leading values. The odd rows on that path contribute at most $(1-2^{-h})/Q_i$. If the binary row itself is deepest, its leading value is at least its selected factor. The positive deficit plus one is divisible by $\gcd(Q,2^a-1)$, yielding (4).

In particular, if a single physical site returns $q^h$ and $q^j\mid2^a-1$ with $1\le j\le h$, then $q^j-1\le2^{C_{\rm bin}}D/q^h$. This applies to an indirect transfer even when $q$ is unrelated to the supplier root's own order. If $D=q^h$, it gives $(h+j)\log_2q<a+O(1)$. The condition $q\mid2^a-1$ also ensures that $q$ cannot be supplied directly, since the two binary signs have no common odd factor.

More generally, let $Q$ be the full part of $\gcd(D,2^a-1)$ on primes at least $B\ge3$, and suppose $Q>1$. Select those valuations at physical sites. If there are $s_0$ deepest sites, each $Q_i\ge B$ and $s_0\le C_{\rm bin}$ because all selected supplies are from simple rows. Therefore
\[
 2^{C_{\rm bin}}\frac{D}{Q}\ge \frac{B}{s_0}(1-1/Q).\tag{5}
\]
In particular, if $\log_2(D/Q)=o(a)$ and $B\ge2^{\eta a}$ for fixed $\eta>0$, then $C_{\rm bin}\ge\eta a-o(a)$ and $\log_2D\le(1-\eta)a+o(a)$. This excludes near-full binary transfer on large primes of the minus sign in that regime. It leaves large transfers on primes whose orders do not divide $a$.

## Paying outside the large-return subtrees

Let $q^j\mid r-1$ with $j\ge1$, and mark every site returning at least $h\ge1$ copies of $q$. Suppose at least one exists. Keep only the marked sites with no marked proper ancestors, and truncate their entire subtrees by substituting $-1$ for each of those sites. Let $C_{\rm out}$ and $D_{\rm out}$ be the dyadic cost and odd repeated output of the remaining physical rows. The truncated root $R$ satisfies
\[
 R\equiv r\equiv1\pmod {q^{\min(j,h)}}.
\]
The first congruence holds because each replaced row is $-1\bmod q^h$. At each retained row, even when some evaluated children are negative, the absolute value of its recurrence is at most $(2^c+1)$ times its repeated multiplier and the product of the child absolute values. All evaluated child values are odd, hence have absolute value at least one. Iterating and using $2^c+1\le3^c$ gives $|R|\le3^{C_{\rm out}}D_{\rm out}$.

If $R\ne1$, the congruence forces
\[
 \min(j,h)\log q\le C_{\rm out}\log3+\log D_{\rm out}+\log2.\tag{3}
\]
The alternative $R=1$ requires cost one and no repeated output at every retained row, and an even number of immediate truncated children at each such row. To see this, a retained row evaluates to one only when its dyadic multiplier is two, its odd repeated multiplier is one, and its children have product one. Then all children have absolute value one. An evaluated retained row cannot be $-1$, because its child product is odd and nonzero. The negative children must therefore be cuts and must occur in pairs. In particular (3) always holds when the number of first marked sites is odd, including a single large donor with arbitrary smaller charges below it. Unlike (2), this inequality charges only rows and transfers outside the marked subtrees.

## Why depth of the selected return matters

There is a local prime tree with return $Q=19^3$ and seed root of order divisible by $19^2$, even though only one of its two deepest sites lies on the branch that returns two copies. With $q=19$, take
\[
 B=2q-1=37,\quad C'=8q-1=151,\quad A=2qC'-1=5737,\quad
 r=2AB-1=424537.
\]
All five values are prime. The simple children of $r$ are $A,B$, and $A$ has simple child $C'$. The rows $A,B,C'$ each send one copy of $q$. As a polynomial in $q$, the root is $64q^3-40q^2+1$: the linear terms cancel because one return nests below another. The exact order of two modulo $r$ is $70756=4\cdot7^2\cdot19^2$. Thus $r$ divides the binary seed at $a=35378$ to valuation one, and none of $A,B,C'$ divides the seed directly. This checks a local seed, order and simple-tree configuration. It does not complete the other seed factors or the global repeated balance.
