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

There is a quantitative version for the weights on the cycle
itself. Write \(s=|R|\), \(F=\log D_{2^a}\) and
\(L_q=e_q\log q\). If \(L_q>F\), some directed cycle
through \(q\) has every edge of weight at least
\[
 \frac{L_q-F}{s^2}.
\]
Self-edges count as cycles. To prove this, attach a sink to
each repeated vertex \(w\) with edge weight \(\log(w/D_w)\).
All repeated vertices now conserve weight, with total input
\(F\) from the binary source. Repeatedly subtract the
minimum edge weight around a simple directed cycle. This
removes at least one internal edge each time, so it uses
at most \(s^2\) cycles. The remaining acyclic weights
decompose into source-to-sink paths of total weight \(F\).
Each such path enters \(q\) at most once. Thus at least
\(L_q-F\) of the original incoming weight at \(q\) was
removed along cycles through \(q\). One of those cycles
carried at least the displayed weight.

### The integer budget between components

For any directed cycle \(w_i=p_i^{e_i}\) of repeated
origins, choose at least one immediate supplier from each
group for its successor base \(p_{i+1}\). The suppliers
can include the origin itself. Let \(h_i\) be the total
valuation selected on edge \(i\), \(E_i=h_i\log p_{i+1}\)
its weight, and
\[
 P=\prod_i p_i^{e_i-h_{i-1}} .
\]
This integer is the product of all incoming prime powers
to the cycle that the chosen suppliers leave out. If
\(\mathcal S\) is the set of chosen suppliers, then
\[
 \sum_{x\in\mathcal S}\frac{2}{x+1}\ge \frac1{P+1}.
 \tag{*}
\]
In particular, if \(k=|\mathcal S|\) and each chosen
supplier transfers a prime power of size at least \(T>1\),
then \(T\le k(P+1)\).

For the proof, retain the origin and exactly the simple
ancestors of the selected suppliers, including the selected
simple vertices. Write \(\mathcal J_i\) for the retained
prime powers in group \(i\). Multiplying their successors
and cancelling each retained simple prime through its
unique supplier gives
\[
 K_i p_{i+1}^{h_i}=w_i\prod_{x\in\mathcal J_i}(1+1/x)
\]
for a positive integer \(K_i\); unselected factors are
absorbed into \(K_i\). Over the cycle this gives
\(\prod_i K_i=P\prod_{x\in\bigcup_i\mathcal J_i}(1+1/x)\),
so the product of abundance factors is at least \(1+1/P\).
In each group, assign every retained vertex to one chosen
descendant, allowing assignment to itself. These classes
are chains. A path from a prime power \(x\) toward its
ancestors grows by at least the recurrence \(y\mapsto2y-1\).
Here the steps follow odd factors of even successors.
By telescoping, a class assigned to a supplier \(x\)
has abundance at most \((x+1)/(x-1)\). Taking
reciprocals and expanding the product bound
\(\prod_x(1-2/(x+1))\ge1-\sum_x2/(x+1)\) proves (*).
Each selected supplier transmitting a prime power at
least \(T\) has \(x+1\ge2T\), proving the claim.

If one supplier is chosen per edge of a cycle of length
\(m\), this gives \(\min_i E_i\le\log P+\log(2m)\).
Since \(E_i<\log w_i\), the identity
\(\log w_{i+1}=E_i+(e_{i+1}-h_i)\log p_{i+1}\)
propagates the bound around the cycle. Starting at the
edge of least weight and adding each missed incoming
contribution once gives
\[
 \max_i\log w_i\le 2\log P+\log(2m).
\]
In particular this bounds the cycle by the binary input
when each edge's entire weight comes from one supplier,
there are no additional edges between its vertices, and
the cycle is a whole strongly connected component.
In that case \(\log P\le\log D_{2^a}\) by the contracted
graph bound.

The same integer-product argument can use all internal
targets of an entire strongly connected component at
once. Suppose every origin in the component is at least
\(T>1\), and choose all internal valuations supplied
by physical rows \(x\ge T\). Let \(W_{<T}\) be the total
logarithmic weight of internal transfers from rows
below \(T\). The analogue of \(P\) is the external input
product times \(\exp(W_{<T})\), since all selected internal
factors cancel in the product. All retained rows are at
least \(T\), including origins without a selected
descendant. There are at most \(c_C=\sum_{w\in C}c_w\)
retained rows, since every odd row has dyadic cost at
least one. Thus \(1+1/P\le(1+1/T)^{c_C}\), which gives
\(T+1\le c_C(P+1)\) by the reciprocal product inequality.
As the external input product is at most \(D_{2^a}\),
this yields the cut bound
\[
 W_{<T}\ge \log(T+1)-\log(2c_C)-\log D_{2^a}.
\]
This applies even when the component has several
competing internal edges and several suppliers per target.

