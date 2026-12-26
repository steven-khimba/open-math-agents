# Many branches on one path, or a large remainder in one row

Write X_p=p^ν_p(n), a=ν₂(n) for a unitary perfect n. All logs are
binary. Use the directed graph with suppliers p including 2, and
odd recipients q with payment P_pq=gcd(X_p+1,X_q)>1. Write
w_pq=log P_pq. The incoming product at q is X_q. A fork has two
distinct odd recipients. The path may pass through one of them.

**Draft theorem without a geometric input.** Fix C and positive
integers h,k. For log n≤Ca and all sufficiently large a there are
constants ε>0 and L, depending only on C,h,k, with the following
alternative. Start at 2 and take a simple directed path of length
at most L, each link of weight ≥εa. One can choose such a path so that

1. at some row on it (possibly 2), deleting any k odd recipients
   leaves total outgoing odd weight ≥εa, or
2. at least h distinct odd rows on this same path each have two
   odd payments of weight ≥εa.

There is no bound on numbers of suppliers, repeated powers, cycles
or the number of smaller branches. The second alternative permits
shared recipients. A path of length zero is allowed in the first.
The uniform assertion also holds if the size cap is replaced by any
fixed bounds on the number of odd rows of height log X_p ≥a/j
for each integer j≥1, with constants allowed to depend on those bounds.
In particular, bounded outdegree and bounded numbers of branching rows
along simple paths force many rows of comparable or larger height.

**Conditional radical version.** With the [SaturatedPaths](SaturatedPaths.md)
small-support input and rational abc, log rad(n)≤Ca suffices, and
each weight in the two tests and on the path can be replaced by
log q, ignoring multiplicity. Moreover in the second alternative
the h forks can have pairwise disjoint sets of three vertices, counting
the supplier and both recipients. The proof uses the earlier written
[InfiniteFlows list estimate (2)](InfiniteFlows.md), including in the
first version. No effective ε or L is obtained.

## Passing to positive edges

If the assertion fails, take counterexamples with a→∞, ε→0 and L→∞.
Order odd rows by decreasing height in the first version and by
decreasing log prime in the radical version. Pass to subsequences
fixing every rank's limiting normalised size, allowing infinity and
padding with zeros. In both versions the ranks of size at least any
positive constant are bounded. Fix all limiting normalised edge
weights between such ranks and 2, and all limiting full heights.
In the radical version abc gives log X_p=O_C(a) from
rad(X_p(X_p+1))≤rad(n), so every positive base rate has bounded
exponent.

Starting with 2, follow positive limiting edges in the chosen metric.
Every reachable row can be reached by a fixed simple path. On each
such row the remainder after its k largest recipients is o(a) in that
metric, or the first alternative holds. Every positive edge has a
fixed target rank after extraction, because its target size bounds
its weight in that metric. Thus the reachable graph has outdegree at
most k. All outputs except to its positive successors cost o(a) at
each fixed reachable row, initially in the chosen metric.

In the radical version this last conclusion holds also for the full
payment weights. Indeed take as S all remaining odd targets of the
row, a moving prime set of total log size o(a). Along the fixed path
from 2 every odd full power divides a bounded power of the preceding
successor since the odd exponents on the path are bounded. Apply
SaturatedPaths (2) starting at 2^a, including the path of length zero.
This bounds the total payment into S, with every multiplicity.

In the version with just the bounds on counts, there might appear to
be reachable vertices of infinite normalised height. Take all such
vertices U. There are finitely many by the count bound at j=1.
Outgoing weight from U costs O(a), since edges to finite-height
successors cost O(a), the other odd leakage is o(a), and the binary
payments cost at most a+1. If U is nonempty its abundance product
is strictly above one and equals outgoing product divided by incoming
product. The denominator is therefore at most 2^O(a), but the excess
above one is smaller than 2^(−Ca) for every fixed C, impossible.

## From infinitely many forks to one path

If infinitely many distinct reachable vertices are forks, form the
tree of all finite simple paths starting at 2 which end at a fork,
including all their prefixes. It is infinite and finitely branching.
An infinite ray exists by repeatedly taking a child of infinite
subtree size. It must visit infinitely many forks. After any putative
last fork the continuation would be unique, so no later prefix could
extend to a fork. In the radical version each vertex belongs to only
finitely many forks, since positive base rate implies bounded incoming
multiplicity. Thus an infinite subsequence of the ray's forks can be
chosen vertex-disjoint by greedy deletion. In either version some
fixed finite prefix would witness the second alternative for all
sufficiently large indices, a contradiction.

## Truncating the remaining rays

Only finitely many reachable forks remain. The positive graph splits
into finitely many singleton vertices, finite paths and disjoint
one-way infinite paths, with every non-path edge from a final vertex
to a first vertex (or from 2 to a first vertex). Indeed mark 2 and
all forks. From their finitely many successors trace the unique
continuations until a mark, a previous trace, a repeat on the current
trace, a dead end or infinity. Mark every meeting point and the start
of each trace. Split at the marks, taking marked vertices as singletons.
A repeated vertex opens a cycle at that mark. Only finitely many
traces and further cuts occur. This accounts for all reachable rows.

On each infinite path the limiting full heights tend to zero.
For the first version this follows immediately by the count bounds.
For the radical version the base rates tend to zero, and abc with
increment one at each fixed nonbranching position gives

    lim log X_p/a ≤ 2 lim (log p + log q)/a,

where q is the next vertex. The omitted radical at that row is o(a)
and the binary prime costs one bit.

