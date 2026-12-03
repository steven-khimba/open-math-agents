# A bounded six-leaf frontier for the pure 3^13 Fermat packet

Put R=19683/16384. The five-leaf result excludes gain in
[R−2^(-56),R) for supports with no fixed-core primes and
charge at most eight through 1,120,000,000,000,000,000.
The same numerical setting with six leaves has a
certified obstruction to any universal dyadic gap
[R−2^(-K),R) with K≤61. The bit-80 replay in the last
section excludes actual six-leaf pure Fermat witnesses
at t≥40 and bounds the seventh leaf by 2^85.

The replay below builds a complete finite frontier for
six-leaf supports in [R−2^(-58),R). It does not impose
the divisibility of individual terminal roots by the
Fermat seed. It therefore supplies a checkpoint for a
narrower target or for additional seed constraints.
[Five-leaf proof and terminal charge cutoff](fermat-e13-five-leaves.md)

## Restricting the six leaves

Deleting an upward path from a leaf p loses at most
4/(p−1) in gain, since the total gain is below 2.
Removing paths from several leaves costs at most the
sum of the individual bounds. The retained forest is
downward closed and its charge bound persists.

For an exact-six support with gain in the bit-58
interval, deleting its largest leaf would put a
five-leaf support in the earlier bit-56 gap if that
largest leaf exceeded 2^59. Deleting the two largest
leaves would reach the four-leaf bit-50 gap if the
fifth leaf exceeded 2^54. Deleting the largest three
would reach the three-leaf bit-36 gap if the fourth
exceeded 2^40. Deleting the largest four and using
the scalar two-leaf upper bound forces the third
leaf below 880. The envelope replay checks all
four cost inequalities exactly.

There are 66 possible leaf primes of the form
2^b3^j−1 under these bounds and outside the fixed
core. Scalar path caps and the leaf charge cap give
16013 candidate tuples. For each leaf, record its
initial unary path until a stopping threshold or
depth four. Before any mixed parent a different
leaf is required in the other child subtree, so the
least of the other leaves lower-bounds the sibling.
A stop option bounds the rest by the telescoping
path cap. Each continue option accounts for the
exact charge of the recorded prime. The recorded
unary portions are disjoint across leaves. Their
gain-cap product is maximized by a charge-indexed
dynamic program with total at most eight. It leaves
14230 candidate tuples, all containing leaf 11.

## The exact low frontier

A connected prefix component is the unique downward
closure of its open prime. Two such closures
intersect if and only if their leaf sets intersect.
If they share a vertex, the unique downward closure
of that vertex supplies a common descendant leaf.
So the join stores leaf masks and never materializes
full vertex-set unions or triple records.

Through cutoff 4000 there are 100 rooted closures and
4035 pair records. For up to four open primes, use a
two-part sorted interval join. For five open primes,
partition the prescribed processed leaf set into
five blocks. The blocks are singleton leaves, with
at most one two-leaf block. Join a singleton
component record with two pairs of component records.
For six open primes, all blocks are singleton leaves
and the join uses three pairs. Because the blocks
partition the leaf set, disjointness is automatic
for these higher-width joins.

In the gain interval for a prefix, a pending leaf
has its full telescoping path cap. For each open
prime p, a mixed supplier is at least 22p−1 since
every ordinary prime outside the core is at least
11. To sharpen the suffix cap, enumerate possible
unary suppliers 2^b3^j p−1 below that mixed floor
and above 4000, allowing only the available charge
after reserving the pending leaves' charges.
Compositeness tests eliminate impossible first
parents. A supplier beyond the charge cutoff is
also allowed. This leaves 30943 checkpoints with
284040 pending-leaf alternatives. By the number
of open slots their counts are 1 at width two,
324 at width three, 4889 at width four, 14877 at
width five, and 10852 at width six. The join emits
the checkpoints from a disk-backed temporary stream.

From this directory the exact enumeration is

    python3 check_fermat_e13_six_envelope.py 58 4 1120000000000000000 > /tmp/fermat-e13-six-envelope.out
    python3 check_fermat_e13_six_frontier.py 4000 58 /tmp/fermat-e13-six-envelope.out > /tmp/fermat-e13-six-frontier.out

The generated frontier has SHA-256
268018dc57a71751477c0576fa1a4182a710b9faadf3230d7c8c6dde61417e1b.
It is compatible with the earlier GMP continuation
reader. Every pending leaf is below the continuation
cutoff 1,120,000,000,000,000,000, as required by that
reader.

## Exact numerical obstruction

One surviving downward-closed support has 31 ordinary
vertices, eight units of charge, and leaves
{11,31,47,8191,131071,524287}. Its open primes are

    6459622424503
    8796067856383
    13240795332607
    8584985682378751
    18012199486226431
    364788687020949497