For fixed repeated support \(R\), the height cut also
admits a logarithmic-form estimate. Retain all the rows in
the component of size at least \(T\), assuming all its
origins are at least \(T\). Let \(J\) be the product of the
unretained simple children of retained rows. They are the
roots of disjoint omitted subtrees. Let \(P\) be the same
external input times the omitted internal transfer product.
Cancelling the retained simple factors and the selected
internal odd valuations gives an abundance
\(A=2^c O J/P\), where \(c\) is the retained dyadic cost
and \(O\) is a product of repeated external factors.
The numerical numerator lies between \(P\) and \(2P\).
In particular \(c\) and the valuations in \(O/P\) are
\(O_R(\log(2P))\). Put \(H_J=1+\log J\). Using \(J\)
as the last base with coefficient one gives weighted
coefficient parameter \(O_R(1+\log(2P)/H_J)\) by
equation (1.3) and Corollary 2.3 of
[Matveev](https://www.mathnet.ru/eng/im314). If \(J=1\)
use the fixed-base bound. The \(k_T\) retained rows have
\(\log A\le k_T/T\), so the height inequality is
\[
 \log(T/k_T)
 \le K_R H_J\left(1+\log^+\frac{\log(2P)}{H_J}\right).
\]
When the omitted subtrees have dyadic cost \(c_-\) and
transfer product \(D_-\), their exact product relation
gives \(J\le 2^{c_-}D_-\). In particular a bounded pure
omitted forest gives a power lower bound on \(\log P\)
in \(T/k_T\), in place of the integer-gap logarithm.
For a whole component take \(J=1\) and \(P=I\), its
external input product. Using \(T\) equal to its smallest
row shows that the component contains a row of size
at most \(k_C(2+\log I)^{K_R}\).

### A cycle with concentrated transfers

On a cycle of length \(m\), let \(F_0\) be the total
logarithmic incoming weight other than the full transfers
along the displayed cycle. Summing conservation over its
origins shows \(F_0\) equals the sum of their log losses
\(\log(w_i/D_{w_i})\) and the weights of their outgoing
transfers outside the displayed edges. For any two origins
on the cycle, the difference between their log sizes
has absolute value at most \(F_0\). This follows by
propagating \(L_{i+1}\le L_i+d_{i+1}\) in both directions
around the cycle, with \(L_i=\log w_i\) and non-cycle
incoming weights \(d_i\) summing to \(F_0\).

Suppose all but \(M\) of the log weight along the displayed
edges comes from \(k\) supplier rows. List their contributions
as \(h_1\le\cdots\le h_k\), in logarithmic units. Retain the
cycle origins and the simple ancestry of the selected rows
with indices at least \(j\). The cancelled-product identity
gives an abundance of at least \(1+1/P\), where
\(\log P\le F_0+M+\sum_{i<j}h_i\). A selected row has
successor at least \(2\exp(h_j)\), and its origin has
log size at least \(h_j\). Hence every cycle origin has
log size at least \(h_j-F_0\). The simple ancestry
contributes at most \(2k\exp(-h_j)\) to the log abundance,
by the same chain estimate as in (*). Including the
origins bounds the total by \((2k+m)\exp(F_0-h_j)\).
Since \(\log(1+1/P)\ge1/(P+1)\), we obtain
\[
 h_j\le 2F_0+M+\log(2(2k+m))+\sum_{i<j}h_i.
\]
Iterate this inequality and use the incoming balance
at each origin. This gives
\[
 \max_i\log w_i\ll 2^k\bigl(1+F_0+M+\log(k+m)\bigr).
\]
The bound allows the prime bases to vary. It gives a
polynomial bound in the remaining dyadic budget for
bounded \(k\) and polynomially bounded \(F_0\) and \(M\).

With fixed repeated support, a small simple frontier can
replace the bound on \(k\). Keep the ancestry of one
heaviest marked supplier of weight \(h=h_k\), together
with all cycle origins. Let \(J\) be the simple frontier
product for this retained set and \(k_T\) its row count.
The same factorisation \(A=2^c OJ/P\) holds, where now
\(O\) includes all unselected repeated factors at retained
rows and \(\log P\le F_0+M+kh\). Every retained row has
log size at least \(h-F_0\). Applying the logarithmic-form
bound gives
\[
 h\le F_0+\log k_T
    +K_R(1+\log J)\log(2+F_0+M+kh).
\]
If \(F_0\), \(M\), and \(\log J\) are polynomially bounded
in the residual dyadic cost, so is \(h\), by absorbing
the logarithm of \(h\) in this inequality. The same holds
for the origin sizes in logarithmic units, since each
\(\log w_i\le F_0+M+kh\) and \(k,k_T\) are at most the
residual cost. The exact relation also gives
\(\log J\le\log P-(c-1)\log 2-\log O\), so bounding the
remaining gap on its right suffices for the frontier
condition.

Using the weighted form gives a more explicit bound
for this same cut:
\[
 h\ll_R F_0+\log(2k_T)
       +H_J\left(1+\log\!\left(1+k+\frac{1+F_0+M}{H_J}\right)\right).
\]
Indeed, compare \(\log A\le k_T\exp(F_0-h)\) with the
weighted lower bound and divide by \(H_J\). In the
resulting logarithm use
\(1+v+kz\le(1+v+k)(1+z)\) for
\(v=(1+F_0+M)/H_J\) and \(z=h/H_J\), then absorb the
multiple of \(\log(1+z)\). This holds for the single
cut around the largest supplier.

### Deleting suppliers from a strongly connected component

Let \(C\) be a strongly connected component of the original
graph on repeated origins. Write \(F\) for its external
incoming log weight and \(k\) for the number of physical
rows supplying its internal edges. If \(k\ge1\), then
\[
 \max_{q\in C}e_q\log q\ \le\ 2^k\bigl(F+\log(6k)\bigr).
\]
This counts distinct supplier rows across all internal edges.

Fix \(q\in C\). Remove internal transfers one physical
supplier at a time and let \(W\) be the total weight removed
so far. Replace each removed flow with an input at its target
and an output at its source, retaining the original external
flows and losses. This gives a conserving graph on the same
vertices, with total external input \(F+W\). After contracting
its current strongly connected components, each one's
intake is at most \(F+W\). Thus if \(e_q\log q>F+W\),
the current component of \(q\) has internal transfers.
Every vertex there then supplies an internal edge.

Retain the origins and the simple ancestry of all current
internal suppliers there. The cancelled-product identity gives
abundance at least \(1+1/P\), where \(P\) is the external
input product and \(\log P\le F+W\). If its smallest remaining
internal supplier row is \(x\), all the retained rows are
covered by at most \(k\) chains starting at physical suppliers
no smaller than \(x\). Their combined log abundance is at most
\(2k/(x-1)\) by telescoping. Consequently \(x-1\le 2k(P+1)\)
and \(\log x\le F+W+\log(6k)\).

The exact dyadic cost can sharpen this step. If \(c\)
is the retained cost, the numerator \(PA\) is divisible
by \(2^c\), by cancellation of odd factors only. Since
\(1<A<2\), we have \(c<1+\log_2 P\). Let \(\Delta\)
be the least positive residue of \(-P\) modulo \(2^c\).
Then \(PA-P\ge\Delta\), so the chain estimate gives
\[
 x\le 1+\frac{2k}{\log(1+\Delta/P)}.
\]
If a deletion leaves the component unchanged, let \(B'\)
be the product of the internal transfers removed in that
step. Then \(P'=PB'\) and \(c'\le c\), since the retained
ancestry shrinks. The residues therefore satisfy
\(\Delta'\equiv B'\Delta\pmod{2^{c'}}\).

Delete the remaining internal contributions from that row
to the original \(C\). Their total weight is less than
\(\log x\), since the odd part of \(x+1\) is smaller than \(x\).
Hence \(W_{\rm next}\le2W+F+\log(6k)\). The procedure stops
when \(e_q\log q\le F+W\), which must happen within \(k\)
deletions. Iterating from \(W=0\) proves the bound.

For fixed repeated support \(R\), one can count only simple
supplier rows. Let \(L=\max_{q\in C}e_q\log q\) and delete
all direct internal transfers from the repeated roots
initially. Their total weight is \(O_R(1+\log L)\), by
lifting the exponent at each fixed receiving prime distinct
from the source. There are no direct self-transfers.
Starting the same recurrence with this initial weight and
\(k\) simple supplier rows gives
\(L\ll_R 2^k(F+1+\log(k+1)+\log L)\).
Substituting \(L/2^k\) and absorbing its logarithm gives
\(L\ll_R 2^k(F+k+1)\), including \(k=0\) when the direct
transfers alone supplied all internal edges.

### Deletion with suppliers on ancestry chains

Mark some of the physical supplier rows of \(C\), with total
unmarked internal log weight \(M\), and partition the \(k\)
marked rows into \(d\) ancestry chains within origin groups.
Suppose one chain contains \(n\) marked rows and the
other chains together contain \(m=k-n\). Then
\[
 L\le 2^m\left(1+\frac{n}{m+1}\right)^{m+1}
             \bigl(F+M+\log(6d)\bigr),
 \qquad L=\max_{q\in C}e_q\log q.
\]
There need not be a dominant directed cycle in \(C\).

Run the preceding deletion procedure after removing all
unmarked internal supply initially. Thus the initial external
input weight is \(F+M\). Fix the target \(q\) and delete a
smallest remaining internal supplier in its current component
at each step. To obtain the cut bound on its size, use the
lowest current internal supplier of each active chain to
cover all retained rows by at most \(d\) ancestry paths.
This replaces \(k\) by \(d\) in the reciprocal-gap estimate.
The component of \(q\) can only shrink. Its
remaining eligible physical suppliers are consequently a
shrinking set, so deletion sizes are nondecreasing. All
previously deleted suppliers on the same ancestry chain as
the current supplier \(x\) lie below \(x\).

Let \(h\) be the original marked internal weight of \(x\)
and \(\sigma\) the sum of deleted weights in its chain.
If a row \(y\) has simple child \(z\) and marked transfer
factor \(d_y\), then \(y+1\ge 2d_yz\), so \(y\ge d_yz\).
At the bottom use \(y\ge d_y\). Packing the marked factors
on the path below and including \(x\) gives
\(\log x\ge h+\sigma\). On deleting \(x\), all its still
present marked contributions to \(C\) are deleted at once.
The preceding cut bound therefore gives
\[
 h\le K+W-\sigma,\qquad K=F+M+\log(6d),
\]
with \(W\) now counting only deletions of marked rows.
Along a run of \(\ell\) deletions on the same chain, \(W-\sigma\)
stays constant, so \(K+W\) grows by at most \(1+\ell\).
Other steps each grow it by at most 2. There are at most
\(m\) other steps, hence at most \(m+1\) runs on the chosen
chain, with lengths summing to at most \(n\). Arithmetic
geometric mean, padding with zero lengths, bounds the
product of their growth factors by
\((1+n/(m+1))^{m+1}\). At stopping, the target log size
is at most \(F+M+W\), proving the claim.

Another bound uses only the number \(d\) of chains.
Write \(A_t=K+W_t\) after \(t\) deletions. The accumulated
weight in a chain immediately after it is updated is at most
the preceding value of \(A_t\). The last updates in distinct
chains occurred at distinct times. Since \(A_t\) is
nondecreasing, \(A_t/K\le f_d(t)\), where \(f_d(t)=0\) for
\(t<0\) and
\[
 f_d(t)=1+\sum_{i=1}^{d} f_d(t-i)\qquad(t\ge0).
\]
In particular \(f_1(t)=t+1\), and \(f_2(t)=\mathrm{Fib}_{t+3}-1\),
with \(\mathrm{Fib}_0=0,\ \mathrm{Fib}_1=1\).
For fixed \(d\ge2\), \(f_d(t)=O_d(\lambda_d^t)\), where
\(\lambda_d\in(1,2)\) solves
\(\lambda_d^d=\sum_{i=0}^{d-1}\lambda_d^i\). Adding
\(1/(d-1)\) makes the recursion homogeneous, and its
initial values are bounded by a multiple of \(\lambda_d^t\).

Let \(b\) be the total residual dyadic cost. Here \(k\le b\)
and \(F\le\log D_{2^a}<b\log 2\). If \(M\) is polynomially
bounded in \(b\), a bounded \(m\) gives \(L\) polynomial
in \(b\). More generally \(m=o(b)\) gives \(\log L=o(b)\)
when \(b\) tends to infinity, because
\((m+1)\log(1+b/(m+1))=o(b)\).
The [cycle calculation](erdos1052-cycle-chains.md) gives
an alternative proof when the chosen transfers follow a
directed cycle.

### Deletion by bands of supplier height

Alternatively, partition the logarithmic heights of the
marked suppliers into bands \([U_j,\rho U_j)\), with
\(\rho>1\) and \(U_j=\rho^j\). In each occupied band let
\(d_j\) be the number of ancestry chains in a partition
of its suppliers. Then with \(K'=F+M+\log(6k)\),
\[
 L\le K'\prod_j(1+\rho d_j).
\]
At each step choose the band containing the smallest
current internal supplier in the component of \(q\).
Delete all remaining marked transfers in that band
throughout the original \(C\). The cut bound puts the
logarithmic height of the chosen smallest supplier at
most \(K'+W\), and hence all suppliers in that band at
most \(\rho(K'+W)\). Along any one ancestry chain the
product of all its marked transfer factors is at most
the largest row of the chain, by the packing inequality
above. Deleting the band therefore adds at most
\(\rho d_j(K'+W)\) to \(W\). Each band is deleted at
most once, which gives the product bound at stopping.

### The budget identity for a component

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

### The gap below the next power of two

The residual graph after binary closure has abundance
\(2^c/D\), where \(D>1\) is the binary transfer and
\(c=\lceil\log_2 D\rceil\). Let \(G=2^c-D\). In a
topological ordering of the strongly connected components,
let \(s_i\) be the total dyadic cost through component \(i\),
and let \(F_i\) be the odd frontier product after those
components have been processed. The frontier includes all
supplies to unprocessed bases from the binary transfer or
processed components, so \(F_0=D\) and \(F_h=1\) for
\(h\) strongly connected components.

Cancelling the supplies internal to the processed set gives
its abundance as \(N_i/D\) with \(N_i=2^{s_i}F_i\).
Every new component has abundance greater than one, hence
\[
 D=N_0<N_1<\cdots<N_h=2^c.
\]
Each difference \(N_{i+1}-N_i\) is a positive odd multiple
of \(2^{s_i}\). Since every strongly connected component
has dyadic cost at least one, \(s_i\ge i\). It follows that
\[
 G\ge\sum_{i=0}^{h-1}2^{s_i}\ge 2^h-1.
\]
In particular there are at most \(\lfloor\log_2(G+1)\rfloor\)
strongly connected components. If there are at least two,
all components other than the last have combined dyadic
cost at most \(\lfloor\log_2(G-1)\rfloor\), since
\(2^{s_{h-1}}\le 2^c-N_{h-1}<G\).

For \(D=2^c-1\) the residual graph must be strongly connected.
For \(D=2^c-3>1\), a split into two components forces
\(s_1=1\) and \(N_1=D+1\). Its first component consists of
one prime power with abundance \((D+1)/D\), so that power
is exactly \(D\). This vertex receives its entire incoming
supply from the binary transfer. Since binary closure has
already absorbed the simple vertices it supplies, \(D\)
must be a proper prime power. Thus in the gap-three case the
residual graph is strongly connected whenever \(D\) is
prime or has at least two distinct prime factors.

The incoming product \(I\) of any source component divides
\(D\), and its abundance is at least \(1+1/I\). The full
abundance is \(1+G/D\), so \(I\ge D/G\). If every prime
factor of \(D\) exceeds \(G\), every proper divisor of
\(D\) is smaller than \(D/G\). Thus there is one source
component and it contains the whole support of \(D\).

There is also a bound on the number of sources that uses
only \(D\) and \(G\). The incoming products \(I_1,\ldots,I_t\)
of the source components are disjoint factors of \(D\).
Multiplying their abundance bounds gives
\[
 1+\frac GD\ \ge\ \prod_{j=1}^t(1+I_j^{-1})
 \ \ge\ (1+D^{-1/t})^t .
\]
For the second inequality, apply AM–GM to the terms in
each elementary symmetric sum of the \(I_j^{-1}\), using
\(\prod I_j\le D\). In particular, two sources would give
\(G\ge 2\sqrt D+1\). Thus \(G<2\sqrt D+1\) forces a unique
source, without any restriction on the prime factors of
\(D\).

If that source is proper, its abundance is strictly below
the full abundance and its incoming product \(I\) satisfies
\(I>D/G\). Hence the product \(D/I\) of all direct binary
supplies to other components is a divisor of \(D\) smaller
than \(G\). Every complete prime-power block in \(D\) of
size at least \(G\) must enter the source. At fixed gap this
bounds both the number of components and the direct binary
supply outside the source, independently of \(D\).

The same condition makes the entire condensation a chain
ordered by reachability. At a topological cut after a
processed set, write \(N=2^sF\) and \(H=2^c-N\).
The remaining abundance is \(1+H/N\), and the incoming
products of its source components divide the frontier
product \(F\) in disjoint blocks. Two sources would give
\[
 H\ge N(2/\sqrt F+1/F)=2\sqrt{2^sN}+2^s\ge2\sqrt D+1,
\]
which is impossible since \(H\le G\). Every nonempty
remainder therefore has exactly one source. In the
resulting topological ordering, consecutive components
must have an edge between them. Otherwise the latter
component would already be another source before the former
was processed. If the next component is proper in the
remainder, its incoming product \(I\) satisfies \(I>N/H\),
so the product of frontier blocks bypassing it is
\(F/I<H/2^s\).

Any proper source also gives a direct test on the prime
factors of \(D\), even outside the chain regime. Process it
first and write \(J=D/I\). Both \(N_1\) and \(D\) are
multiples of \(J\), so \(N_1-D\ge J\). The source contains
every prime dividing \(D/J\), and therefore its dyadic cost
\(s_1\) is at least \(\omega(D/J)\). Together with
\(2^c-N_1\ge2^{s_1}\), this gives
\[
   G\ge J+2^{\omega(D/J)} .
\]
If no divisor \(J\) of \(D\) meets this inequality, the
residual graph is strongly connected. In particular at
fixed \(G>1\) this holds as soon as the number of distinct
prime factors of \(D\) exceeds
\(\lfloor\log_2(G-1)\rfloor+\lfloor\log_3(G-1)\rfloor\).
Indeed a bypass \(J<G\) has at most
\(\lfloor\log_3(G-1)\rfloor\) distinct odd prime factors.

For squarefree \(D\), the first component in any
topological ordering has dyadic cost at least two. Cost
one would give a single vertex of value \(w=I\), with
its full incoming product supplied by the binary transfer.
Such a vertex is repeated after binary closure, which would
make \(I\) a proper prime power dividing \(D\).
Consequently \(s_i\ge i+1\) for \(i\ge1\), and the gap bound
improves to \(G\ge 2^{h+1}-3\).

### Cost-two sources at arbitrary gap

Write \(N_1=D+t\) for a proper first component and
\(J=D/I\) for its bypass. Then \(0<t<G\) is odd,
\(J\mid\gcd(D,t)\), its cost is \(v_2(G-t)\), and its
abundance is \(1+m/I\), where \(m=t/J\). This gives a
finite list of first transitions at a fixed gap.

Suppose \(I\) is squarefree and the first component has
cost two. Its incoming product has at most two prime
factors. A single vertex of value \(I/m\) cannot contain
the whole squarefree incoming support as a repeated power.
Hence there are two vertices of cost one. If \(I=p\)
is prime their values are \(p^e,w\) with \(e\ge2\).
The abundance identity is
\[
   (mp^{e-1}-1)(mw-p)=p+m .
\]
For \(m\ge2\), the first factor is already at least
\(p+m\), with equality only at \(m=2,p=3,e=2\).
That equality would give \(w=2\), so prime incoming
product is impossible at \(m\ge2\).

If \(I=pq\) and \(m\ge2\), order the two prime bases by \(p<q\).
Their powers are \(p^e,q^f\) with both exponents at
least two, and
\[
 (mp^{e-1}-q)(mq^{f-1}-p)=pq+m .
\]
If \(f\ge3\), the second factor alone exceeds the right
side, since \(mq^2-p-(pq+m)=(q+1)(m(q-1)-p)>0\).
Thus \(f=2\). The equation as a quadratic in \(q\) has
discriminant \(\Delta=A^2-4p^e-4\), where
\(A=mp^{e-1}\). If \(e\ge3\) and \(2p=mh+r\),
\(0\le r<m\), then
\[
  (A-h-1)^2<\Delta<(A-h)^2 .
\]
The lower inequality follows from
\(2(m-r)p^{e-1}>(h+1)^2+4\): use \(h\le p\) for
\(p\ge5\); at \(p=3\) use \(h\le2\) unless \(m=2\),
when \(m-r=2\). The upper inequality follows from
\(2rp^{e-1}+h^2+4>0\). Hence \(e=f=2\).

The resulting equation \(p^2+q^2+1=mpq\) forces
\(m=3\). For positive integer solutions ordered
\(p\le q\), replace \(q\) by the other root
\(q'=mp-q=(p^2+1)/q\). If \(p\ge2\), this positive
integer is less than \(p\): equality would give
\(p\mid1\), and \(q'<p+1\). Reorder and repeat to
reach \(p=1\), where \(q\) divides 2 and either
value gives \(m=3\). In particular
\((p-q)^2=I-1\). Thus a cost-two squarefree first
component permits only normalised jump one or three,
and in the latter case its incoming product is one
more than a square.

At \(m=1\) the incoming product is 3 or 35.
For prime \(I=p\), the identity above gives \(e=2\)
and \(p-1\mid p+1\), so \(p=3\) and the two values
are 9 and 5. For \(I=pq\), \(p<q\) still forces \(f=2\).
The discriminant argument with \(h=2p\), \(r=0\)
works for \(e\ge4\), since
\(2p^3>(2p+1)^2+4\) for \(p\ge3\). The case \(e=2\)
would require \(p^2+q^2+1=pq\). For \(e=3\), the
discriminant is \(p^4-4p^3-4\). It is negative at 3
and lies strictly between
\((p^2-2p-3)^2\) and \((p^2-2p-2)^2\) for \(p\ge7\).
At 5 the only prime root is \(q=7\), giving the two
values 125 and 49.

For squarefree gap-five transfers \(D=2^c-5\), a
nontrivial condensation would therefore have exactly two
components, with \(s_1=2\) and \(N_1=D+1\). The first
component has abundance \((D+1)/D\), so its incoming product
is divisible by \(D\) and contains the whole binary transfer.
It cannot consist of one vertex because that would have
value \(D\), a squarefree number supplied by binary closure.
It must have two vertices of cost one. In particular \(D\)
has at most two prime factors.

If \(D=p\) is prime, one vertex is \(p^e\) with \(e\ge2\).
Writing the other as \(w\), the abundance equation becomes
\((p^{e-1}-1)(w-p)=p+1\). Since \(p\equiv3\pmod4\) and its
vertex has cost one, \(e\) is even. For \(p>3\) the equation
forces \(e=2\) and then \(p-1\mid2\), a contradiction.
The exceptional value \(p=3\) has actual gap one.

If \(D=pq\), label the primes so that \(p\equiv3\pmod4\)
and \(q\equiv1\pmod4\). The vertices are \(p^e,q^f\)
with both exponents at least two. The edge from \(q\) to
\(p\) forces \(q^f\equiv-1\pmod p\), hence \(f\) is odd,
since \(-1\) is a quadratic nonresidue modulo \(p\).
The abundance identity is
\[
 (p^{e-1}-q)(q^{f-1}-p)=pq+1 .
\]
Both factors on the left are positive. If \(q>p\), the
second factor alone is at least \(q^2-p>pq+1\). Hence
\(p>q\). The first factor would exceed \(pq+1\) if
\(e\ge4\), and cost one forces \(e\) to be even, so
\(e=2\). The resulting equation implies
\(p-q\mid q^2+1\), hence \(p\le q^2+q+1\). With this
bound, \(f\ge5\) would give \(q^{f-1}-p>pq+1\).
Therefore \(f=3\).

The equation now reads \(p(q^2-p)=q^3+1\). Its discriminant
as a quadratic in \(p\) is \(q^4-4q^3-4\). For \(q\ge7\)
this lies strictly between the squares of \(q^2-2q-3\)
and \(q^2-2q-2\). At \(q=5\) the only prime root is
\(p=7\), giving \(D=35\) with gap 29. A squarefree
gap-five transfer therefore always has a strongly
connected residual graph.

The same conclusion holds for squarefree gap-seven
transfers. A proper first component again has cost two,
now with \(N_1=D+3\). Its incoming product is \(D\) or
\(D/3\), since the bypass divides both \(D\) and 3.
In the latter case set \(I=D/3\), so \(I\equiv3\pmod4\)
and the first component has abundance \((I+1)/I\).
The one- and two-vertex analysis for gap five applies
to \(I\) here. It leaves only \(I=3\) or \(35\),
neither of which gives a squarefree gap-seven transfer
\(D=3I\).

If the incoming product is \(D\), one vertex would
have value \(D/3\). This is impossible if \(3\nmid D\)
and cannot receive all prime factors of \(D\) if
\(3\mid D\). Thus there must be two vertices and
\(D=pq\), with both exponents at least two. If one
prime is 3 then both primes are \(3\bmod4\), making
both exponents even because each vertex has cost one.
They cannot supply one another since \(-1\) is a
quadratic nonresidue at each prime.

For \(3\nmid D\), order the vertices as \(p^e,q^f\)
with \(p<q\). Their abundance equation is
\[
 (3p^{e-1}-q)(3q^{f-1}-p)=D+3.
\]
Both factors are positive. If \(f\ge3\), the second
factor exceeds \(D+3\), so \(f=2\). Put
\(d=3p^{e-1}-q\). The equation gives \(0<d<p\) and
\((3d-p)p^{e-1}=d^2+1\). If \(e\ge3\) then
\(0<d^2+1<p^2\le p^{e-1}\), which is impossible.
Thus both exponents are two, and the same equation
gives \((p-q)^2=D-1\). But \(D-1=2^c-8\) is
\(8\bmod16\), which rules out the split.

At squarefree gap nine, a split must start with three
vertices of cost one and absorb the whole binary transfer.
Indeed the first cost is two or three, giving
\(N_1=D+5\) or \(D+1\) respectively. With cost two the
bypass is 1 or 5. Bypass 5 again leaves abundance
\((I+1)/I\), with \(I=D/5\equiv3\pmod4\). The earlier
analysis gives \(I=3\) or 35, neither admissible here.

With cost two and bypass 1, the first component cannot
be a single vertex of value \(D/5\) since it receives all
prime factors of \(D\). If \(D=p\) is prime and the
two vertices are \(p^e,w\), their equation gives
\((5p^{e-1}-1)(5w-p)=p+5\), impossible for \(e\ge2\).
For \(D=pq\), label \(p\equiv3\pmod4\) and
\(q\equiv1\pmod4\). The exponents \(e,f\) are even and
odd respectively. The equation is
\[
 (5p^{e-1}-q)(5q^{f-1}-p)=pq+5 .
\]
It forces \(p>q\) and \(e=2\), since otherwise one factor
already exceeds \(pq+5\). In particular
\(5p-q\mid q^2+25\), giving \(p\le(q^2+q+25)/5\).
Now the second factor is at least \(5q^2-p\), which
exceeds \((pq+5)/(4p)\) under this bound. This contradicts
the identity because the first factor exceeds \(4p\).

With cost three the bypass is 1 and abundance is
\((D+1)/D\). A single vertex cannot have value \(D\).
If there are two vertices and \(D=p\) is prime, then
\(p\equiv7\pmod8\), so its repeated exponent must be even
to allow the other vertex any dyadic cost. The earlier
prime identity rules it out. If \(D=pq\), the vertex
at \(p\equiv3\pmod4\) must have cost two, forcing odd
exponent. The vertex at \(q\equiv1\pmod4\) must supply
\(p\), forcing an odd exponent as well. With both
exponents at least three, one factor in
\((p^{e-1}-q)(q^{f-1}-p)=pq+1\) already exceeds the
right side. Only the three-vertex case remains.

For prime \(D=p\), the exponent of the vertex \(p^e\)
is even because its cost is one. If \(e\ge4\), the other
two vertices must return at least three copies of \(p\).
Either both supply \(p\), giving lower bounds
\(2p-1\) and \(2p^2-1\) on their values, or just one
does, giving lower bounds \(2p^3-1\) and \(p+2\).
In either case these two upper abundance factors times
\(1+p^{-4}\) fall below \(1+1/p\) for \(p\ge23\),
so \(e=2\).

If the other two vertices are simple, the odd part of
\(p^2+1\) is too small to
contain both greater primes. Strong connectivity therefore
forces a path from \(p^2\) through one simple prime \(q\)
to the other \(r\), then back to \(p\). In particular
\(q\ge4p-3\) and \(r\ge2p-1\). Their abundance times
\(1+p^{-2}\) again falls below \(1+1/p\) for \(p\ge23\).
Thus the source cannot have just one repeated base.

Suppose instead it has an internal repeated vertex
\(R=r^f\) and one simple vertex \(s\). The outgoing odd
product is \(O=(p+1)/8\). If \(R\) supplies \(s\),
the odd part \(M=(p^2+1)/2\) can supply only \(r\)
and outgoing factors. Since \(\gcd(M,O)=1\), it
supplies only \(r\) and divides \(R\). If \(R>M\) then
\(R\ge3M\), and the abundance upper bound using
\(p^2,3M,p+2\) is below \(1+1/p\) for \(p\ge23\).
Thus \(R=M\), and the abundance identity gives
\(s=p+3+12/(p-3)\), which is not an integer.

If \(p^2\) supplies \(s\), strong connectivity
forces \(R\) to supply \(p\). It cannot also supply
the simple vertex, so \(R+1=2pk\) with \(k\mid O\).
Write \(O=kl\), so \(p=8kl-1\), with \(k,l\)
odd. Solving the abundance equation gives
\[
 s=\frac{p^2+1}{2T},\qquad T=2l(2k-1)-1.
\]
Modulo \(T\), we have \(p\equiv4l+1\) and
\((2k-1)p\equiv2k+1\). Hence \(T\) divides both
\(8l^2+4l+1\) and \(4k^2+1\). For \(k\ge3\) the
second divisibility gives \(l\le k\). If \(l\ge3\),
the first odd dividend lies below \(3T\), so it
equals \(T\). This would give \(2k=4l+3+1/l\),
impossible. At \(l=1\) we need \(4k-3\mid13\),
also impossible for odd \(k\ge3\). Finally \(k=1\)
requires \(2l-1\mid5\). Only \(l=3\) has \(p\ge23\),
and it gives \(R=45\), which is not a prime power.

Thus a prime gap-nine transfer can split only if all three
vertices of its first component are repeated. Write the
other two powers as \(R=r^f\) and \(S=s^g\), with \(R\)
supplying the one copy of \(p\) returned inside the
source. The coprimality argument for \(M\) still applies.
If \(M\) supplied only one of these bases, its power would
equal \(M\) or be at least \(3M\), and the preceding
abundance contradictions would apply. Thus \(M\) contains
both bases. Strong connectivity now forces \(S\) to
supply \(R\). If \(R\) did not supply \(S\), the full
power \(S\) would divide \(p^2+1\) and the preceding
divisor argument for \(T\) would apply unchanged. Hence
the two internal bases supply one another.

Both \(r,s\) are \(1\bmod4\) since they divide
\(p^2+1\). As \(R\) supplies \(p\), its exponent is odd
and \(r\) is a quadratic nonresidue modulo \(p\).
Quadratic reciprocity and \(p^2\equiv-1\pmod r\) give
\(r\equiv5\pmod8\). In the decompositions
\(R+1=2p s^v k\) and \(S+1=2r^u l\), the first
congruence gives \(k\equiv1\pmod4\), because
\(R\equiv5\pmod8\) and \(p\equiv3\pmod4\).
Since \(kl=O\equiv3\pmod4\), the second then gives
\(S\equiv5\pmod8\). Hence \(s\equiv5\pmod8\) and its
exponent is odd as well. This leaves only the mutually
supplying, odd-exponent internal pair in the prime case.

The abundance identity and \(R,S\ge p+2\) give
\[
   R,S\le B=\frac{(p^2+1)(p+3)}{p-3}.
\]
For example, substituting \(S=p+2\) into the product
gives the largest possible \(R\). Both exponents are
at least three, so \(r,s\le B^{1/3}<p\). Also
\(R+1\ge2ps\) gives \(s\le(p+7)/2\) for \(p\ge23\).
If \(M=r^a s^b\), then \(a+b\) is even since
\(M\equiv1\pmod8\) and both bases are \(5\bmod8\).
If \(a,b\) are even, \(M\) is a square. If both are
odd, at least one is at least three, since
\(rs\le B^{2/3}<M\). The corresponding mutual return
has even positive valuation, so that component has
exponent at least five and its base is at most \(B^{1/5}\).

Squarefree gap-nine transfers with at least four prime
factors cannot split.

In the remaining three-vertex case every value exceeds
\(D\), the second exceeds \(2D\), and the third exceeds
\(3D\). More generally, if a component of abundance
\(1+1/I\) has at least two vertices ordered by value, its
\(j\)-th value exceeds \(jI\). For \(j\ge2\), otherwise
the first \(j\) factors alone have abundance at least
\((1+1/(jI))^j>1+1/I\). The first bound follows because
the other factors each exceed one. The gap-nine source
contains a transfer prime congruent
to \(3\bmod4\), because \(D\equiv3\pmod4\). It must
receive an internal supply. A supplier has odd exponent
because \(-1\) is a quadratic nonresidue at that target,
and must have base \(1\bmod4\) because its cost is one.
If \(D\) has three prime factors, these observations
force exactly one base congruent to \(3\bmod4\). They
also bound exponent amplification into the largest
transfer prime \(p\). If an exponent supplying \(p\)
were divisible by \(p^2\), the primitive-factor bound below
would force two distinct primes above \(p\), with
product above \(p^3\), into the outgoing product.
All three source bases already divide \(D\) and are
at most \(p\), so neither forced prime could be internal.
This contradicts \(O=(D+1)/8<p^3\).

## Large returns force non-supplying vertices

Suppose distinct odd primes \(p,r\) satisfy
\(p\mid r^e+1\). Put \(s=v_2(e)\), \(k=v_p(e)\),
and \(d=\operatorname{ord}_p(r)/2\). Since \(e/d\) is
odd and \(p\nmid d\), lifting the exponent gives
\[
 v_p(r^e+1)=v_p(r^d+1)+k .
\]
For each \(1\le j\le k\), [Zsigmondy's theorem](https://doi.org/10.1007/BF01692444)
gives a prime \(q_j\) with
\(\operatorname{ord}_{q_j}(r)=2^{s+1}p^j\).
It divides \(r^{2^s p^j}+1\), hence also \(r^e+1\).
The primes \(q_j\) are distinct, and each is
\(1\bmod 2^{s+1}p^j\). In particular none of the
corresponding prime powers can supply \(p\), since
\(q_j^a+1\equiv2\pmod p\) for every positive \(a\).

Thus a supplier returning \(k\) units beyond its baseline
\(v_p(r^d+1)\) forces at least \(k\) other vertices
that cannot supply \(p\). Those vertices have distinct
bases at least \(2^{s+1}p^j+1\) for \(j=1,\ldots,k\).
This bounds the remaining number of suppliers and their
abundance even when a putative exponent is unbounded.

### Amplification into the largest incoming prime

Let a source component of the residual graph have dyadic
cost \(C\), incoming product \(I>1\), and outgoing product
\(O\). Let \(p\) be the largest prime divisor of \(I\) and
put \(u=\omega(I)\), \(b=\Omega(I)\). Suppose that one of
its vertices \(r^e\) supplies \(p\). Write \(s=v_2(e)\)
and \(k=v_p(e)\).

The \(u\) distinct prime divisors of \(I\) already occupy
vertices of this component. None is one of the forced
primes \(q_j>p\) above. The supplier \(r\) also cannot
equal \(q_j\), since \(q_j\) divides \(r^e+1\). Thus at
most \(C-\lvert\operatorname{supp}(I)\cup\{r\}\rvert\)
forced primes can be internal. Write \(t\) for the
positive excess of \(k\) over that bound, or zero when
there is no excess. For \(t>0\), the external primes
imply
\[
  2^{t(s+1)}p^{t(t+1)/2}<O<I/2^{C-1}\le p^b/2^{C-1}.
\]
The first inequality uses the smallest \(t\) possible
indices in the primitive-factor bound. The second uses
the component abundance \(2^C O/I<2\).
In particular \(t(t+1)/2<b\). For squarefree \(I\) this
gives
\[
  k\le C-u+\max\{j\in\mathbb Z_{\ge0}:j(j+1)/2<u\}.
\]
For a proper first component at a fixed transfer gap
\(G\), the bound \(C\le\lfloor\log_2(G-1)\rfloor\) and
\(u\le C\) make this uniform in \(G\). For instance, if
\(C=u=3\), each supplier into the largest incoming
prime has \(v_p(e)\le1\).

The outgoing budget is shared by all suppliers. For each
supplier \(r_i^{e_i}\), write \(s_i=v_2(e_i)\) and let
\(t_i\) be its excess as above. If some \(t_i>0\), then
\[
  2^{\sum_i t_i(s_i+1)}p^{\sum_i t_i(t_i+1)/2}<O.
\]
A forced prime shared by two suppliers contributes at
least twice to its valuation in \(O\), so the factors
may be multiplied across suppliers. In particular with
squarefree \(I\) and \(C=u\), all forced primes are
external and \(\sum_i v_p(e_i)\le u-1\).

With squarefree \(I\), the external input contributes
one copy of \(p\) and only the other vertices of the
component can supply the rest. If there are \(m\) such
suppliers, then \(m\le C-1\). Writing \(h_i\) for
the minimal-order baseline of each supplier, the same
aggregate bound gives
\[
  e_p\le u + m(C-u) + \sum_i h_i.
\]
Indeed \(\sum_i t_i\le u-1\), and each supplier can
contribute at most \(C-u\) units of amplification
before its excess is counted. If all baselines are
at most \(H\), this bounds \(e_p\) by
\(u+(C-1)(C-u+H)\). In the saturated case \(u=C\),
baseline one therefore gives \(e_p\le 2C-1\).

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

### Replacing groups by simple Mersenne primes

Take a nonempty union of repeated supplier components
with no edge to another repeated component outside the
union. Include the simple descendants assigned to its
origins and let \(I\) be the odd product entering the
union. Its abundance is \(2^c/I\in(1,2)\) by the
cut identity above. Suppose \(I\) is squarefree and
its prime factors are Mersenne primes.

The prime factors of \(I\) are repeated bases in the
removed union. Replace all the removed components
by these primes to exponent one. Their abundance is
\(2^{c'}/I\), since their successors are powers of
two. It is also in \((1,2)\). Indeed, even summing
over all exponents \(j\ge2\) gives log abundance at
most \(\sum_{j\ge2}(2^j-1)^{-1}\le2/3<\log2\).
The unique power of two in \((I,2I)\) forces \(c'=c\).
The replacement gives a smaller unitary perfect
number with the same exponent of two.

In particular, when \(D_{2^a}\) is squarefree and
supported on Mersenne primes, take the union of
all repeated components. The replacement produces
a unitary perfect number with squarefree odd part
at the same exponent of two. The
[Lean form of Graham's classification](https://github.com/lefttosolve2/open-math-agents/blob/baf842af626ca6414d80320bf4f0c9ae0b113175/proofs/Erdos1052.erdos_1052.R1.H1.lean#L1123)
then gives \(a\in\{1,2,6\}\). This puts the original
binary transfer at most 65. The
[small-transfer certificate](erdos1052-small-binary-transfer.py)
leaves only 90 among the solutions with a repeated
odd component.

The binary replacement also works if a squarefree
\(D_{2^a}\) admits a pure closure of its prime
factors, with abundance strictly below 2. Require
the roots of the closure to be exactly the prime
divisors of \(D_{2^a}\), and every repeated base in
the closure to have odd exponent in the original
number. The closure stays outside the binary forest.
It starts at repeated bases, and at a repeated base
\(q\) its successor \(q+1\) divides the original
successor \(q^{e_q}+1\). At a simple base the
original residual supplier rule keeps its children
in the residual groups or at a repeated base.
Cancelling the odd successors in the closure gives
an abundance \(2^{c'}/D_{2^a}\in(1,2)\), so the
same classification applies. Thus a solution
other than 90 with such a pure closure must have
a repeated base of even exponent in the closure.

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

## Bounds on the odd parts of the source exponents

Fix the set \(R\) of repeated odd primes and put \(s=|R|\).
Take any origin \(q^e\), including \(q=2\) with \(e=a\).
Write \(e=km\) with \(k\) a power of two and \(m\) odd.
For a repeated origin, let \(H\) be the valuation at \(q\)
supplied by all other origins after collapsing the simple
forest. For the binary origin put \(H=1+\log D_{2^a}\).
Then

\[
 \omega(m)=O_R\!\left(\frac{\log(2H)}{\log\log(3H)}\right),
 \qquad \Omega(m)=O_R((\log(2H))^{s+1}),
 \qquad
 \tau(m)\le \exp\!\left(O_R\!\left(
             \frac{\log(2H)}{\log\log(3H)}\right)\right).
\]

Here \(\omega\) counts distinct primes, \(\Omega\) counts
them with multiplicity, and \(\tau\) counts divisors.
The constants are effective for each fixed set \(R\).

### The budget of a layer

For \(d\mid m\), use the factor
\(F_d=\Phi_d(-q^k)\) if \(d>1\), and \(F_1=q^k+1\).
Their product is \(q^e+1\). Each layer contains the
simple roots of its factor and their simple descendants.
Simple roots belong to only one layer by valuation one,
and their descendants are disjoint by unique supply.
With \(C_d\) the total dyadic cost and \(h_{r,d}\) the
valuation at \(r\in R\), including direct factors of
\(F_d\) in both, cancellation gives the simple abundance

\[
 A_d=\frac{2^{C_d}\prod_{r\in R}r^{h_{r,d}}}{F_d},
 \qquad 1\le A_d<2.
\]

Write \(F_d=q^{k\varphi(d)}\exp(g_d)\) and
\(b=d/\operatorname{rad}(d)\). The Möbius product gives
\[
 g_d=\sum_{c\mid d}\mu(d/c)\log(1+q^{-kc}).
\]
This includes \(d=1\). The first nonzero term has
\(c=b\), and all subsequent terms have \(c\ge3b\).
The geometric tail after any displayed term has smaller
absolute value than that term, since consecutive indices
are odd and \(q^k\ge2\). For \(d>1\) the second
nonzero term has sign opposite the first. Consequently
\(g_d\) has the sign \((-1)^{\omega(d)}\),
\(|g_d|=O(q^{-kb})\), and \(\exp(g_d)\le1+q^{-k}\).

For an odd \(q\), put \(j_d=k\varphi(d)-h_{q,d}\).
Every \(j_d\) is positive. If \(j_d<0\), the abundance
is at least \(q/(1+q^{-k})>2\). If \(j_d=0\),
\(A_d<2\) forces \(C_d\le1\) and \(h_{r,d}=0\)
for \(r\ne q\), since \(q\ge3\). No factor \(F_d\)
is divisible by \(q\). Thus \(C_d=0\), or \(d=1\)
and \(C_d=1\) already spent on the initial factor,
would leave no simple vertices and give \(h_{q,d}=0\).
In the remaining case \(C_d=1\), the layer consists
of a single simple root \(P=2q^{k\varphi(d)}-1\)
with \(F_d=P\). This would give
\(\exp(g_d)=2-q^{-k\varphi(d)}>1+q^{-k}\).
Summing the positive \(j_d\) gives \(H\) by the odd
valuation balance. In particular every repeated
origin requires at least \(\tau(m)\) units from
other origins at its own base.

The linear form \(\Lambda_d=\log A_d+g_d\) is
\[
 \begin{cases}
 C_d\log 2-j_d\log q+\displaystyle\sum_{r\in R,\,r\ne q}h_{r,d}\log r,
       &q\ne2,\\[3pt]
 (C_d-k\varphi(d))\log 2+\displaystyle\sum_{r\in R}h_{r,d}\log r,
       &q=2.
 \end{cases}
\]
In the repeated case \(j_d\le H\), and the other
terms are nonnegative and total \(j_d\log q+O(1)\).
In the binary case the odd transfer valuations are
bounded by \(\log D_{2^a}\), and the coefficient of
\(\log2\) is bounded by the abundance identity.
Thus all coefficients are \(O_R(H)\).

### Counting layers by terminal primes

For \(q\ne2\), \(\Lambda_d\ne0\) by \(j_d>0\).
For \(q=2\), this holds if some \(h_{r,d}>0\) or
if \(g_d>0\), since in the latter case
\(\log A_d\ge0\). For any such layer
[Matveev's theorem](https://www.mathnet.ru/eng/im314)
gives \(|\Lambda_d|\ge c_R(2H)^{-M_R}\).
For \(kb\ge K_R\log(2H)\) the error \(|g_d|\)
is less than half this lower bound. Positivity of
the resulting log abundance forces a nonempty
simple forest.

Each terminal has the form \(2^t\prod_{r\in R}r^{u_r}-1\).
There are \(O_R((\log(2X))^{s+1})\) candidates
through \(X\), by counting exponent vectors.
Each terminal \(P\) bounds the log abundance of
the path above it by \(2/(P-1)\).
Summing these bounds on dyadic blocks gives
\(O_R((\log(2X))^{s+1}/X)\) for terminals above \(X\).
Taking \(X=(2H)^{O_R(1)}\) with sufficiently large
exponent forces a terminal through \(X\) in each
counted layer. Since layers are disjoint, there are
\(O_R((\log(2H))^{s+1})\) of them.

If \(k\ge K_R\log(2H)\), this counts all repeated-source
layers and all positive squarefree binary layers. For
\(m>1\) the latter include \(2^{\omega(m)-1}-1\)
even nonempty subsets of the primes of \(m\).
Hence \(\omega(m)=O_R(\log\log(3H))\) in this range.

Otherwise count the squarefree \(d\) that are products
of odd numbers of the primes of \(m\) exceeding
\(K'_R\log(2H)\). The leading term of \(g_d\) is
\(-\log(1+q^{-k})\). The modified form
\(\Lambda_d+\log(1+q^{-k})\) is nonzero. Its
exponential has valuation \(-j_d-k\) at an odd
source \(q\). At a binary source its exponential
has an odd numerator divisible by \(2^k+1\) and
denominator a power of two. The extra rational base
has height \(O_R(k)\), so Matveev gives a lower
bound \(\exp(-O_R(k\log(2H)))\). The other terms
of \(g_d\) have absolute sum \(O(q^{-k\ell})\)
for \(\ell\) the least prime of \(d\). With
\(K'_R\) large enough this sum is less than half
the Matveev bound. Each layer therefore has a
distinct terminal through \(\exp(O_R(k\log(2H)))\).
Since \(k<K_R\log(2H)\), there are at most
polylogarithmically many such terminals. Counting
odd subsets gives \(O_R(\log\log(3H))\) large
primes of \(m\). The prime-counting bound for the
smaller primes proves the asserted bound on \(\omega(m)\).

### Consecutive pure layers of prime-power index

For a binary source, a layer with all \(h_{r,d}=0\)
and \(g_d<0\) has \(C_d=k\varphi(d)\).
Put \(x=2^{kb}\) and consider \(x\ge256\).
By the leading term and the geometric tail,
\[
 \log(1+1/x)-2/x^3\le\log A_d<\log(1+1/x).
\]
Every simple vertex exceeds \(x\) and the log
abundance exceeds \(99/(100x)\).
If \(kb\) is odd, the first possible odd Mersenne
exponent above \(kb\) is \(kb+2\). The log path
bounds sum to at most \(2/[3x(1-1/(2x))]\), which is
too small. If \(kb\) is even, sum over odd exponents
starting at \(kb+3\). Their log path bounds total
less than \(334/(1000x)\). This forces the terminal
\(P=2x-1\). Its own contribution is less than
\(502/(1000x)\), so it must have a parent with
successor less than \(8P\), since otherwise the
additional path contributes less than \(126/(1000x)\).
The successor is \(2P\), \(4P\), or \(6P\).
The second would make the parent composite modulo 3.
The third requires 3 either as a return or as a
simple vertex, while the layer has no return and
every vertex exceeds \(x\). Thus \(2P-1=4x-3\)
must also be prime.

In particular, for each fixed \(b\) there can be at
most one such pure layer, because both would use the
same terminal. Put \(B=kb\ge8\). Purity in a
negative layer requires \(B\) even,
\(B\not\equiv2\pmod3\) and
\(B\not\equiv1,4\pmod5\). In those forbidden
classes the Mersenne exponent \(B+1\) is divisible
by 3 or 5, or the parent \(2^{B+2}-3\) is
divisible by 11. The parent test uses
\(2^8\equiv3\pmod{11}\) and
\(B+2\equiv8\pmod{10}\) when \(B\equiv1\pmod5\).

Now let \(B=k\ell^v\) for an odd prime \(\ell\).
The prime-power layers with reduced exponents
\(B\) and \(\ell B\) cannot both be pure.
If \(k=1\), both exponents are odd. Otherwise
write \(k=2^t\) with \(t\ge1\).

- For odd \(t\) and \(\ell\ne3\), \(k\equiv2\pmod3\).
  Purity at \(B\) forces \(\ell\equiv2\pmod3\) and
  \(v\) odd. Then \(\ell B\equiv2\pmod3\).
- For odd \(t\) and \(\ell=3\), purity at \(B\)
  requires \(B\equiv2\) or \(3\pmod5\).
  Multiplication by 3 gives \(1\) or \(4\).
- For even \(t\) and \(\ell\ne5\), \(k\equiv1\)
  or \(4\pmod5\). Purity at \(B\) requires
  \(B\equiv2\) or \(3\pmod5\), so \(\ell\equiv2\)
  or \(3\pmod5\). Then \(\ell B\equiv1\) or \(4\).
- For even \(t\) and \(\ell=5\), \(k\equiv1\pmod3\).
  Purity at \(B\) requires \(v\) even, so
  \(\ell B\equiv2\pmod3\).

In addition, a negative layer with \(b=1\) and
\(k\ge8\) cannot be pure. For odd \(t\) it
fails modulo 3, and for even \(t\) it fails
modulo 5.

### Multiplicities and the number of divisors

For a repeated source, every prime-power layer
\(d=\ell^j\) is counted once \(k\ell^{j-1}\)
exceeds the threshold in the Matveev estimate.
For a binary source at least half the indices above
the threshold, up to rounding for each prime, are
charged by the consecutive-layer obstruction.
Only \(O_R(1+\log\log(3H))\) indices per prime can
lie below the threshold. The high-layer count and
the bound on \(\omega(m)\) prove the claimed bound
on \(\Omega(m)\) for both sources.

For either source there are \(O_R(\log(2H))\)
possible integers \(b\) below the threshold and at
most \(2^{\omega(m)}\) layers for each. The high
layers are already counted for repeated sources.
For binary sources the additional pure negative
layers use distinct \(b\mid m/\operatorname{rad}(m)\).
For any \(\ell\mid m\),
\[
 \tau(m)-\tau(m/\operatorname{rad}(m))
 \ge \frac{\tau(m)}{v_\ell(m)+1}.
\]
The bounds on \(\omega(m)\) and \(\Omega(m)\)
now give the asserted bound on \(\tau(m)\) for both
sources.

### Elementary bounds in terms of binary transfer multiplicity

For the binary exponent \(a=km\) put
\(J=\Omega(D_{2^a})\), counting prime factors with
multiplicity. There are at most \(J\) layers with
positive return, including direct factors. The
following bounds are uniform over repeated supports:
\[
 2^{\omega(m)-1}\le J+3\quad(m>1),\qquad
 \Omega(m)\le 2J+3\omega(m),\qquad
 \tau(m)\le4(J+2)^2.
\]

A positive layer with zero return has
\(C_d\ge k\varphi(d)+1\) and abundance at least
\(2/(1+2^{-k})\ge4/3\). There are at most two such
layers, since the total binary abundance is less
than 2. Among the squarefree divisors there are
\(2^{\omega(m)-1}-1\) nonempty even subsets of the
prime factors, giving that many positive layers.
This proves the first inequality.

For every \(\ell\mid m\), at most two prime-power
indices \(d=\ell^j\) have \(k\ell^{j-1}<8\).
Pairing consecutive indices above that threshold
forces at least one charge in each pair. The
number of indices for \(\ell\) is therefore at
most three plus twice the number of its charged
prime-power layers. Summing proves the second
inequality, and also gives \(v_\ell(m)\le2J+3\).

For a fixed reduced index \(b=d/\operatorname{rad}(d)\),
if some prime of \(m\) does not divide \(b\), exactly
half the divisor layers in the class are positive.
Toggle the exponent of that prime between zero and one.
At most \(2(J+2)\) layers lie in classes of this kind,
by the positive layer count. If \(m>1\), fix
\(\ell\mid m\). The \(\tau(m)/(v_\ell(m)+1)\)
divisors omitting \(\ell\) all lie in those classes.
Multiplication by \(v_\ell(m)+1\le2J+4\) gives the
third inequality. It is immediate for \(m=1\).

### Size of a repeated component at fixed external valuation

For a repeated origin \(q^e\), let \(O\) be the
product that its group supplies at the other
repeated bases. Its abundance is \(A=2^C O/q^H\).
Thus \(C\le 1+H\log_2 q\), and
\(2^{C-1}<q^H/O\). There are at most \(C\)
prime-power components in the group. With the
group abundance written in lowest terms, its
numerator \(N\) satisfies \(N<2q^H\). As in the
residual enumeration below, increasing components
\(x_i\) satisfy \(x_i\le CN\prod_{j<i}x_j\).
It follows that \(q^e\le(CN)^{2^{C-1}}\). Using
\(\log(2C)\le2H\log q\) gives
\[
 e<3H\frac{q^H}{O}.
\]
In particular, bounded external valuation at a
fixed base bounds its exponent effectively. If
\(H_q\) denotes this valuation at each repeated base,
multiplying these bounds and cancelling all
transfers between repeated origins gives
\[
 \prod_{q\in R}\frac{e_q}{H_q}<3^{|R|}D_{2^a}.
\]

The [Lean supplier-count inequality in PR 96332](https://github.com/lefttosolve2/open-math-agents/pull/96332)
also bounds the number \(N\) of terminals in this
group with positive return at \(q\). For each such
terminal write \(P+1=2^b q^h w\) with \(h>0\).
The cofactor \(w\) uses primes from \(R\setminus\{q\}\).
If \(M\) distinct cofactors occur, the Lean inequality
gives \(2N^3\le9MCe\), since the sums of \(b\) and
\(h\) are bounded by \(C\) and \(e\).
Also the sum of \(\log w\) over the distinct cofactors
is at most \(\log O\). For \(s>1\), at most
\(O_R((1+Y)^{s-1})\) cofactors have logarithm at most
\(Y\). Taking \(Y\) a sufficiently small constant
times \(M^{1/(s-1)}\) bounds \(M\) by
\(O_R((1+\log O)^{(s-1)/s})\). For \(s=1\), \(M\le1\).
Consequently
\[
 N=O_R\!\left((Ce)^{1/3}
                (1+\log O)^{(s-1)/(3s)}\right).
\]
This bound applies to terminals returning at \(q\).
Their other odd factors spend the whole-group budget \(O\).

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

### A reduction to exterior dyadic bands at bounded transfer

The [Lean theorem on exterior bands and seed divisors](https://github.com/lefttosolve2/open-math-agents/blob/baf842af626ca6414d80320bf4f0c9ae0b113175/reductions/Erdos1052.erdos_1052.R4.H1.R2.H2.R1.H2.R3.lean#L1652)
gives finiteness if both the number of odd divisors
of \(a\) and the number of exterior overlapping
bands are uniformly bounded. An exterior component
has base outside the binary seed. An overlapping
row is one where the half-successor has a common
factor with its complementary divisor in \(n\).

When \(D\) is bounded, the residual enumeration
gives only finitely many sets \(R\). The
[elementary binary divisor bound](#elementary-bounds-in-terms-of-binary-transfer-multiplicity)
already bounds the number of odd divisors of
\(a\) at bounded \(\Omega(D)\). There are also boundedly many residual rows,
and boundedly many binary-group simple rows with a
repeated odd factor in their successor, since each
such row spends at least one unit of the valuations
in \(D\). On any other binary-group simple row
all odd factors of the half-successor occur to
exponent one in \(n\), so overlap requires
\(4\mid p+1\). Consequently bounded-transfer finiteness
would follow from a uniform bound on the number of
dyadic bands occupied by exterior binary-group
simple primes \(p\) with \(4\mid p+1\) and no repeated
odd factor in \(p+1\).

The same Lean file proves a
[positive weight outside finitely many bands or order classes](https://github.com/lefttosolve2/open-math-agents/blob/baf842af626ca6414d80320bf4f0c9ae0b113175/reductions/Erdos1052.erdos_1052.R4.H1.R2.H2.R1.H2.R3.lean#L1560).
At bounded \(D\) one can cover the seed with its
at most \(\tau(\operatorname{odd}(a))\) order classes.
Add the bands of the residual rows and of the
binary-group rows whose successors contain a repeated odd
factor. The number of these labels is uniformly bounded.
For any fixed number of additional labels, the Lean result
then forces a positive total weight \(\sum 1/(p+1)\) outside
all the labels in sufficiently large solutions. Every vertex
contributing to this weight is an exterior binary-group
simple prime \(p\equiv3\pmod4\) whose successor is free of
repeated odd primes.

### Exact searches on the binary forest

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