Keep the finite part and truncate each infinite path at N vertices.
For fixed N the total weight I_out from 2 and the selection to omitted
odd rows satisfies

    limsup I_out/a ≤ sum of limiting full heights at the truncations.

Indeed only the last retained row on each ray has a positive outgoing
edge to the exterior. All nonpositive outputs on this fixed set cost
o(a). By abundance cancellation on the omitted set, its output to
selected odd rows costs at most I_out+1. For each internal list link
p→q the error logs of InfiniteFlows (2) are the other odd outputs of p
and other inputs to q. Inside the finite selection the sum of those
errors is o(a), as all positive non-path edges connect ends to starts.
Adding exterior payments increases this sum by at most 2 I_out+1.

The number of lists is bounded independently of N. Take a diagonal
subsequence with N increasing sufficiently slowly that total error
including I_out is o(a). In the first version the selected heights
have bounded counts at every fixed positive scale and the tops are
O(a), precisely the conditions used for InfiniteFlows (2). In the
radical version apply its radical extension. Both give a contradiction.

## Consequence for general paths

A partition into h general divisibility paths as in
[GeneralChainCover](GeneralChainCover.md) has at most h odd recipients
from 2 and at most h+1 at any odd supplier. Every odd fork uses at
least one path start, since all other odd rows already receive their
whole power from their path predecessor. Hence h+1 vertex-disjoint
forks are impossible. Taking both parameters h+1 in the radical
version recovers the path exclusion. The new proof also permits
arbitrarily many mergers and ignores small errors separately on
each reached row. It gives no contradiction to repeated branching
or a large remainder at some reached row.

## Starting at any one large seed, with no restriction on the other seeds

With the extra geometric argument of [FiniteAbsorption](FiniteAbsorption.md)
the following is stronger in a different direction. Fix δ>0, τ>0,
h,k and C. Under log rad(n)≤Ca take **any** seed q receiving
w_2q≥δa. The path can start at q, and all its rows including q can
be required to pay at most τa to 2. Either some row on it has odd
radical remainder ≥εa after any k deletions, or it has h vertex-disjoint
forks in the radical metric. The path links again have log target
base ≥εa and the length is bounded in terms of the fixed parameters.
Only the path rows have the small binary cost requirement. This applies
even if all remaining payments from 2 are spread over tiny primes.

Indeed assume failure and extract limits as before. The first prime
has positive base rate by SaturatedPaths (2) at depth zero with
S={q} if it did not. It has t_q≤2 since primes 7 modulo 8 cannot
divide 2^a+1. Follow reachable rows from q, stopping upon reaching
positive limiting binary cost. Every nonstopping row has at most k
visible odd targets and o(a) remaining output, by the first
alternative and SaturatedPaths along the path from 2. Each finite
path under consideration eventually has all nonstopping rows
of cost ≤τa. The reachable graph is infinite by FiniteAbsorption,
since otherwise all reachable nonstopping output stays in that
finite set up to o(a). Thus there is an infinite simple ray of
nonstopping rows by finite branching. If it has only finitely many
forks, eventually each vertex sends its entire limiting full height
to the next. Full heights are then nondecreasing along that tail,
whereas abc and the vanishing base rates force them to tend to zero.
Hence infinitely many disjoint forks can be selected as above.

In fact the total full payment rate to successors other than the
next ray vertex over the first N nonstopping rows is at least the
initial full height rate minus the height rate at row N+1, by
telescoping the inequalities between each through-payment and
the next row's height. For an infinite simple ray the latter height
tends to zero by abc and bounded outdegree, since each positive-rate
target has finite indegree and only finitely many targets have base
rate above any fixed cutoff. This bounds weight, without guaranteeing
that transfers never rejoin the path.

## Removing the cap by changing the scale

Put M=max_p log X_p. For every fixed C,h,k, under log n≤CM,
the first dichotomy holds with εM in place of εa and starting
at either 2 or a row of height M. This includes M/a unbounded.
A single choice of a maximal row, fixed before looking for the
path, suffices. No geometric hypothesis is used.

For a contradiction fix the limiting ratio a/M. If positive, use
the first version with a new fixed size constant. If zero, start at
the chosen maximal row. Order rows by full height at scale M and
follow positive limiting odd payments. Exactly as before, failure
of the first alternative gives finite outdegree and full coverage
up to o(M) per fixed row. Every binary payment is o(M) now.

A finite reachable set is impossible. Its outgoing product including
binary payments has log o(M). The incoming product is smaller, so
the abundance exceeds one by at least 2^(−o(M)). But every row
in this fixed set has height at least δM for some δ>0, a contradiction.
On an infinite simple ray a final stretch with no fork would have
nondecreasing limiting heights, impossible by summability. This proves
the second alternative. The proof in this regime requires only the
elementary abundance gap and finite branching.

Moreover in the M/a→∞ case each reachable positive edge belongs
to a directed cycle of positive edges. For any reachable vertex,
the total positive incoming weight within the reachable graph is
at most its height rate, while its entire height rate goes out.
These rates sum to at most C, so summing proves equality everywhere.
The set reachable from the endpoint of any edge consequently has
zero incoming weight from its complement and must contain its
starting vertex. Thus in this regime all the displayed forks in the
limiting graph occur on cycles, with the two edges possibly using
different cycles.

[Finite decomposition checks](check_repeated_forks.py) considered
every loopless odd graph on four vertices and every set of binary
entrances. They checked the list partition, uniqueness of links,
endpoint property and cycle cuts for [65,536 graphs](repeated_forks.log).
These checks do not certify the limiting or arithmetic arguments.
