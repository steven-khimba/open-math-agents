# The five-leaf gap for the pure 3^13 Fermat packet

For a pure Fermat packet with repeated part 3^13, let
R=19683/16384 be its gain lane. This replay excludes the
interval [R−2^(-56),R) for ordinary downward-closed forests
with at most five leaves, no fixed-core primes, and at most
eight units of 3-charge through 1,120,000,000,000,000,000.
It follows that for t≥40, the pure Fermat packet has at
least six ordinary leaves, with the sixth at most 2^62.

The fixed core is {5,7,13,17,19,103,617,398581}.
A genuine Fermat packet spends nine units of charge and has
gain R/(1+2^(-2^t)). The seed is 2 modulo 3, so at least one
terminal prime r is 2 modulo 3. Its order for base 2 is
2^(t+1), and quadratic reciprocity for 2 then gives
r≡1 modulo 2^(t+2). For t≥59 this puts r above the full
search cutoff. For t from 40 through 58 the terminal-floor
replay checks this residue class through the cutoff.
If r+1 has a fixed-core prime factor, r is unavailable by
supplier uniqueness across the two packets. Every
remaining candidate is checked directly by modular
exponentiation, and none divides the Fermat seed.
Thus at least one terminal charge is above the cutoff.
[Fixed core and lane](q3-charge-bounds.md),
[terminal-floor replay](fermat-e13-five-terminal-floor.out)

## The eight-charge bound and the nested leaf bounds

For numerical purposes, a candidate support has gain
G' in [R−2^(-56),R) and charge at most eight through the
search cutoff. The same charge cap applies after deleting
whole upward paths. The original shifts of retained
vertices retain their charges.

It is enough to enumerate five-leaf supports in the
wider interval [R−2^(-52),R). The established bit-50
gap already excludes at most four leaves and the bit-36
gap excludes at most three. Removing the upward path
from a leaf p loses at most 4/(p−1) in gain, using the
path cap C(p)=(p+1)/(p−1) and the original gain below 2.
Overlapping removals are counted only once, so adding
path costs is a valid upper bound. These observations
give the following bounds for any five-leaf support
in the wider interval.

- If the fifth leaf exceeded 2^53, deleting its path
  would leave a four-leaf support in the bit-50 gap,
  since 2^(-52)+4/2^53<2^(-50).
- If the fourth exceeded 2^40, deleting the paths
  from the two largest leaves would leave a three-leaf
  support in the bit-36 gap.
- If the third were at least 660, deleting the paths
  from the three largest leaves would leave a two-leaf
  support whose gain is larger than the scalar two-leaf
  path bound. The exact inequality checked by the
  envelope script is that this scalar bound plus
  12/659 is below R−2^(-52).

Thus every leaf is at most 2^53, within the eight-charge
zone. Enumerate leaves 2^b3^j−1 below that bound, exclude
the core, and apply the depth-four scalar path envelope.
Its five largest distinct caps with 11 excluded fall
below R−2^(-52), so 11 is mandatory. The resulting 64
possible leaf labels give 2754 scalar-cap tuples.

As in the four-leaf proof, a leaf's initial unary path
can be recorded with its exact charge, its vertices,
and a bound on the remaining gain after a possible
mixed parent. The least other leaf in the tuple is a
lower bound on a mixed sibling along this initial path.
The recorded pure portions are disjoint, and the sum
of their charges through the recording cutoff is at
most eight. Testing charge-compatible, disjoint
combinations leaves 2424 tuples. The recording cutoff
10^17 is below the full charge cutoff.
[Earlier three-leaf gap](fermat-fixed-lane-small-leaves.md),
[four-leaf gap](fermat-e13-four-leaves.md)

## A disk-streamed frontier join

The initial frontier is the entire downward-closed
prefix through 10000. An open prime's component is its
unique downward closure, obtained by exact factorization
of its shift and recursion on smaller primes. Two such
closures intersect exactly when their leaf sets
intersect. In one direction a shared leaf is a shared
vertex. In the other direction a shared vertex has the
same forced downward closure in both components, so
supplies a common descendant leaf. Thus the join can
store a leaf mask in place of each complete vertex set.
The same check rejects duplicate supplies while building
one component from its children.

