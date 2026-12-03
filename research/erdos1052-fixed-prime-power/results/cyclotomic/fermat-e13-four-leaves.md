# The four-leaf gap for the pure 3^13 Fermat packet

Let a=2^t and fix the repeated part 3^13. The ordinary Fermat
packet spends nine units of 3-charge and has dyadic lane
R=19683/16384. Its exact gain is R/(1+2^(-2^t)).
The fixed core is {5,7,13,17,19,103,617,398581}.
At least one terminal seed prime spends charge because the
Fermat seed is 2 modulo 3. Every terminal r has order
2^(t+1) for base 2. Thus r≡1 modulo 8, so 2 is a
quadratic residue modulo r and the order divides (r−1)/2.
Consequently r≡1 modulo 2^(t+2). For t≥57 the order
alone places every terminal above 10^17. For
40≤t≤56 the terminal-floor replay tests every candidate
r=1+k·2^(t+2) through 10^17 by exact modular
exponentiation and finds none. The charge through
10^17 is therefore at most eight for t≥40.
[Forced core and lane](q3-charge-bounds.md),
[terminal-floor output](fermat-e13-terminal-floor.out)

The result here excludes all forests of at most four leaves
whose gain lies in [R−2^(-50),R), whose ordinary primes
avoid the fixed core, and whose charge through 10^17 is at
most eight. It follows that the pure Fermat packet at t≥40
has at least five ordinary leaves. Its fifth smallest
ordinary leaf is at most 2^56.

## Reducing to finitely many leaf tuples

The three-leaf numerical gap is [R−2^(-36),R) under
the same exclusions and charge at most eight through 10^14.
For a four-leaf support in the new bit-50 interval, delete
the upward path from its largest leaf p. The remaining
support has three leaves and keeps the charge bound. The
absolute loss in gain is at most 4/(p−1), by the telescoping
path cap C(p)=(p+1)/(p−1) and the original gain being
below 2. Thus p>2^42 would put the reduced support into
the excluded bit-36 interval. The leaf enumeration
therefore covers all 2^b3^j−1≤2^42 with j≤8.
[Three-leaf certificate](fermat-fixed-lane-small-leaves.md)

The depth-four scalar path caps of the earlier proof leave
220 tuples among the 55 possible ordinary leaves. Each
candidate tuple can be pruned further by recording the
initial unary part of each leaf's path. For a leaf p, the
least possible sibling along its initial unary path is
at least the least other leaf in the tuple. Write m for
that bound. While recording a path, any mixed parent and
any unary parent of shift multiplier at least 2m is at
least 2mp−1, where p is the current vertex. Stop options
cap the remaining gain by C(2mp−1), or by C(10^14+1)
when the parent is above the recording cutoff. Continue
options enumerate every smaller unary parent, and a
depth-four endpoint uses the generic path cap. The
recorded initial pure portions from distinct leaves are
disjoint and their combined charge is at most eight.
The replay pairs their exact charge, vertex set, and
gain-cap records and discards leaf tuples that cannot
reach the target. This retains 197 tuples, all containing
leaf 11. Primality tests on large integers reject only
on compositeness witnesses, so any retained probable
primes merely enlarge the enumeration.

## A complete frontier through 100000

For every prime p through 100000, factor p+1 and build
its forced ordinary descendant closure, rejecting fixed
core intersections, duplicate ordinary supplies, and
excess charge. This closure is unique if it exists. In a
valid prefix the connected components are precisely
the disjoint closures of its open primes. The code
retains 803 single-root components and 147152 disjoint
pair records. A prefix with one to four open primes is
split into two ordered groups of at most two roots.
Groups are matched by the already processed leaf set
and by charge, with the gain interval tested by binary
search on the sorted rational gains. The two sides
must have disjoint vertex sets.

For an eligible leaf tuple, all its leaves at or below
100000 must occur in the prefix. For each of its pending
larger leaves p allow the complete path cap C(p).
Each currently open prime can contribute at most one
additional upward path beginning after the cutoff, with
gain at most C(100001). Overlaps of these paths only
increase the bound when counted separately. This
retains 24499 prefix checkpoints and 27768 possible
pending-leaf continuations. The prefix generation uses
an exact prime sieve and trial factorization.

## Continuing the checkpoints

The next vertex is the next pending leaf or a prime
2^b3^j D−1, where D is a nonempty product of current
open primes. Charge and gain update exactly. A parent
of a held prime may also contain an as-yet-unseen child.
The first-parent bound allows for this using twice the
held prime times the first unseen odd integer, minus 1.
The initial last-seen value is 100000, since all smaller
vertices have already been decided by the join.

If A is current gain, Q a product of pending-leaf path
caps, k the number of open primes, and x the next prime,
then any completion with gain G' has G'≤AQ C(x)^k.
When AQ<L≤G' for the lower target L, it follows that

    L−AQ ≤ G' log(G'/(AQ)) ≤ 4k/(x−1),

because G'<R<2. The replay uses the resulting upper
bound on x only in this case. If all further primes
exceed the search cutoff, the open-path caps at the
cutoff bound their entire contribution. Every recorded
gain and comparison is rational.

From this directory, regenerate the lists and replay
the two search rounds as follows. Stage one deliberately
exits with unresolved tails, which are the inputs to
the tuple selection in stage two.

    python3 check_fermat_e13_terminal_floor.py
    python3 check_fermat_e13_four_envelope.py 50 4 > /tmp/fermat-e13-envelope.out
    python3 check_fermat_e13_four_frontier.py 100000 50 enumerate /tmp/fermat-e13-envelope.out > /tmp/fermat-e13-frontier.out
    python3 check_fermat_e13_four_continue.py /tmp/fermat-e13-frontier.out 100000000000000 50
    python3 check_fermat_e13_four_continue.py /tmp/fermat-e13-frontier.out 100000000000000000 50 11,23,47,524287 11,31,47,53 11,31,47,524287

The first search visits 146504 states with three
unresolved endpoints. They belong to exactly the three
leaf tuples passed to the second search. The second
search visits 9306 states and eliminates them all.
[Stage one output](fermat-e13-four-stage1.out),
[stage two output](fermat-e13-four-stage2.out)

## The fifth leaf

If the fifth leaf exceeds X, remove the union of upward
paths from all leaves except the four smallest. The
remaining support is downward closed, creates no new
leaves, and preserves the original charge bound through
10^17. At most nine removed leaves are charged. Every
omitted charged leaf path has log-gain at most 2/(X−1).
Distinct neutral Mersenne exponents give a geometric
sum at most 8/[3(X−1)]. Thus the absolute gain loss is
at most (36+16/3)/(X−1). Taking X=2^56 plus the original
Fermat error below 2^(-128) puts the retained support
into the excluded bit-50 interval. This bounds the
fifth leaf by 2^56.

Packets with more leaves remain possible under these
cuts.
