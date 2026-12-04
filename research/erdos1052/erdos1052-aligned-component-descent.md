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
