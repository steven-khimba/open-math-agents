# Pratt overlap charges outstanding repeated-prime supply

Let $N=2^a\prod_{p\text{ odd}}p^{e_p}$ be unitary perfect.
Write $S=2^a+1$, let $R$ be its repeated odd bases, and let $F$
be its simple odd rows reachable from the binary successor through
simple odd rows. Stop each branch on reaching a repeated base. Let
$D=\prod_{p\in R}p^{d_p}$ be the product of those boundary payments,
including direct repeated-prime payments from $S$. Put
$$
E=\prod_{p\in R}p^{e_p-d_p},\qquad
U=\prod_{p\in R}(p^{e_p}+1),
$$
and let $G$ be the remaining simple odd rows. The exponents in $E$
are nonnegative by exact incoming valuation balance. No residual
row sends an odd payment into a simple row of $F$, since its unique
valuation is already filled in the binary forest. Thus the residual
cut has the single input $D$ and no odd output:
$$
D\prod_{x\text{ residual}}(x+1)
 = 2^b\prod_{x\text{ residual}}x,
$$
where $b$ is its dyadic cost. Its abundance is $2^b/D\in(1,2)$
when there is a residual row, hence $b=\lceil\log_2 D\rceil$.

For an odd prime $q$, let $W_q$ be the completely additive
nonnegative integer weight defined by $W_q(2)=0$ and
$W_q(p)=[p=q]+W_q(p+1)$ for odd primes $p$. The recursion
terminates since all odd factors of $p+1$ are smaller than $p$.
Applying it to the residual cut and collecting the differences
$W_q(p)-W_q(p+1)=[p=q]$ for the simple residual rows gives the
exact identity
$$
W_q(U)=W_q(E)+[q\in G].
$$
This counts full virtual Pratt descendants, including paths that pass
through repeated bases. In particular $W_q(U)=W_q(E)$ for $q\in F$,
so if $E=1$ the repeated successors' full Pratt closure is disjoint
from the actual binary-simple rows.

Let $A\subseteq F$ be a Pratt antichain: no element is a proper
Pratt descendant of another. Define the completely additive weight
$L_A(k)=\sum_{q\in A}W_q(k)\log q$. At a prime $p\in A$ this is
$\log p$, since no other element of $A$ occurs among its descendants.
At an odd prime outside $A$, it is $L_A(\operatorname{oddpart}(p+1))$.
Induction on primes and additivity therefore give $L_A(k)\le\log k$
for every positive integer $k$; at 2 the weight is zero. Consequently
$$
\sum_{q\in A}W_q(U)\log q \le \log E.
$$
Equivalently the integer $\prod_{q\in A}q^{W_q(U)}$ is at most
$E$; divisibility is neither claimed nor needed. If $e_p$ is odd,
$p+1\mid p^{e_p}+1$. Therefore, still for $A\subseteq F$,
$$
\sum_{p\in R:\ e_p\text{ odd}} L_A(p)\le L_A(U)\le\log E.
$$
Here $p\notin A$, so $L_A(p)=L_A(p+1)$, and each odd repeated
source is counted separately even if its virtual descendants merge.


Only repeated bases whose own Pratt trees meet \(A\) contribute to this budget. In fact,
\[
 L_A(U)=\sum_{r\in R}(e_r-d_r)L_A(r)\le\log E_A,
 \qquad
 E_A=\prod_{r\in R:\,L_A(r)>0}r^{e_r-d_r}.
\]
The bound can also be applied separately at a repeated origin \(p\). Follow its odd output through its reachable simple rows, stopping at repeated destinations, and let \(T_p\) be the total payment there. The simple rows in this group lie in \(G\). For \(q\in F\), weight cancellation gives \(W_q(p^{e_p}+1)=W_q(T_p)\). Thus overlap can be charged to the actual recipient primes in each repeated origin's outgoing group.

## Peeling the baseline odd-exponent factors

