# A pure-chain gain screen allowing charged unary edges

A unary path begins at an ordinary leaf \(p_0=2^b3^j-1\).
Its subsequent vertices have labels
\[
  p_i=2^{b_i}3^{j_i}p_{i-1}-1,\qquad b_i\ge1,\quad j_i\ge0.
\]
We allow a global bound on the number of indices with \(j_i>0\),
as well as a bound on total charge including the leaves. Arbitrarily
many paths and arbitrary path lengths remain allowed.

Write \(F_i=\prod_{k=1}^i2^{b_k}3^{j_k}\) with \(F_0=1\).
The gain through \(p_i\) is \((p_0+1)F_i/p_i\). After fixing a last
mark at \(p_i\), take \(g\) unmarked dyadic positions and put
\(v+1=2^g p_i\). The unmarked positions are a restriction that the
next \(b_{i+1}\) is at least \(g+1\), if there is another vertex.
For every completion, its gain lies in the interval obtained by
using mantissas in
\[
  \left[\frac{v}{F_i 2^g},\,\frac{v+1}{F_i 2^g}\right].
\]
The bound follows by telescoping the gain and bounding all further
reciprocal cumulative multipliers by the geometric series with
ratio \(1/2\). The upper mantissa endpoint allows termination.
It is safe to include both endpoints in the screen.

At the next dyadic position, no mark gives \(2v+1\) and a neutral
mark gives \(2v\). In either case the mantissa denominator is
multiplied by 2. A charged mark of cost \(j>0\) gives the prime
and new prefix
\[
   p=2\cdot3^j(v+1)-1,\qquad v'=p-1,
\]
and multiplies the denominator by \(2\cdot3^j\).
Its interval is contained in the old interval, since after
division by \(2\cdot3^j\) its lower endpoint is
\(v+1-3^{-j}\) and its upper endpoint is
\(v+1-(2\cdot3^j)^{-1}\). The options may overlap in gain and
are screened separately. All options associated with genuine
primes are retained.

The [exact sweep](check_charged_unary_gap.py) enumerates these
intervals and optional starts with a remaining charge and edge
budget. The suffix cap for undecided starts allows all charge
to be spent on leaves in addition to allowing possible charged
continuations in the gain cap of a start. Such double allocation
only enlarges the bound. If a charged edge remains, a start
\(p\equiv2\pmod3\) has path gain at most \(1+3/(2p-1)\) by the
[charged path comparison](residue-path-gain-caps.md). The bound
\((p+1)/(p-1)\) serves for the other starts. Once there is no
charged edge left, the usual pure-chain caps apply. Starts beyond
the numerical cutoff have the same generic geometric and
charge-limited bound as in the
[interleaved pure-chain sweep](pure-chain-interleaved-gains.md).

For an upper target gain \(T>B\), where \(B\) is the minimum
gain at the current state, taking a new prime \(p\) would give
gain at least \(B(1+1/p)\). This forbids taking any start or
mark with \(p<B/(T-B)\). To advance a ray through several
forbidden mark positions, the implementation bounds the largest
possible multiplier at each position by \(3^c\) times the
corresponding power of 2, where \(c\) is all remaining charge
if an edge is possible. Every label skipped is therefore
forbidden even with the greatest candidate charge.
The minimum \(B\) stays invariant under these skips.

## A stronger condition in the \(3^{19}\) Fermat packet without leaf 47

The [one-edge replay](fermat-e19-charged-unary-53-gap57.out)
uses the \(3^{19}\) Fermat packet with leaf 47 absent, required
roots \(17,53\), and total charge at most 13. It excludes
\([R-2^{-57},R]\), where \(R=4782969/4194304\), in 1,380,313
nodes even if one charged unary nonleaf is allowed. Label 47
is unavailable since \(47+1=2^4\cdot3\), so any occurrence
of 47 in the packet would be a leaf.

Consequently, for \(t\ge50\) and with leaf 47 absent, every
actual \(3^{19}\) Fermat packet has one of the following:

- Two leaves at most \(2^{52}\) with least common supplier at most \(2^{62}\).
- At least two charged nonleaves at most \(2^{62}\).

