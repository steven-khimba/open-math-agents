# Aligned descent through whole odd components

Let $N$ be unitary perfect, $a=v_2(N)=km$ with $k$ a power
of two and $m$ odd. Form the graph on full odd prime-power
rows. Draw an edge from a row $x$ to the row based at $q$
when $q\mid x+1$. Its weak components are obtained by
ignoring the direction of these edges. For a component
$C$ write $P_C$ for its product of rows and
$S_C=\gcd(P_C,2^a+1)$ for its part of the binary seed.
The $S_C$ are pairwise coprime and multiply to $2^a+1$.
Every $S_C>1$: otherwise all odd factors of successors
cancel internally, making the component abundance
$2^{\sum_{x\in C}v_2(x+1)}\ge2$, impossible for a
subset of the odd rows of $N$.

## Exact criterion

For $l\mid m$, an odd unitary divisor $M$ of $N$ gives
a unitary perfect number $2^{kl}M$ if and only if its
rows form a union of components and the product of their
seed parts is $2^{kl}+1$. For a given $l$ such an $M$
is unique if it exists.

For necessity, put $t=kl$. Since $a/t$ is odd, $2^t+1$
divides $2^a+1$. A retained row can pay no removed base,
since otherwise that base divides the successor product
of $2^tM$ but does not divide $2^tM$. At each retained
base, the incoming odd balance for $N$ contains the
balance for $2^tM$, together with any excess binary
valuation and contributions from removed rows. Since the
full primary is unchanged, neither kind of excess can
occur. Thus no edge crosses the cut in either direction
and the seed parts on the retained side multiply to
$2^t+1$. No seed part is 1, so that product determines the
selected components uniquely.

For sufficiency, both odd valuation balances agree on the
retained bases. Hence the abundance of $2^tM$ is an
integral power of two greater than 1. Its odd abundance
is less than 2 as a subset of the original odd rows, and
its binary factor is at most $3/2$. So its abundance is
less than 3, and therefore equals 2. This applies the
[block descent of V-sion-V](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=1231211)
to unions of whole components. Split receivers inside a
retained or removed component are permitted.

## Computing the smallest aligned exponent

For each odd component $C$ let $I_C$ be the set of indices
$d\mid m$ for which its seed part shares a prime with the
cyclotomic layer $\Phi_{2d}(2^k)$. The criterion becomes
$$
 \text{for every }C,\quad I_C\subseteq\{d:d\mid l\}
 \quad\text{or}\quad I_C\cap\{d:d\mid l\}=\varnothing.
$$
This includes imprimitive coincidences: if one prime
occurs in layers on both sides, its component meets
both sides. The equivalence follows because the products
of layer factors on the two sides are $2^{kl}+1$ and
$(2^a+1)/(2^{kl}+1)$ respectively.

Starting from any requested divisor $l_0$, take the least
common multiple of $l_0$ and all indices in every component
meeting a layer that divides $l_0$. Repeat with the new
divisor until it stops. Each strict step increases the
divisor and the result is the smallest admissible
multiple of $l_0$ dividing $m$: every admissible multiple
must include all the added indices. In particular starting
from 1 finds the least aligned exponent obtainable from
$N$. Intersecting two retained unions corresponds to the
greatest common divisor of their indices, since the
intersection of their divisor ideals is the ideal of that
greatest common divisor.

For the least hypothetical new unitary perfect number,
each proper admissible divisor must lead to one of the
five known examples, whose binary exponents are
$1,2,1,6,18$. All five have dyadic part 1 or 2 in the binary exponent.
Consequently, for $k\ge4$ every proper divisor cut must be crossed by an odd component, and the
iteration from 1 must reach $m$. In particular if $m>1$
some odd component containing seed input from the initial
Fermat layer also contains input from another layer.
Having split receivers separately within the layers cannot
meet this requirement.

If each odd component meets just one cyclotomic index, every
divisor cut is admissible. For the least new example at
$k=1$ this would force $m$ to be 1 or prime, since 1 is the
only known odd binary exponent. At $k=2$, each proper
divisor of $m$ would have to belong to $\{1,3,9\}$,
so $m$ would be 1, prime, 9 or 27. For $k\ge4$ this
separation forces $m=1$.