Let \(O\) be the odd-exponent repeated bases, \(O_0\) the ones fully funded by the binary forest and \(O_1=O\setminus O_0\). Define the integers
\[
 E'=E/\prod_{p\in O_1}p,\qquad
 U'=\frac{U}{\prod_{p\in O}(p+1)}\prod_{p\in O_0}p .
\]
They are integral by the definition of \(O_1\) and \(p+1\mid p^{e_p}+1\) for \(p\in O\). Using \(W_q(p)-W_q(p+1)=[p=q]\) gives \(W_q(U')=W_q(E')+[q\in G]+[q\in O]\). For \(A\subseteq F\), the same antichain bound is now \(L_A(U')\le\log E'\). In particular, if \(E'=1\), the nonbaseline successors and the fully funded odd repeated bases have no simple binary vertex in their virtual Pratt closure.


## Weighted primitive-root budget

Suppose $R$ is nonempty and put $P=\max R$. For each $p\in R$ write
$e_p=2^{s_p}m_p$ with $m_p$ odd. For each $d\mid m_p$ with
$h_{p,d}=2^{s_p+1}d>P$, select a prime $q_{p,d}$ primitive for
$p^{h_{p,d}}-1$. [Bang–Zsigmondy](https://zenodo.org/records/2131326)
applies: the exceptional index six requires base 2, and index two
cannot exceed the odd repeated base $P$. The order of $p$ at this
prime is $h_{p,d}$, so $q_{p,d}>h_{p,d}>P$. The quotient
$e_p/(2^{s_p}d)$ is odd, hence $q_{p,d}\mid p^{e_p}+1$. That
prime is a simple residual row, since it is larger than every
repeated base and already receives its one valuation from an odd
repeated row. The selected roots are distinct within one source by
orders and across sources by the same uniqueness of incoming units.

For each selected root, keep all reachable simple descendants until
repeated bases are reached. These simple branches are disjoint:
any common vertex or root lying in another branch would have two
incoming units. More explicitly, its chain of unique simple
predecessors would terminate at two different incoming edges from
repeated sources, which is impossible. A branch that pays a repeated
base consumes at least one unit of $\Omega(E)$, so there are at most
$\Omega(E)$ such charged branches. A neutral branch pays no repeated
base and hence, since odd prime successors strictly decrease along
simple rows, contains a terminal Mersenne prime unique to its branch.
Its $2$-adic cost is strictly greater than $\log_2 q_{p,d}$ by
cancellation of its internal simple rows and because its abundance is
strictly larger than one.

Thus, with $L$ selected layers and $L_0=\max(0,L-\Omega(E))$, the
sum of the $L_0$ smallest values $\log_2(h_{p,d}+1)$ is at most
$b-\sum_{p\in R}v_2(p^{e_p}+1)$ (strict if $L_0>0$). Also
$L\le\Omega(E)+O(\sqrt{b/\log(2+b)})$: the neutral branches'
Mersenne terminals have distinct prime indices, whose sum has order
at least $L_0^2\log(2+L_0)$ by the usual bound on the $j$th prime.
The charge count and weighted inequality remain valid if every prime
of order $h_{p,d}$ in each selected layer is used in place of one.

## Replay

Run `python3 erdos1052-pratt-replenishment.py`. It checks the
unitary product identity, canonical binary reachability, outgoing
transfer, Pratt identities for every prime in the finite support,
every binary-simple antichain, and each selected primitive-root branch
for the five known examples. All integer inequalities are exact.

Two strict-boundary diagnostics are useful. Any dyadic size band
$F\cap[2^j,2^{j+1})$ is automatically a Pratt antichain, since odd prime
successors of a prime in that band are below its even lower endpoint.
In Wall's example the virtual chain $313\to157\to79\to5\to3$ gives
$W_3(U)=1$ with $3\in F$ and $E=5$; the weight of the overlap is
budgeted but its prime need not divide $E$. The local residual block
$3^3\to7$ with 7 Mersenne has exact input $D=27$, $E=1$, dyadic cost
five and abundance $32/27$. Its primitive order-six root is neutral,
so the neutral root alternative is essential. The block by itself is
not a complete unitary perfect number.
