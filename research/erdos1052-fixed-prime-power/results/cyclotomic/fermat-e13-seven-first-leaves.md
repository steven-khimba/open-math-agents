# Exact first-leaf cuts in pure Fermat 3^13

In the pure Fermat packet for 3^13 and t≥40, an exactly
seven-leaf witness can have only the following first
three ordinary leaves.

    (11,23,31), (11,31,47).

In particular, ordinary leaf 31 is mandatory in the
exactly-seven branch.

Its fourth leaf is at most 169869311. Its seventh leaf
is at most 2^59 or equals 2^61−1. These are restrictions
on the surviving exactly-seven branch.

Write R=19683/16384 for the gain lane. The original
packet spends nine charges and its gain is
R/(1+2^(-2^t)). The earlier results give p_7≤2^61 for
exactly seven leaves and force p_1=11 and
p_2∈{23,31,47}. A charged terminal spends at least one
charge outside the cutoff established there, so total
charge through 3·10^18 is at most eight.
[Earlier seventh-leaf and terminal bounds](fermat-e13-seven-restrictions.md)

## Finite envelope and low-prefix joins

Deleting all paths from the largest two, three, or
four leaves and using the earlier six-, five-, or
three-leaf gain gap gives respectively

    p_6 ≤ 2^59, p_5 ≤ 2^53, p_4 ≤ 2^40.

For k deleted leaves larger than X the absolute loss
in gain is at most 2kR/X, by summing their telescoping
path log-gains. The replay checks the gap margins,
including a deficit below 2^(-82). The earlier exact
third-leaf caps are valid for the original Fermat
gain.

The leaf envelope enumerates all admissible
2^b3^j−1 through 2^61 and applies these sorted rank
cuts. A depth-four path bound by charge is computed
for each initial unary path. The path gain beyond
that portion is bounded by the generic tail, and
different initial unary portions are disjoint.
At the tuple join, dyadic integers encode rational
upper bounds. Both the individual conversion and
each multiplication round upwards, so the resulting
fixed-point comparisons can only retain extra tuples.
This leaves 31406 tuples with p_2=23, 26379 with
p_2=31, and 50 with p_2=47.

For a fixed prefix of the leaf labels, enumerate all
downward-closed components through 4000, by exact
factorization of p+1. Disjoint leaf masks are
equivalent to disjoint ordinary support. At widths
above four, partition the processed leaf set into
one block for each open root. Join the block records
by singleton and pair tables, using sorted rational
gain intervals. This covers all partitions into
nonempty component leaf sets, including early
ordinary forks. The join streams output to disk
and does not materialize triples of tables. It
keeps all pending larger leaf alternatives. Exact
first-parent path caps improve the interval test,
including an unseen sibling and the charges reserved
by known pending leaves.

## Verified closures

Continue each checkpoint in increasing prime order
through 3·10^18 at bit82. In the following table a
two-entry leaf prefix means all possible third leaves
for that case. The three-entry prefixes cover every
envelope value of p_3 above 47 when p_2 is 23 or 31.

| Fixed leaf prefix | Checkpoints | Continuation states | Endpoints |
|:--|--:|--:|--:|
| 11,47 | 34 | 1865 | 0 |
| 11,23,127 | 57 | 36614 | 0 |
| 11,31,127 | 88 | 44325 | 0 |
| 11,23,107 | 108 | 16015 | 0 |
| 11,31,107 | 336 | 862939 | 0 |
| 11,23,71 | 997 | 1130281 | 0 |
| 11,31,71 | 902 | 4752071 | 18 |
| 11,23,53 | 572 | 593316 | 0 |
| 11,31,53 | 2007 | 2543244 | 0 |

