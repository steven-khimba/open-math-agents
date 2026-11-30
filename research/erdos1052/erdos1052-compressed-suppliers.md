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
