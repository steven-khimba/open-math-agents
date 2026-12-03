# Sharing the first omitted parent in the \(3^{11}\) Fermat search

The [prescribed-leaf audit](leaf-prefix-neutral.md) closes 449
of the 503 first-six prefixes after the unique charged terminal
is deleted. The shared-parent replay closes 35 of its 54
remaining prefixes in 7,735,328 nodes on the closed cases.
A further matching replay closes \((23,31,53,127)\),
\((23,31,47,6143)\), and \((23,31,383,6143)\),
bringing the union to 487 exclusions before the event replay below.
[Shared-parent output](leaf-prefix-shared-parent.out) ·
[Single matching replay](leaf-prefix-matching-parent-single.out) ·
[Matching ledger](leaf-prefix-matching-parent.out)

## Bounding the omitted gain

Take a chronological cut with next label at least \(L\ge128\).
Every open label \(r\) is at least 11 because the only smaller
available label, 5, has its supplier 19 already present. If
the first omitted parent \(p\) of an open label is below
\(16L\), it cannot also use any new child \(s\ge L\), since
then \(p\ge2rs-1\ge22L-1>16L\). Thus every ordinary child of
such a parent is among the open labels.

Enumerate the possible small parents as \(2^b3^jD-1\), where
\(D\) is a product of distinct open labels, and \(j\) uses
only charge that is unreserved by later prescribed leaves.
For each fixed pair \((D,j)\), retain its least eligible
parent at or above \(L\) if it is below \(16L\). Rejection
uses only prohibited labels and certified compositeness.
For parents at or above \(16L\), bound the path from an
open \(r\) by using the smallest screened member of the
progression \(-1\bmod 2r\) at or above \(16L\). Those bounds
allow all further vertices above the first parent.

If a parent \(p\) consumes \(k\) open labels, the gain from
its upward path is at most \((p+1)/(p-1)\). Allocate a
factor \(1+2/[k(p-1)]\) to each of its \(k\) open children.
Their product is at least the path cap by Bernoulli's
inequality. For each open label maximize its factor over
the possible first parents. Multiply the resulting bounds
by the existing bounds for prescribed leaves and later
leaves. A path counted more than once can only increase
the upper bound.

In the matching replay, for states with at most seven open
labels and no unreserved charge, also take the maximum gain
bound over disjoint subsets of open labels that can share a
small parent. For each subset use its least eligible parent.
An unmatched label may use its large-parent bound. Using a
large-parent bound even at a label without any later supplier
enlarges the bound. The matching estimate accounts for one
actual first parent only once when it uses several open labels.

## Bounding the next vertex

Let \(g\) be the gain so far and \(T\) the lower endpoint of the target
window, measured in the same normalization. For a continuation of
gain \(G\ge T\) with next vertex \(p\), cover the remaining forest by
paths from the \(s\) open roots, at most \(j\) future charged leaves,
and the future neutral Mersenne leaves. Every such path begins at or
above \(p\). Its logarithmic gain is at most \(2/(p-1)\). For the neutral
leaves, summing the geometric upper bound over all possible exponents
gives at most \(4/(p-1)\) in total. Consequently,
\[
  1-g/T\le 1-g/G\le\log(G/g)\le 2(s+j+2)/(p-1).
\]
An upper enclosure for \(g<T\) therefore gives a finite upper bound
for the next vertex. The next unseen prescribed leaf gives a second
upper bound. When the bound is within the current range, the replay
enumerates the range through that bound and ends the search for later
next vertices. The event ledger counts only completed exclusions.
It closes five more prefixes and leaves eleven before partitioning.
[Event replay output](leaf-prefix-events.out)

## Partitioning a capped prefix

For \((23,31,127,191)\), the event checker counts 1,679 calls at depth
eleven when all subtrees at that depth are disabled. The ordinal of
each such call modulo eight assigns it to a shard. Earlier decisions
are identical across shards, and every subtree is covered exactly
once in their union. The prefix is excluded only if all eight searches
terminate with exclusions. All eight did so in 31,780,771 nodes, taking
the union to 493 of 503 exclusions. A second depth-eleven partition for
\((23,31,127,6143)\) closes its eight shards in 17,828,306 nodes, taking
the union to 494 exclusions. A depth-fifteen partition for
\((31,47,127,191)\) closes its twelve shards in 52,759,510 nodes, taking
the union to 495 of 503. The audit can replay every shard when passed
the same event executable.
[First shard output](leaf-prefix-event-shards.out) ·
[Second shard output](leaf-prefix-event-shards-6143.out) ·
[Third shard output](leaf-prefix-event-shards-31-47-127-191.out) ·
[Shard audit](leaf-prefix-event-shard-audit.py)

## Lower cutoff from mandatory leaves

The continuation must include every remaining prescribed leaf. Multiply
the lower enclosure for the gain so far by their individual gains,
rounding each product down. Call the resulting lower bound \(g_*\).
If \(g_*\ge2\), the branch cannot enter the target window below 2. For
any additional vertex of label \(p\), the continuation must have gain
at least \(g_*(1+1/p)\), so \(p\ge g_* /(2-g_*)\) is necessary. A next
vertex that is itself a prescribed leaf has already contributed to
\(g_*\). Cap this lower cutoff at the next prescribed leaf to keep
that possibility. The patch can be applied directly to the event source.
[Mandatory-leaf patch](leaf-prefix-mandatory.patch)

## Matching first parents with unreserved charge

For at most seven open roots, the experimental matching patch also
tracks charge in the matching recurrence. For each subset of roots
and each unreserved charge cost, retain its least eligible common
parent below \(16L\). Those parent choices consume disjoint subsets
and their costs add. The singleton fallback, which starts at or above
\(16L\), is allowed to cost zero. At an empty subset, allocate the
remaining charge to optional later leaves using the existing tail
table. Charge on other vertices is unrestricted by this recurrence,
so it upper bounds every actual gain. The maximum over partitions
can therefore be used as an extra pruning test.
[Matching patch](leaf-prefix-budget-matching.patch)

## Reproduction

Run from this directory. The patches preserve the independently
verified prescribed replay and change only the omitted-parent
bound.

~~~sh
cp leaf-prefix-neutral-check.cpp shared.cpp
patch shared.cpp < leaf-prefix-shared-parent.patch
c++ -O3 -std=c++20 shared.cpp -lgmpxx -lgmp -o shared
cp shared.cpp matching.cpp
patch matching.cpp < leaf-prefix-matching-parent.patch
c++ -O3 -std=c++20 matching.cpp -lgmpxx -lgmp -o matching
cp matching.cpp events.cpp
patch events.cpp < leaf-prefix-events.patch
c++ -O3 -std=c++20 events.cpp -lgmpxx -lgmp -o events
python3 leaf-prefix-shared-parent-audit.py --checker ./shared --matching-checker ./matching \
  --matching-ledger leaf-prefix-matching-parent.out --event-checker ./events \
  --event-ledger leaf-prefix-events.out
python3 leaf-prefix-event-shard-audit.py leaf-prefix-event-shards.out --checker ./events
python3 leaf-prefix-event-shard-audit.py leaf-prefix-event-shards-6143.out \
  --prefix 23 31 127 6143 --checker ./events
python3 leaf-prefix-event-shard-audit.py leaf-prefix-event-shards-31-47-127-191.out \
  --prefix 31 47 127 191 --checker ./events
~~~

The audit verifies the disjoint union of exclusions and leaves
untested and capped prefixes unresolved. Omitting
the executable arguments checks the saved ledger and its baseline.