Its exact rational deficit lies strictly between
2^(-62) and 2^(-61). The standalone obstruction
replay checks its forced shifts, distinct supplies,
fixed-core separation, total charge, and complete
p−1 primality certificates. Thus the bit-58
numerical continuation cannot close even if the
cutoff is extended. A universal gap would need
K≥62, or a stronger condition on the support than
the numerical relaxation used here.

    python3 check_fermat_e13_six_bit61_obstruction.py

The initial bit-58 continuation was stopped after
detecting actual finite supports inside the target.
The completed bit-80 replay is recorded below.
[Obstruction certificate](fermat-e13-six-bit61-obstruction.json)

## The certified obstruction under an actual Fermat seed

The obstruction itself cannot extend to a pure Fermat
witness of height t≥67 with exactly six leaves. Let A
be its gain and d=R−A. The first new prime x must satisfy
A(1+1/x)<R, so x>A/d. Let L=R−2^(-70). The exact
Fermat gain is above L. Six active paths give the
usual upper bound x≤1+24/(L−A). Exact arithmetic
gives the interval

    5378867930774927763 ≤ x ≤ 107865097562120253986.

The terminal charge is above this interval since
a terminal root is at least 2^(t+2)+1. The support
has already spent eight charges, so every supplier
within the interval is neutral. It also cannot use
a newly inserted ordinary sibling below the interval.
A new sibling in the interval would make a mixed
supplier exceed the upper endpoint, by the checked
bound 2p·5378867930774927763−1 for each held prime p.

There are only 25 possible factors of the form
2^b times an open-prime subproduct, minus 1, in this
interval. The replay rejects 24 by compositeness
witnesses. The only remaining candidate can supply
only the slot 8584985682378751. Its path cap, together
with caps beginning above the interval for the other
five slots, gives a total gain below L. This excludes
completion of this particular arithmetic obstruction.
It does not close the other exact-six frontiers.

## Projecting a large sixth leaf onto the five-leaf replay

A bit-80 exact-six support with sixth leaf exceeding 2^54
can be reduced to the complete bit-52 five-leaf frontier
at cutoff 2^54. Delete the sixth leaf's whole upward path.
The gain loss is at most 4/(p_6−1), and the combined
deficit is at most 2^(-80)+4/2^54<2^(-52).
This deletion keeps the eight-charge bound through the
cutoff and keeps every ordinary vertex through 2^54,
because every removed vertex is at least the sixth leaf.
The retained support has exactly five leaves.

The complete earlier five-leaf checkpoint replay, when
continued at bit52 to 2^54, leaves 15 endpoints. Require
the first five leaves to agree with one of those
endpoints, then intersect its possible pending sixth
leaves with the six-leaf envelope. All 15 projected
checkpoints have the same possible sixth leaf
108086391056891903. Four have sufficient unspent charge
to add it. The exact continuation at bit80 through
1,120,000,000,000,000,000 visits 15 states in total and
closes every checkpoint. Thus an exact-six pure Fermat
witness at t≥40 satisfies p_6≤2^54.

This projection uses the five-leaf envelope and streamed
join at bit52 described in the five-leaf proof. With its
frontier regenerated, these commands verify the cut.

    /tmp/fermat-e13-five-continue /tmp/fermat-e13-five-frontier.out 18014398509481984 52 0 86113 > /tmp/fermat-e13-five-projection.log
    python3 check_fermat_e13_six_projection.py /tmp/fermat-e13-five-projection.log /tmp/fermat-e13-six-envelope.out > /tmp/fermat-e13-six-projection.out
    python3 check_fermat_e13_four_continue.py /tmp/fermat-e13-six-projection.out 1120000000000000000 80

The first command deliberately retains the 15 five-leaf
endpoints. Its result has a wider numerical interval
than the targeted exact-six continuation.
[Five-leaf projection data](fermat-e13-five-projection-2p54.out),
[exact-six projection replay](fermat-e13-six-projection-replay.out)

## The narrower grouped continuation

For the bit-80 search, one ordinary continuation prefix
is shared between all its pending-leaf alternatives.
An ordinary insertion sends forward precisely the
alternatives whose next pending leaf is later in prime
order, together with the gain and charge tests. An
insertion of a pending leaf sends forward the alternatives
beginning with that leaf, with the leaf then removed
from their pending lists. This keeps the complete
choice tree without repeating its common prefixes.

At current gain A, a next prime x must satisfy
A(1+1/x)<R, giving the strict lower bound x>A/(R−A).
If Q is a pending-leaf gain cap and k slots are open,
the upper bound when AQ<L is

    x ≤ 1 + 2kR/(L−AQ),

