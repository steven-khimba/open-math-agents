# Splitting the continuation by optional leaf charge

The continuation checker from the [charge replay](hard-prefix-383/README.md)
prescribes both the first leaves and the total remaining 3-charge
paid by optional later leaves. If the prescribed leaves leave \(c\)
unspent charge units, test every \(j\in[0,c]\) as the exact charge
allocated to later leaves. The search reserves these units from
nonleaves and checks the reachable sums of charges of future eligible
leaves. The search uses the [bit-117 window](e11-charged-root-floor.md).

For \((23,31,71,127)\), the prior eighth-leaf ledger leaves three
seventh labels: 191, 383 and 8191. Six of their exact-charge classes
close directly. The last class, seventh label 383 with zero optional
leaf charge, closes in all twelve shards of the depth-fifteen partition.
This finishes the whole first-six prefix. A separate set of runs for
\((23,31,47,383)\) closes seventh labels 131071 and 524287 directly.
Three charge partitions then close its last two labels, 6143 and 8191.

For \((23,31,127,8191)\), the charge splits exclude all three remaining
seventh labels, 131071, 524287, and 2147483647. The audit finds one
direct closure at seventh label 1151 for \((23,31,47,127)\).
The [next direct replay](leaf-prefix-charge-47-127-tail.out) closes
131071 and 524287 for the same prefix. Seventh label 191 closes with
optional charge two in the [direct replay](leaf-prefix-charge-47-127.out)
and with optional charges zero and one in the
[zero-charge](leaf-prefix-charge-47-127-shards-191-0.out) and
[one-charge](leaf-prefix-charge-47-127-shards-191-1.out) partitions.
Seventh label 6143 closes by the same direct replay and the
[zero-charge](leaf-prefix-charge-47-127-shards-6143-0.out) and
[one-charge](leaf-prefix-charge-47-127-shards-6143-1.out) partitions.
Seventh label 8191 also closes. Charges two and three close in the
open-matching replay. Charges [zero](leaf-prefix-charge-47-127-shards-8191-0.out)
and [one](leaf-prefix-charge-47-127-shards-8191-1.out) both close in
twelve-shard replays. The
[combined ledger](leaf-prefix-residual.out) lists the remaining cases.

For seventh label 383 after \((23,31,47,127)\), the remaining
two units of charge can be split five ways. For optional leaf charge
zero, the nonleaves must spend one unit each at two vertices or two
units at one vertex. For optional leaf charge two, the leaves have
that same two-way split. Optional leaf charge one leaves one unit
for a nonleaf. The [first trials](leaf-prefix-383-charge-shapes.out)
reached the node limit in every case. They use the `eight-sparse`
checker with bit 117 and a cap of 2,800,000. The first column is
optional leaf charge. The second is the prescribed charge of each
positive nonleaf when the first column is zero, or of each positive
optional leaf when the first column is two. A second-column zero
leaves this extra condition unused.

The [residue-screened retry](leaf-prefix-383-charge-shapes-residue.out)
excludes spending both units at a single vertex, either a leaf or
a nonleaf. Use
`eight-residue e11-fermat 114 6500000 0 1 0 23 31 47 127 383`,
with `E11_CHARGE_SCREEN_PARENTS=1`. For the leaf use
`E11_OPTIONAL_LEAF_CHARGE=2` and `E11_OPTIONAL_POSITIVE_KIND=2`.
For the nonleaf use `E11_OPTIONAL_LEAF_CHARGE=0` and
`E11_NONLEAF_POSITIVE_KIND=2`.

If the two units are spent at two leaves, each such leaf is
\(3\cdot2^b-1\) and is smaller than \(2^{92}\). The exact
compositeness screen leaves eight candidate labels and thus 28
pairs. The [pair audit](leaf-prefix-383-forced-pairs-audit.py)
verifies the screened menu and checks the search for each pair.
The first pass excludes every pair whose smaller label exceeds
6143. In the remaining pairs, 6143 must be the eighth leaf,
since the screen finds no neutral leaf between 383 and 6143.
Those retries prescribe 6143 outright and force the other charged
leaf through `E11_CHARGED_LEAF_FIRST`.

An independent projection deletes the larger charged leaf \(p\)
and its ordinary ancestors. It leaves 6143 intact and reduces the
available charge to four. If the first parent exists and is
\(mp-1\), its zero charge forces \(m\equiv1\pmod3\). For
\(m<256\), the odd part of \(m\) is either 1 or a single side
prime. Indeed the smallest two distinct eligible side primes
are at least 11 and 13, with product above 127. The screen checks
each such parent and reserves any side prime as a root of the
projection. It also checks one tail band for every leaf, allowing
any feasible multiplier at least 256 and the case with no retained
parent. The path gain lies below \(m(p+1)/(mp-2)\) and above the
gain of the deleted leaf alone, multiplied by the first parent's
gain when that parent is prescribed. Nine of these nineteen
bands close, including both bands for the largest candidate
\(226673591177742970257407\). This leaves six unresolved pairs.
[Initial bands](leaf-prefix-383-forced-p6143-bands.out) ·
[Tail retry](leaf-prefix-383-forced-p6143-band-retry.out)

