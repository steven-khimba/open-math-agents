# Valuation transfer after collapsing the simple-prime forest

Let $n$ be unitary perfect, with binary component $2^a$
and at least one repeated odd prime power. Write $R$ for the
repeated odd primes and $e_q=v_q(n)$. Use the binary component
and the repeated odd prime powers as origins. Each simple
odd prime is assigned to the first origin reached by
following suppliers upwards. This is well defined: a simple
prime has exactly one supplier by the valuation balance,
and a simple supplier is strictly larger than the prime
it supplies. Write $F_w$ for the simple primes assigned to
origin $w$. The binary origin has $w=2^a$, with successor
$2^a+1$.

Let $D_w$ be the part supported on $R$ of
$(w+1)\prod_{p\in F_w}(p+1)$, and let $c_w$ be its 2-adic
valuation before that restriction, so
$c_w=v_2(w+1)+\sum_{p\in F_w}v_2(p+1)$. Define the abundance
of the group to be
$$
A_w=(1+1/w)\prod_{p\in F_w}(1+1/p).
$$
Then the following identities and constraints hold:
$$
wA_w=2^{c_w}D_w,\qquad
\prod_w D_w=\prod_{q\in R}q^{e_q},\qquad
1<A_w<2.
\tag{1}
$$
Every simple divisor of a successor in group $w$ belongs
to $F_w$, and occurs once in the product of successors.
Cancelling those simple primes proves the first identity.
The second is the odd valuation balance on $R$. The last
inequality holds because the group abundances multiply to
2 and there are at least two groups, each with abundance
greater than 1.

## Each repeated origin strictly loses size

For a repeated origin $w$, one has $c_w\ge1$, so (1) gives
$$
D_w<2^{1-c_w}w\le w.
\tag{2}
$$
For the binary origin $D_{2^a}\le2^a+1$. If that origin
has no simple descendants this is equality, and otherwise
$c_{2^a}\ge1$ yields the strict bound $D_{2^a}<2^a$.

Join origin $w$ to repeated prime power $q^{e_q}$ when
$q\mid D_w$, counting $v_q(D_w)$ as the contribution.
In particular, this counts the entire contribution
through all intermediate simple primes assigned to $w$.
If $w$ is a repeated origin and supplies the full exponent
of $q$, then $q^{e_q}\le D_w<w$. Hence these full-supply
edges are acyclic, even after collapsing the simple
primes. The largest repeated odd prime power must receive
some valuation from the binary origin or receive valuation
from at least two different repeated origins. It must
access at least two origins in total if it exceeds
$2^a+1$. These conclusions concern origins rather than
the number of immediate simple suppliers.

More quantitatively, if all origins supplying $q$ have
prime-power value at most $W$, then the number of origins
that contribute to $q$ is at least
$$
\left\lceil\frac{e_q\log q}{\log(W+1)}\right\rceil .
$$
Indeed each origin's contribution has $q^{v_q(D_w)}
\le D_w\le W+1$. For a repeated origin, (2) gives a
strictly tighter bound which also depends on $c_w$.

## Large components require cycles upstream

Give the compressed edge $w\to q^{e_q}$ weight
$v_q(D_w)\log q$. At a repeated vertex $w$, the total
incoming weight is exactly $\log w$, and the outgoing
weight is $\log D_w<\log w$. For an odd vertex $v$,
take the subgraph of all repeated ancestors of $v$,
including $v$. Every incoming edge to this subgraph
from outside it is from the binary origin, by its
definition.

If this ancestor subgraph is acyclic, process its vertices
in topological order. The weight from the binary origin
starts at no more than $\log D_{2^a}$. Processing a
vertex removes its full incoming weight from the weight
available to unprocessed vertices and adds at most its
outgoing weight. This quantity therefore never increases.
In particular $\log v\le\log D_{2^a}$ just before processing
$v$. More generally, if the whole compressed graph is
acyclic, then
$$
\prod_{w\in U}w\le D_{2^a}
$$
for any set $U$ of pairwise incomparable repeated vertices.
Process all their strict ancestors first and sum their
incoming weights, which belong to distinct edges. With
$r$ the least repeated prime, this bounds the size of
$U$ by $\lfloor\log D_{2^a}/(2\log r)\rfloor$. In
particular any repeated prime power exceeding $D_{2^a}$
has a directed cycle among its repeated ancestors.