A crossed cut has a concrete witness. Either a seed
prime occurs on both sides of the layer cut, or seed
primes from the two sides have directed paths to the same
odd row. Indeed every vertex is reachable from a seed
prime, since an unreachable set would have no external
odd input and would have abundance an integral power of
two at least 2. If the reachable sets from the two sets
of seed primes were disjoint, every edge would stay
within one set, so no odd component would cross. Choose
the common endpoint to minimise the total path length.
When neither path is empty, the two immediate odd
suppliers are distinct, since a common predecessor would
give a smaller total length. When a path is empty, that
endpoint is itself a seed prime which also receives an
odd payment from the other side. This identifies the
shared payments that mix seed layers, without requiring
a bound on paths or branching.

## Exact checks on the known examples

The odd component seed parts are $3$ for 6, $5$ for 60,
$3$ for 90, $5,13$ for 87360 and $13,20165$ for Wall's
number. The criterion recovers $87360\to60$ by retaining
the component with seed part $5$. In Wall's number the
part $20165=5\cdot37\cdot109$ crosses the cut for $t=2$,
and it also crosses the cut for $t=6$, whose seed is
$65$. Consequently Wall's number admits no proper
aligned descent. These checks use exact prime-power
products and successor divisibility.

## Descents with unaligned seeds

Write $S_a=2^a+1$. Suppose $2^bM$, with $0<b<a$, is
formed from $N$ by retaining full odd rows, and write $R$
for the removed rows. Let $S_R$ and $S_M$ be the parts
of $S_a$ on the removed and retained bases. A necessary
and sufficient condition for $2^bM$ to be unitary perfect
is that no retained odd row pays a removed base and
$$
 S_b=S_M\,D_{R\to M},
$$
where $D_{R\to M}$ is the odd product paid into retained
bases from removed rows. Indeed the condition is precisely
the equality of odd valuations after removal. As before,
the new abundance must then be an integral power of two
between 1 and 3. Necessity follows by comparing the
odd valuations at each retained base and its absence at
each removed base.

For any such descent, the sum of removed dyadic costs is
$a-b$ by the binary valuation balance. The removed
abundance is
$$
 A_R=\frac{1+2^{-b}}{1+2^{-a}},
$$
so each removed row strictly exceeds $2^b$. Since
$S_M\mid\gcd(S_a,S_b)$, every seed prime absent from
$S_b$ must be a removed base.

### Small drops at a power-of-two exponent

If $a$ is a power of two, $S_a$ and every $S_b$ with
$0<b<a$ are coprime. This follows from
$\gcd(2^a+1,2^b+1)=1$ when $a$ and $b$ have different
dyadic parts. Consequently all seed bases are removed.
If the removed graph is acyclic, one removed row has
no incoming removed edge. Since it also has no incoming
retained edge, it is the full seed primary of its base.
In particular every acyclic descent obeys
$$
 2^b < \max_{p\mid S_a}p^{v_p(S_a)}.
$$

Suppose now that $a\ge4$ is a power of two and $S_a$ is
composite. It has at least two distinct prime factors:
an odd proper prime power $p^e=2^a+1$ with $e$ odd gives
an odd geometric factor greater than 1 in $p^e-1$;
if $e$ is even then $p^{e/2}-1$ and $p^{e/2}+1$ are
powers of two differing by 2, yielding only $2^a+1=9$.
Every seed prime is $1\pmod{4a}$, so each full seed
part is at most $S_a/(4a+1)$. If $a-b\le\log_2(4a)$,
this is strictly less than $2^b$. Therefore each seed
row needs another supplier among the removed rows and
is genuinely split in $N$. Every nonseed removed row
also has an incoming removed edge, since it receives
neither binary nor retained supply. In particular the
removed graph has a directed cycle, and every removed
row is reachable from a cycle in that graph. A single
nonsplit seed prime rules out all descents in this
range, regardless of split payments elsewhere.