All 18 endpoints for (11,31,71) close in 48 exact
first-supplier band states. This uses a local terminal
test. At the start of those states no charged terminal
has been inserted, by the already proved floor through
3·10^18. In any subsequent candidate band, a first
supplier of a held prime cannot use a newly inserted
sibling, since that shifted product would exceed the
band. Enumerate all first suppliers from open subsets
with up to the remaining reserve plus one charged
unit. Test every charged candidate against all
integers 40≤t≤v_2(p−1)−2 for Fermat divisibility.
None of the 27 screened candidates can be a charged
terminal. The one reserved charged terminal is thus
outside the selected first suppliers. This makes the
disjoint-mask gain cap valid and preserves the same
reservation if another candidate is inserted.
[Continuation and local-band outputs](fermat-e13-seven-replay-summary.out)

## Removing a large fourth leaf

Suppose p_4>2^29 in an exactly-seven witness. Among
its last four leaves the only possible neutral
ones are M31=2^31−1 and M61=2^61−1. The finite
intermediate Mersenne exponents are checked by
proper divisors in the replay. Delete the paths
from the four largest leaves, and delete one
charged terminal if it was not already removed.
The removed gain is less than

    8R/(p_4−1)+R/r < 2^(-25),

where r is the charged terminal. If the four largest
leaves spend at least three charges, the retained
three-leaf support spends at most five charges, even
before imposing any search cutoff. The bit-25
retained-three replay excludes all three surviving
first-three tuples at that cap (646 states).
It follows that both M31 and M61 occur among the
four largest leaves, and the two others each spend
one charge.

Now p_4≤M31, and the exact envelope has no possible
p_4 strictly between 2^29 and M31. Thus p_4=M31.
The deletion loss in this case is less than
2^(-27), and the retained support spends at most
six charges. The bit-27 retained-three replay
excludes the two first-three tuples beginning
11,23. Only (11,31,47) remains. Its envelope then
gives just six possible sets for the four large
leaves.

Replay the retained-three support through 2^30.
Every removed vertex exceeds this cutoff, so its
prefix is exactly the original prefix. There are
four qualifying prefix checkpoints and six
pending-leaf alternatives per prefix. The exact
seven-leaf continuation from this projection
closes in seven states. This excludes the
large-fourth-leaf case completely. The greatest
p_4 value in the envelope under p_4≤2^29 is
169869311.

## The finite top-leaf exception

For a leaf above 2^59 and at most 2^61, test
2^b3^j−1 with 0≤j≤8 and 1≤b≤61. Exact proper
divisors for all but the M61 possibility are:

| (b,j) | Divisor |
|:--|--:|
| (47,8) | 7 |
| (48,7) | 107857 |
| (48,8) | 5 |
| (49,7) | 29 |
| (50,6) | 5 |
| (51,6) | 7 |
| (52,5) | 13 |
| (53,4) | 1607 |
| (53,5) | 5 |
| (54,4) | 137 |
| (55,3) | 5 |
| (56,2) | 7 |
| (56,3) | 11 |
| (57,2) | 17 |
| (58,1) | 23 |
| (59,1) | 19 |
| (60,0) | 3 |

M61 itself remains a possible last leaf. Its first
ordinary parent must be at least 18M61−1. The
smaller unary multipliers 2,4,6,8,12,16 yield
proper divisors 37,3,5,7,11,3, respectively.
A mixed parent has multiplier at least 22.
Deleting the M61 path therefore projects the gain
of the retained six-leaf support into the
annulus bounded below by the exact target divided
by G(M61)C(18M61−1), and above by R/G(M61),
where G(p)=(p+1)/p and C(p)=(p+1)/(p−1).
This interval provides a narrower projection for
the unresolved M61 option.

## Replay commands

Regenerate the envelope and compile the continuation:

    python3 check_fermat_e13_seven_leaf_envelope.py 82 4 3000000000000000000 > /tmp/fermat-e13-seven-envelope.out
    GMP_DIR=$(brew --prefix gmp)
    c++ -O3 -std=c++17 -I"$GMP_DIR/include" -L"$GMP_DIR/lib" check_fermat_e13_seven_continue.cpp -lgmpxx -lgmp -o /tmp/fermat-e13-seven-continue