In fact, contract each strongly connected component of the
compressed graph to one vertex. Summing the incoming and
outgoing weights over its repeated vertices cancels all
internal transfers. The total outgoing weight is strictly
smaller than the incoming weight, since the difference is
$\sum_{w\text{ in the component}}\log(w/D_w)>0$.
The contracted graph is acyclic, so the same topological
argument shows that the total external supply to any one
component is at most $\log D_{2^a}$. In particular, for each
repeated prime $q$, at most
$\lfloor\log_q D_{2^a}\rfloor$ units of its valuation can
come from outside its own strongly connected component.
Thus every repeated prime power exceeding $D_{2^a}$ lies
on a directed cycle itself. At least
$e_q-\lfloor\log_q(2^a+1)\rfloor$ units of its valuation
are internal to that component, since $D_{2^a}\le2^a+1$.

### The integer budget between components

In the contracted graph, multiply the odd prime powers
on the edges from processed to unprocessed vertices.
Initially this integer is $D_{2^a}$, and at the end it
is 1. Processing a strongly connected component replaces
its external incoming product $I$ with its external
outgoing product $O$. The strict dissipation shows
$I>O$, and both products are odd. The frontier product
therefore falls by at least 2 at every step. In particular
the number of strongly connected components on the
repeated origins is at most $(D_{2^a}-1)/2$.

Let $A_C$ be the product of the abundances of the groups
at the origins in a component, let $c_C$ be their total
2-adic cost, and retain $I,O$ as above. Cancelling the
internal transfers in (1) gives
$$
A_C=\frac{2^{c_C}O}{I}\ge 1+\frac{1}{I}
\ge1+\frac{1}{D_{2^a}}.
$$
Therefore at least one prime power in the groups of this
component is at most $k_C(D_{2^a}+1)$, where $k_C$ is the
number of repeated origins and assigned simple primes in
it. Indeed $\log A_C\ge1/(D_{2^a}+1)$ while the sum of its
log abundance factors is at most $k_C$ divided by its
least prime power. These bounds control the number of
components and force a small component or a simple
descendant when the binary transfer is bounded. They do
not bound the internal size of a strongly connected
component.