A drop of one at a power of two $a\ge2$ removes only one
cost-one row. The row receives solely from the binary
seed, so this is precisely the nonsplit prime Fermat
descent. A drop of two from a prime seed $p=S_a$ at
$a\ge8$ is impossible. The row at $p$ has cost one
since $p\equiv1\pmod4$, and both removed rows are
therefore of cost one. Write them as $x=p^e$ and $y$.
The abundance identity is
$$
 p(x+y+1)=3xy.
$$
If $e=1$, this forces $y=(p+1)/2=2^{a-1}+1$. This is
composite since $a-1$ is odd and greater than 1, and
the preceding prime-power argument excludes a proper
prime power since $a-1\ne3$. If $e\ge2$, the equation
gives $y=p(x+1)/(3x-p)<p$. But the removed row $y$ is
the only row that can pay the missing $p^{e-1}$, so
$y+1\ge2p^{e-1}\ge2p$, a contradiction.

Across all smaller exponents and retained subsets of the
five known examples, the descents are $60\to6$,
$87360\to60$, $87360\to6$, and Wall's number to $6$.
The last is possible even though Wall's number has no
proper aligned descent. It retains only the odd row 3,
whose original supplier is the removed row 11. The
outgoing factor 3 replaces the entire seed on the
retained side.

## Deterministic descent at a specified exponent

For arbitrary $b<a$, a kept set is uniquely determined
if it exists. First require that every prime of $S_b$
is an odd base of $N$. Start with those full rows of
$N$ and follow every odd successor edge, taking the
entire directed reachability set $K_b$. Then $2^bM$
is a descent precisely when the rows in $K_b$ with the
new seed satisfy the odd valuation balance. No search
over choices of rows is needed.

Indeed a putative descent must include the seed bases
and be closed under all outgoing edges. Conversely,
every odd row of a unitary perfect number is reachable
from its own seed: otherwise its unreachable rows have
no incoming odd payment from outside that set, and
their abundance is a positive dyadic power multiplied
by their odd output to the rest. It is then at least 2,
which is impossible for a subset of the odd rows.
Apply this to $2^bM$ to conclude that its kept set is
exactly $K_b$. Testing that set by the odd valuations
suffices by the preceding abundance argument. The
condition on the seed's prime support can also be
tested without factoring $S_b$, by repeatedly taking
its greatest common divisor with the product of the
original odd rows and dividing out the common factor.

There is also a small exact set of possible exponents
to test. Except for $b=3$, $2^b+1$ has a prime of
base-2 order $2b$ by
[Bang--Zsigmondy](https://zenodo.org/records/2131326)
applied to $2^{2b}-1$. The cases $b=1$ and $b=2$ can also be read directly from the seeds
3 and 5, which have orders 2 and 4. Thus it suffices to
test $b=3$ and the half-orders of 2 at original odd
bases with even order, keeping only $1\le b<a$.
This gives at most one extra candidate beyond the
number of odd bases; it does not depend on enumerating
every integer below $a$. Odd valuation checks still
apply even when a primitive seed prime is present.

The reachability rule also restricts intersections of
two distinct descents. Let $B,C$ be their odd row sets
and $W=B\cap C$, and denote their seeds by $S_b,S_c$.
At a prime $q$ of $W$, let $h_q$ be the original seed
valuation plus the incoming valuation from rows outside
$B\cup C$. The total odd input needed by $W$ at $q$
after its internal payments is
$$
 v_q(S_b)+v_q(S_c)-h_q,
 \qquad 0\le h_q\le\min(v_q(S_b),v_q(S_c)).
$$
To check the formula, the seed of the $B$ descent
replaces exactly $h_q$ and the payments from
$C\setminus B$. The seed of the $C$ descent replaces
exactly $h_q$ and the payments from $B\setminus C$.
In particular, if the two seeds are coprime, $h_q=0$
on $W$ and a shared row cannot receive payments from
both exclusive parts. In all cases a nonempty
intersection must contain an odd row based at a prime
from at least one of the two new seeds. Otherwise the
formula gives no external input anywhere in $W$, which
is impossible by the abundance bound.

The [exact descent replay](erdos1052-aligned-component-descent.py)
checks the reachability rule and its order-based candidate
list against exhaustive subset enumeration on all five
known examples.