Indeed retain rank-one paths from the original packet and cut them
immediately before their first charged nonleaf **above** \(2^{62}\).
At least one terminal is charged and each charged terminal is a
nonleaf. They exceed \(2^{62}\) by the
[terminal-floor scan](check_fermat_e19_five_terminal_floor.py),
which uses only congruences and the fixed core. Thus a charged
terminal is deleted whether it has rank one or higher, and the
full charge of the retained forest is at most 13. Under the
assumed absence of the two conclusions, at most one retained charged
nonleaf can occur. The removed part is bounded by the same
low-pair, high-pair and high-charged path estimates in the
[finite-fork proof](fermat-e19-compulsory-finite-fork.md). The
bit-57 gain gap contradicts these bounds.

Replay from the repository root with

~~~sh
python3 results/cyclotomic/check_fermat_e19_five_terminal_floor.py 4611686018427387904
python3 results/cyclotomic/check_e19_fork_threshold.py
python3 results/cyclotomic/check_charged_unary_gap.py \
  --ratio 4782969 4194304 --charge 13 --charged-edges 1 \
  --max-steps 10000000 --gap-bits 57 --require 17:2 53:3 \
  --forbid 5 7 11 13 23 31 47 131 389 2851 101917
~~~

## Three charged nonleaves or a bounded merge, still without leaf 47

The [two-edge replay](fermat-e19-charged-unary-53-two-gap63.out)
excludes \([R-2^{-63},R]\) in 5,962,992 nodes with two charged
unary edges and total charge 13. Applying the same projection
with \(Z=2^{68}\) gives a stronger charged-count alternative:

- Two leaves at most \(2^{62}\) with least common supplier at most \(2^{68}\).
- At least three charged nonleaves at most \(2^{68}\).

The [terminal scan through \(2^{68}\)](fermat-e19-terminal-floor-68.out)
ensures that a charged terminal is absent from the projection
for all \(t\ge50\). With \(Y=2^{62}\), the exact tail upper bound
is \(0.73\cdot2^{-63}\), below the required log loss
\((1023/1024)(20/23)\cdot2^{-63}\).

## A bounded merge or two charged nonleaves in the \(3^{11}\) packet

In the [\(3^{11}\) fixed-core branch](e11-forced-fork.md) with
\(t\ge94\), delete its unique charged terminal. The
[one-edge replay](fermat-e11-charged-unary-gap67.out)
excludes the interval of width \(2^{-67}\) below the reduced
gain \(10935/8192\), including the endpoint, in 11,490,774 nodes.
This is the gain after treating 19 as a required path root and
removing the separate contribution \(6/5\) of its only child 5.
The two original leaf-charge units are reserved, as in the
pure-chain argument.

Let \(G\) be the gain after deleting the charged terminal.
Keep rank-one paths until their first charged nonleaf above
\(Z=2^{72}\). If there is at most one charged nonleaf at or
below \(Z\), the retained graph is covered by the one-edge
replay. It has charge at most seven because the terminal
was already deleted. The log gain of the omitted part must
then exceed \(0.74\cdot2^{-67}\), using
\(G>6561/4096-2^{-94}\) and the original factor \(6/5\).

Use \(Y=2^{67}\) and suppose that no two leaves at most \(Y\)
have a least common supplier at most \(Z\). The same
path covering bounds the omitted log gain by
\(0.54\cdot2^{-67}\), a contradiction. Thus the
terminal-deleted \(3^{11}\) packet has a merge with both
leaves at most \(2^{67}\) and supplier at most \(2^{72}\),
or has at least two charged nonleaves at most \(2^{72}\).

The [threshold checker](check_charged_unary_fork_thresholds.py)
verifies both omitted-gain estimates with exact fractions.
Replay the last two exclusions from the repository root with

~~~sh
python3 results/cyclotomic/check_charged_unary_fork_thresholds.py
python3 results/cyclotomic/check_fermat_e19_five_terminal_floor.py 295147905179352825856
python3 results/cyclotomic/check_charged_unary_gap.py \
  --ratio 4782969 4194304 --charge 13 --charged-edges 2 \
  --max-steps 10000000 --gap-bits 63 --require 17:2 53:3 \
  --forbid 5 7 11 13 23 31 47 131 389 2851 101917
python3 results/cyclotomic/check_charged_unary_gap.py \
  --ratio 10935 8192 --charge 7 --charged-edges 1 \
  --max-steps 24000000 --gap-bits 67 --require 19:1 11:1 \
  --forbid 5 7 17 67 83 331 661
~~~