The ratio $I/O$ also fixes its 2-adic cost exactly:
$c_C=\lceil\log_2(I/O)\rceil$ since $1<A_C<2$.
Thus $k_C\le c_C\le\lceil\log_2 D_{2^a}\rceil$.
With the repeated bases in a fixed finite set, the
[$S$-unit argument](erdos1052-self-transfer-polynomial.md#a-fixed-set-of-repeated-bases-and-bounded-simple-descendants)
implies that if a repeated exponent tends to infinity,
its own group has a growing number of simple
descendants. Hence the external ratio $I/O$ of its
strongly connected component must also tend to infinity.

## The outgoing valuations determine the 2-adic cost

By (1), $\log_2(w/D_w)<c_w<1+\log_2(w/D_w)$.
Consequently
$$
c_w=\left\lceil\log_2(w/D_w)\right\rceil ,
\qquad w/D_w\ne 2^j\quad(j\in\mathbb Z).
$$
In particular $c_{2^a}=a-\lfloor\log_2 D_{2^a}\rfloor$.
Eliminating $a$ from the total cost $\sum_w c_w=a+1$
gives a necessary condition on the array of transferred
valuations, expressed using only the repeated origins
and the binary transfer:
$$
\sum_{r\in R}\left\lceil\log_2(r^{e_r}/D_{r^{e_r}})\right\rceil
 =1+\left\lfloor\log_2 D_{2^a}\right\rfloor .
\tag{3}
$$
In addition, (1) gives
$\prod_{r\in R}r^{e_r}/D_{r^{e_r}}=D_{2^a}$.
The strict losses (2) show $D_{2^a}>1$. Subtract the
logarithm of this identity from (3) to obtain
$$
\sum_{r\in R}
\left(\left\lceil\log_2(r^{e_r}/D_{r^{e_r}})\right\rceil
      -\log_2(r^{e_r}/D_{r^{e_r}})\right)
=1-\{\log_2 D_{2^a}\}<1.
$$
The braces denote fractional part. Thus the total gap
from each repeated ratio's logarithm to its next integer
is less than one.

For a sole repeated odd prime $r$, let $u$ be the
valuation at $r$ transferred from the binary origin.
Then $u\ge1$, and the cost of the repeated origin and
its simple descendants is exactly
$\lceil u\log_2 r\rceil$. This includes transfer along
simple paths, so $u$ can exceed $v_r(2^a+1)$.

## A bound for a single immediate supplier

If an odd prime $q$ divides $x^m+1$, write $d$ for half
the order of $x$ modulo $q$. Then $d\mid m$, $m/d$ is odd,
and $d\le(q-1)/2$. By lifting the exponent,
$$
v_q(x^m+1)=v_q(x^d+1)+v_q(m/d)
\le\frac{((q-1)/2)\log x+\log(2m)}{\log q}.
$$
So a single supplier contributing at least $H$ units of
valuation at $q$ has either $x\ge q^{H/q}$ or
$m\ge q^{H/2}/2$. This applies also to the immediate
binary supply with $(x,m)=(2,a)$. If a very high exponent
is split among many immediate suppliers, this bound
alone is weaker. The compressed identities above count
those suppliers together whenever they descend from the
same origin.

## Fixing the binary transfer makes the other groups finite

Let $D=D_{2^a}>1$ and
$b=1+\lfloor\log_2 D\rfloor$. Call the odd prime-power
components outside the binary group the residual components.
The residual components include all repeated prime powers,
and their abundance and 2-adic cost are determined by $D$:
$$
\prod_{w\text{ residual}}(1+1/w)=\frac{2^b}{D},\qquad
\sum_{w\text{ residual}}v_2(w+1)=b .
$$
The first follows from $A_{2^a}=D/2^{b-1}$ and the full
abundance 2. The second follows from the binary group's
cost $a-(b-1)$ and the total cost $a+1$. In particular there
are at most $b$ residual components. Each prime dividing
$D$ must be the base of a repeated residual component.

For fixed $D$, enumerate the residual components in
increasing order. At a prefix with remaining target $T>1$
and remaining cost $h$, the next component $x$ must satisfy
$x\le hT/(T-1)$. If $x>h$, this follows from
$(1+1/x)^h\le(1-h/x)^{-1}$, and otherwise the bound is
immediate. Every odd denominator prime of $T$ must occur
among the remaining bases. No base may occur twice. For
two remaining components $x<y$ with $T=N/M$ in lowest terms,
writing $\Delta=N-M$ gives
$$
(\Delta x-M)(\Delta y-M)=NM.
$$
Both factors are positive. The smaller factor is a divisor
of $NM$ at most $\sqrt{NM}$, so this case can be enumerated
directly. One remaining component has $x=1/(T-1)$.
These finite branches give all residual possibilities for
fixed $D$, without a bound on $a$.

There is also an explicit bound for each fixed transfer.
Write the remaining target at position $i$ in lowest
terms as $N_i/M_i$. Then
$x_i\le bN_i\le b2^b\prod_{j<i}x_j$. Induction gives
$x_i\le(b2^b)^{2^{i-1}}$. In particular a repeated
component $q^e$ satisfies
$$
q^e\le(b2^b)^{2^{b-1}} < (2bD)^D.
$$
Writing $L=e\log q$, this implies
$D>L/\log(4L\log L)$. Indeed $b\le2\log D$ for $D\ge3$;
if $D<L$, bound $\log(4D\log D)$ by
$\log(4L\log L)$, and otherwise the claim is immediate.

The remaining unknown simple-prime forest belongs to the
binary group. Its odd factors in simple successors can
only be other members of this forest or primes dividing
$D$. A simple prime cannot use a base already assigned to
a residual component. Its abundance is strictly below
$T_0=D/2^{b-1}$, and is exactly $T_0/(1+2^{-a})$.
Thus it is possible to bound $a$ by certifying a uniform
gap below $T_0$ for the permitted simple forests.

At a visible prefix of abundance $A<T_0$ with $j$ roots and
total unspent valuation $d$ from $D$, take
$c=2j+8+2d$ and $H=\lfloor2c/(1-A/T_0)\rfloor+1$.
If the first new prime exceeds $H$, the logarithm of the
remaining abundance is at most $c/H$. The current roots
charge at most $2j/H$. A new terminal consuming any
valuation from $D$ charges at most $2/H$, and there are at
most $d$ such terminals. The rest are Mersenne primes,
whose paths contribute at most $8/H$ as in the
[pure-forest certificate](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests).
It follows that the abundance in this branch is at most
$A/(1-c/H)<T_0$. Otherwise the next prime is enumerated
through $H$, using any subset of current roots and any
divisor of the unspent transfer as the odd part of the
successor. Values of abundance at least $T_0$ are rejected.
If the search exhausts all states, its upper bounds give
a finite bound on $a$. For each remaining $a$, close
$2^a+1$ through simple successors, stopping at the primes
dividing $D$. The closure must avoid all other residual
bases and give exactly the required valuations. The full
balance then decides the candidate.

The [exact certificate](erdos1052-small-binary-transfer.py)
checks all 56 odd transfers from 3 through 113. It visits
301,110 residual states and 2,961 binary forest states
with greatest horizon 1,697, then checks 14 complete
binary seeds. It finds only $90$, whose transfer is 3.
Consequently every other unitary perfect number with a
repeated odd prime has binary transfer at least 115.
One branch has repeated component $5^2$ and is checked
by the existing
[sole-core certificate](erdos1052-terminal-prime-bounds.md#classification-for-134-small-sole-repeated-cores).

The binary-group cancellation is related to the
[repeated-19 reduction in PR 46922](https://github.com/lefttosolve2/open-math-agents/pull/46922).
That reduction uses an abundance identity to bound the
complementary components in its single-prime branch. The
enumeration here fixes the entire transfer product and
allows any number and choice of repeated primes.

As a consistency check, the certificate also independently
excludes any other repeated-prime solution with $a\le9$.
The transfer bound handles $a\le6$. At $a=7,8,9$, direct
binary closure leaves respectively the transfer sets
$\{129\}$, $\{129,257\}$ and $\{135,513\}$.
For transfer 129 the two required repeated powers of
3 and 43 leave at most six units of 2-adic cost. Prime 5
contributes at most $6/5$ and uses at least one unit.
All other available primes contribute at most $14/13$
per unit, so the residual abundance is strictly below
$256/129$. The same cost comparisons for transfers 135
and 513 use a finite table through 200 and bound every
additional cost unit by $201/200$.

For transfer 257 at $a=8$, the table first forces simple
3 and 5. Then 5 supplies 3, so no other simple prime is
$2\bmod3$. The table now forces simple 7 and 13. With
$257^e$ repeated, the four simple primes leave at most one
additional component. Their simple abundance is $128/65$,
so the value of that component would have to be
$257(257^e+1)/(3\cdot257^e-257)$. For $e\ge2$ it lies
strictly between 85 and 86, which is impossible. This
small-$a$ check is weaker than the published lower bound
$a>10$ for a sixth example by
[Subbarao, Cook, Newberry and Weber](https://www.math.ualberta.ca/~subbarao/documents/Subbarao_Cook_Newberry_Weber1972.pdf).
