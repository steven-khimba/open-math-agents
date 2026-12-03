# Closing seventh label 131071 of the prefix (23,31,127,383)

The exact-seven gap of radius \(2^{-58}\) gives a finite eighth-leaf
menu. The direct continuation ledgers leave only eighth label 524287.
The two prescribed added leaves are neutral and leave a total charge
budget of three. Partition by the charge \(j\in\{0,1,2,3\}\) spent on
optional later leaves. The search reserves unspent leaf charge before
placing nonleaves. A subset-sum calculation checks that the eligible
leaf labels can reach the remaining required charge.

For cutoff \(L\) and smallest open slot \(s\), every first parent with
an unseen ordinary child is at least \(2sL-1\). Hence below
\(\min(32,2s)L-1\) a parent of an open slot has children entirely among
the open slots. The test partitions them into disjoint possible first
parent groups and charges each group's 3-valuation against the budget.
The tail estimates also allow each slot to use a large parent, including
when that same slot could have used a small parent. The upper path cap
at a small parent uses the first screened successor below \(22p-1\),
where all such successors must be unary. A later parent of the same
exact subset with the same charge is at least \(2p+1\), so its generic
path factor is no greater than the small parent's own gain.

The three positive charge classes close in single runs. The zero class
closes in all eight shards of a 1,555-call partition at depth eleven.
Build and run the exact charge replay from this directory.

~~~sh
c++ -O3 -std=c++20 eight-tight.cpp -lgmpxx -lgmp -o eight-tight
python3 audit.py --checker ./eight-tight
~~~

## Seventh label 6143

The exact-seven gap of radius \(2^{-55}\) forces the eighth label to lie
in a menu of thirteen. Ten direct replays exclude their labels, and
the continuation certificate excludes the remaining labels 8191,
131071 and 524287. Thus the first-seven prefix
\((23,31,127,383,6143)\) is excluded.

The three prescribed charged leaves 23, 383 and 6143 each spend one
unit, leaving two charge units. Divide these between optional leaves
and nonleaves. If both units go to one category, it has either one
positive charge of size two or two of size one. This is the partition
used by the pattern checker.

The sparse matcher uses the same candidate parent groups, with the
same large-parent fallback, as the dense matcher described above. It
computes only the remaining-slot masks reachable from the full set.
The residue-screened retries discard generic first parents only when
their charge is unavailable or they are certified composite. The screen
begins at the depth of the audited frontier, so it leaves the preceding
ordinal census unchanged.

The final branch has exactly two charge-one nonleaves. Their first
vertex stays in a marked open component as its parents are selected.
The second lies above the first exactly when it uses that component.
This gives two disjoint shape cases. In the incomparable case, the
marked component cannot have a charged parent later. The tighter
matching and suffix bounds use this restriction.

The depth-fourteen frontier continues past a local node cap by restoring
the branch state and recording that ordinal as deferred. A completed
certificate visits all ancestors, verifies the full ordinal census,
and excludes each deferred call separately. The three nested cases
use independent depth-twenty censuses. All frontiers close.

Run the [certificate verifier](audit-hard-prefix-383-6143.py) from this
directory. The global option checks the surrounding ledgers and reports
the residual after applying this exclusion.

~~~sh
python3 audit-hard-prefix-383-6143.py --global
~~~

For numerical replay, compile each executable with the source of the
same stem. The replay driver checks the terminal outputs, the frontier
receipts, and the original and resumed ordinal coverage.

~~~sh
for name in projection-deep eight eight-tight eight-pattern eight-sparse \
  eight-ordinal eight-sparse-ordinal eight-residue eight-charge-shape \
  eight-charge-shape-strong eight-marked; do
  c++ -O3 -std=c++20 "$name.cpp" -lgmpxx -lgmp -o "$name" || exit 1
done
python3 audit-hard-prefix-383-6143.py --checker-dir . --global
~~~