A refined screen checks each prospective side's full compulsory
descendant tree below first-parent multiplier 4096. It rejects
repeated ordinary suppliers, a second supplier of the fixed
child 5, any nonleaf with positive charge, and any extra leaf
below 6143. Every side label is below 2048 in this screen.
The [refined ledger](leaf-prefix-383-forced-p6143-side-forests.out)
records six additional excluded bands.

For the two largest remaining labels, the hereditary screen
and exact tests close all finite bands up to cutoffs 32768 and
100000, respectively. Their tail test bounds the projected
gain by an outward interval. If the leaf gain alone cannot
reach the full target, the outward upper endpoint bounds the
first-parent multiplier \(m\) from above. When \(m/2\) is
below the current cutoff, every possible side child is already
known and must be an open root. The test checks all such slot
products times powers of 2. If no parent passes the prime
screen and the two path-gain bounds, the interval cannot
complete. Both tails close, leaving four pairs, each starting
with 6143. [High bands](leaf-prefix-383-forced-p6143-high-bands.out) ·
[Extended bands](leaf-prefix-383-forced-p6143-extended-bands.out) ·
[Tail replay](leaf-prefix-383-forced-p6143-interval-tails.out)

For each of those four pairs, delete all additional neutral
leaf paths. This preserves both charged leaves, which cannot
be ancestors of any deleted leaf. If the first additional
neutral leaf has exponent at least 61, the loss from the deleted
paths is at most \(6\cdot2^{-61}\). The projected forest then
has the prescribed charged pair, all five units of charge on
leaves, and gain in \((2-2^{-58},2)\). The [full-charge
projections](leaf-prefix-383-q2-neutral-projection.out) exclude
this window and leave four possible smallest additional neutral
labels \(8191,131071,524287,2147483647\). The continuation
fixes that neutral leaf before or after the second charged
leaf according to their numerical order. If the neutral leaf
comes first, the checker reserves the second charged label
at an unrestricted later rank. The tests exclude each larger
neutral option, leaving 8191 for all four pairs.
[Continuation ledger](leaf-prefix-383-q2-neutral-continuations.out)

The next two rounds of projections and continuations leave only the
second and third additional neutral leaves 131071 and 524287. One
charged pair, \((6143,26388279066623)\), is already excluded at the
second neutral leaf. The fourth-neutral projection and continuation
exclude all three other charged pairs. A separate direct replay also
closes the two pairs with second charged leaf 786431 or 824633720831
once the third neutral leaf is 524287. In the first pair there is no
neutral leaf between 524287 and the second charged leaf. In the second
pair there may be one, 2147483647, so the replay tries both ranks.
Thus all 28 pairs of charged leaves are excluded for the prescribed
first-seven prefix \((11,19,23,31,47,127,383)\). The earlier
cost-two leaf exclusion and these pair checks exclude the entire case
where both remaining charge units go to optional leaves.
[Second neutral projection](leaf-prefix-383-q2-second-neutral-projection.out) ·
[Second neutral continuation](leaf-prefix-383-q2-second-neutral-continuations.out) ·
[Third neutral projection](leaf-prefix-383-q2-third-neutral-projection.out) ·
[Third neutral continuation](leaf-prefix-383-q2-third-neutral-continuations.out) ·
[Fourth neutral projection](leaf-prefix-383-q2-fourth-neutral-projection.out) ·
[Fourth neutral continuation](leaf-prefix-383-q2-fourth-neutral-continuations.out) ·
[Direct replay ledger](leaf-prefix-383-q2-anchored-charge-rank.out)

Check the pair coverage with `python3 leaf-prefix-383-forced-pairs-audit.py`.
Pass `--rank-checker hard-prefix-383/eight-residue` to rerun the
three direct rank exclusions after compiling the executable as in
the [checker instructions](hard-prefix-383/README.md).

[Direct replay for 71, 127](leaf-prefix-charge-71-127.out) ·
[Zero-charge partition](leaf-prefix-charge-71-127-zero-shards.out) ·
[Direct replay for 47, 383](leaf-prefix-charge-47-383.out) ·
[Direct replay for 127, 8191](leaf-prefix-charge-127-8191.out)

Build `eight-tight` as described in the linked charge replay. Run
from this directory to verify and reproduce the charge exclusions.

~~~sh
python3 leaf-prefix-optional-charge-audit.py --checker hard-prefix-383/eight-tight
~~~

The audit also reads trials from the [per-root first-parent bound](leaf-prefix-open-matching.md).
Pass the executable for that patch under `--open-checker` to reproduce
its successful trials.