where L=R−2^(-80). The coefficient uses the full
gain below R. The bounded-memory GMP replay tests
both inequalities exactly. Where there are no pending
leaves and an unseen sibling cannot enter the
first-supplier interval, a subset-mask dynamic
program also bounds the contribution from current
open slots. It charges one path cap per chosen
supplier, even when that supplier consumes several
slots, and allows disjoint supplier masks only.
Every omitted-cutoff alternative is kept as an
endpoint for the seed-aware test.

For remaining endpoints, the seed-aware replay
searches the exact first-supplier band using arbitrary
integers. Once a sufficient terminal floor is known,
the remaining charge through that band is the charge
left from the eight-charge budget. If all mixed
suppliers with unseen siblings exceed the band's
upper endpoint, every first supplier inside the band
has an open-slot subset as its ordinary part. The
same disjoint-mask cap bounds their complete suffixes.
Further recursion is taken only if that cap leaves
a possible completion. For each endpoint, the
postprocessor reports the largest terminal floor
required by this argument.

## Complete bit-80 replay and the seventh leaf

The five continuation ranges together cover every row of
the 30943-row checkpoint. Rows 0 through 999 allow the full
leaf cap 2^59. All later rows use the proved projection
cap 2^54. Every range uses exact bit-80 comparisons and
the initial search cutoff 1,120,000,000,000,000,000.

| Row interval | States | Endpoints |
|:--|--:|--:|
| [0,1000) | 7369659 | 10 |
| [1000,5214) | 5564246 | 9 |
| [5214,20000) | 9341584 | 4 |
| [20000,21000) | 363613 | 0 |
| [21000,30943) | 851571 | 0 |

All 23 endpoints close under the exact seed-band postprocessor
in 29 states. The largest required charge floor is

    H = 64546654221975470758.

A pure Fermat packet has at least one charged terminal because
its seed is 2 modulo 3. Every terminal r is 1 modulo 2^(t+2),
so at t≥64 a charged terminal is above H. For 40≤t≤63, the
modular replay checks this entire residue class through H
for charged terminals. A divisor of r below 98 rules out
primality, and a fixed-core divisor of r+1 rules out its
ordinary supply. Every remaining residue candidate fails
2^(2^t)≡−1 modulo r. Thus at every t≥40 the original packet
has at most eight units of charge through H. Any retained
downward-closed support also has at most eight units through H.

These runs exclude the interval [R−2^(-80),R) for arbitrary
ordinary supports with at most six leaves, fixed-core
exclusions, and the eight-charge bound through H. A pure
Fermat packet at t≥40 is in that interval, so it has at
least seven leaves.

If its seventh leaf p_7 were above 2^85, delete the union
of the upward paths from all but its six smallest leaves.
At most nine removed leaves are charged. Their log-gains,
plus the geometric Mersenne-path sum, total at most
(18+8/3)/(p_7−1). The absolute gain loss is at most R times
that number. Since R(18+8/3)<32, the retained deficit is
less than 2^(-80), including the exact Fermat correction
below 2^(-128). This would give an excluded six-leaf
support. Hence p_7≤2^85.

After regenerating the frontier as above, replay the
continuation and floor checks from this directory. The first
three continuations record endpoints and exit with status
one. The other two continuations record none.

    GMP_DIR=$(brew --prefix gmp)
    c++ -O3 -std=c++17 -I"$GMP_DIR/include" -L"$GMP_DIR/lib" check_fermat_e13_six_continue.cpp -lgmpxx -lgmp -o /tmp/fermat-e13-six-continue
    /tmp/fermat-e13-six-continue /tmp/fermat-e13-six-frontier.out 1120000000000000000 80 0 1000 > /tmp/fermat-e13-six-r0.out
    /tmp/fermat-e13-six-continue /tmp/fermat-e13-six-frontier.out 1120000000000000000 80 1000 5214 18014398509481984 > /tmp/fermat-e13-six-r1.out
    /tmp/fermat-e13-six-continue /tmp/fermat-e13-six-frontier.out 1120000000000000000 80 5214 20000 18014398509481984 > /tmp/fermat-e13-six-r2.out
    /tmp/fermat-e13-six-continue /tmp/fermat-e13-six-frontier.out 1120000000000000000 80 20000 21000 18014398509481984 > /tmp/fermat-e13-six-r3.out
    /tmp/fermat-e13-six-continue /tmp/fermat-e13-six-frontier.out 1120000000000000000 80 21000 30943 18014398509481984 > /tmp/fermat-e13-six-r4.out
    cat /tmp/fermat-e13-six-r{0,1,2,3,4}.out > /tmp/fermat-e13-six-ranges.out
    python3 check_fermat_e13_six_seed_band.py /tmp/fermat-e13-six-ranges.out 80
    python3 check_fermat_e13_six_terminal_floor.py

[Seed-band output](fermat-e13-six-bit80-seed-band.out),
[terminal-floor output](fermat-e13-six-terminal-floor.out)