For a table row with fixed leaves 11,23,127, for example:

    python3 check_fermat_e13_seven_interval_frontier.py 4000 82 /tmp/fermat-e13-seven-envelope.out 23 127 > /tmp/fermat-e13-seven-frontier.out
    /tmp/fermat-e13-seven-continue /tmp/fermat-e13-seven-frontier.out 3000000000000000000 82 0 57

Use the corresponding two prefix arguments and
checkpoint count for the other rows. For the case
11,47 use only the last argument 47 when building
the frontier. For 11,31,71, capture the intentional
endpoint output and run:

    python3 check_fermat_e13_seven_seed_local_band.py /tmp/fermat-e13-seven-endpoints.out 82 3000000000000000000

For the three-leaf projection the starter file is
a single row with all three leaves pending:

    cutoff 1 checkpoints 1
    records 1 0
    records 2 0
    prefix checkpoints 1
     leaves  charge 0 gain 1 pending 11,23,31;11,23,47;11,31,47

Save those five lines to /tmp/fermat-e13-seven-three.out,
including the leading space on the last line. Replay:

    /tmp/fermat-e13-seven-continue /tmp/fermat-e13-seven-three.out 10000000000 25 0 1 2147483648 5
    /tmp/fermat-e13-seven-continue /tmp/fermat-e13-seven-three.out 10000000000 27 0 1 2147483648 6
    /tmp/fermat-e13-seven-continue /tmp/fermat-e13-seven-three.out 1073741824 27 0 1 2147483648 6 > /tmp/fermat-e13-seven-three-endpoints.out
    python3 check_fermat_e13_seven_rank_projection.py /tmp/fermat-e13-seven-envelope.out /tmp/fermat-e13-seven-three-endpoints.out > /tmp/fermat-e13-seven-rank-frontier.out
    /tmp/fermat-e13-seven-continue /tmp/fermat-e13-seven-rank-frontier.out 3000000000000000000 82 0 4

The cap-six runs deliberately retain endpoints and exit
with status one. The final projected continuation
takes seven states and has no endpoint.

## The middle first-triplet continuation

The remaining first-triplet case (11,23,47) also closes.
Its envelope has 7424 leaf tuples. The width-seven
partition join at 4000 gives 4608 prefix checkpoints
and 125277 pending alternatives. The complete bounded
continuation through 3·10^18 at bit82 gives:

| Row range | States | Endpoints |
|:--|--:|--:|
| [0,1000) | 5369220 | 12 |
| [1000,3071) | 1179103 | 0 |
| [3071,4608) | 264670 | 0 |

All 12 endpoints close locally in 14 band states.
The replay screens seven charged suppliers and finds
none that can be a charged Fermat terminal for any
t≥40, so it does not need an increased global
terminal floor.

    python3 check_fermat_e13_seven_interval_frontier.py 4000 82 /tmp/fermat-e13-seven-envelope.out 23 47 > /tmp/fermat-e13-seven-middle.out
    /tmp/fermat-e13-seven-continue /tmp/fermat-e13-seven-middle.out 3000000000000000000 82 0 1000 > /tmp/fermat-e13-seven-middle-r0.out
    /tmp/fermat-e13-seven-continue /tmp/fermat-e13-seven-middle.out 3000000000000000000 82 1000 3071 > /tmp/fermat-e13-seven-middle-r1.out
    /tmp/fermat-e13-seven-continue /tmp/fermat-e13-seven-middle.out 3000000000000000000 82 3071 4608 > /tmp/fermat-e13-seven-middle-r2.out
    python3 check_fermat_e13_seven_seed_local_band.py /tmp/fermat-e13-seven-middle-r0.out 82 3000000000000000000

The first continuation reports endpoints and exits
with status one. The second and third report no
endpoint. [Continuation output](fermat-e13-seven-middle-triplet.out),
[local-band output](fermat-e13-seven-middle-triplet-band.out)

The exactly-seven branch remains open for first
triplets (11,23,31) and (11,31,47).
The retained-rank continuations exclude total leaf
charge seven and eight from both triplets and bound
their fourth through sixth leaves.
[Charge and rank projections](fermat-e13-seven-charge-projections.md)