An eligible leaf tuple prescribes exactly which of its
leaves through 10000 appear in the prefix. Pending
larger leaves each contribute at most their complete
path cap C(p). Each open slot contributes at most an
upward suffix beginning above 10000. This gives an
exact rational interval for joining the gain records
of the components.

For at most four open slots, split their ordered roots
into two groups of size at most two and perform a
binary-search interval join. For five open slots,
all five leaves have been processed and each component
is a single-leaf chain. Partition the five leaf labels
into a singleton and two pairs, and stream the
interval join using the pair lists. This avoids
materializing triples. The join produced 184 root
closures, 12896 pair records, and 86113 checkpoints.
It writes the checkpoints to disk and includes every
pending-leaf alternative.

## Exact continuation of the checkpoints

Continue each prefix in prime order. The next vertex is
the next pending leaf or a prime 2^b3^jD−1 for a nonempty
product D of currently open primes. Take charge only from
the available budget within the cutoff. The first-parent
lower bound for a held prime allows an unseen sibling.
If current gain is A, Q bounds pending leaves, and k is
the number of open slots, then next prime x gives
G'≤AQ C(x)^k. When AQ<L≤G' the exact bound
x≤1+4k/(L−AQ) applies, with L=R−2^(-56). The upper tail
has no charge restrictions above the search cutoff.
Large primality testing is used only to reject on
compositeness witnesses. All gain calculations are
exact GMP rationals.

The first continuation runs all rows to 10^17 and visits
3408677 states, leaving only row 13125. The second runs
that row through 1,120,000,000,000,000,000, visits 94986
states, and leaves no endpoint. It suffices to revisit
this single row because all other rows were excluded
even allowing arbitrary charge above the first cutoff.
[First-stage output](fermat-e13-five-stage1.out),
[second-stage output](fermat-e13-five-stage2.out)

From this directory, the following commands regenerate
the proof. The first continuation exits with the one
recorded unresolved row.

    python3 check_fermat_e13_five_terminal_floor.py
    python3 check_fermat_e13_five_envelope.py 52 4 100000000000000000 > /tmp/fermat-e13-five-envelope.out
    python3 check_fermat_e13_five_frontier.py 10000 52 /tmp/fermat-e13-five-envelope.out > /tmp/fermat-e13-five-frontier.out
    GMP_DIR=$(brew --prefix gmp)
    c++ -O3 -std=c++17 -I"$GMP_DIR/include" -L"$GMP_DIR/lib" check_fermat_e13_five_continue.cpp -lgmpxx -lgmp -o /tmp/fermat-e13-five-continue
    /tmp/fermat-e13-five-continue /tmp/fermat-e13-five-frontier.out 100000000000000000 56 0 86113
    /tmp/fermat-e13-five-continue /tmp/fermat-e13-five-frontier.out 1120000000000000000 56 13125 13126

## Bounding the sixth leaf

If the sixth leaf exceeds 2^62, remove the union of
upward paths from all leaves except the five smallest.
The retained support is downward closed, creates no
new leaves, and still has charge at most eight
through the cutoff. At most nine removed leaves are
charged. Their path log-gains contribute at most
18/(p_6−1), and the distinct neutral Mersenne
exponents contribute at most 8/[3(p_6−1)]. Hence the
loss in gain is at most (36+16/3)/(p_6−1), using
the full gain below 2. At p_6>2^62, add the original
Fermat correction below 2^(-128) to place the
retained gain inside the excluded bit-56 interval.

The next wider dyadic interval already contains a
finite support under the same numerical restrictions.
The certified obstruction has leaves
{11,31,47,8191,131071}, 27 ordinary vertices, charge
eight, and exact gain deficit between 2^(-56) and
2^(-55). Its primes are verified with complete
p−1 certificates. This constrains attempts to widen
the numerical gap without adding seed restrictions.
[Obstruction replay](check_fermat_e13_five_bit55_obstruction.py)

The result leaves pure Fermat packets with six or
more leaves open.
