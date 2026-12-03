# Refining the omitted paths in the joint 5-packet search

Take \(q=5\), \(v_2(a)\ge2\), \(v_2(e)=2\), and binary charge
\(w\le180\). The [initial two-packet cutoff](q5-two-packet-cut.md)
leaves 47 charges to test. Refining only the paths above the cutoff
\(2^{14}\), with an outer sieve through \(2^{20}\), excludes
\(w=45\). Partitioning the same search by the exact possible low
core terminals also excludes \(w=20\), leaving 45 charges.
[Path replay](q5-frontier-paths.out) · [Terminal partition replay](q5-frontier-terminals.out)

The binary supplier of ordinary \(3\) has already been deleted.
Apart from the resulting isolated \(3\), every remaining ordinary
label in either packet is \(1\bmod3\). A possible label at most
the outer cutoff must therefore have an eligible complete
descendant subtree. The exact [subtree enumeration](check_complete_isolated_three_cut.py)
finds those labels and their ordinary children by factoring each
shift.

Work in decreasing label order above the small cutoff. For a
label \(p\) up to the outer cutoff, bound the reciprocal sum of
an upward path starting at \(p\) by \(1/p\) plus the largest of
the bounds at known eligible parents or the bound for a first
parent beyond the outer cutoff. The latter is \(2/(Mp-2)\),
where \(M\equiv2\bmod6\) is the smallest positive multiplier
with \(Mp-1\) beyond that cutoff. This follows because an
ordinary parent \(r\) has \(r+1\) even and congruent to \(2\bmod3\).
Once its first possible label is known, doubling of \(r-1\)
bounds the reciprocal sum along the rest of the path.

For a small-cut terminal, take the same maximum over eligible
parents above the small cutoff without including the reciprocal
of the terminal itself. Add the upper path bounds for all eligible
ordinary leaves between the two cutoffs to the generic sieved
leaf sum beyond the outer cutoff. The computation rounds each
reciprocal bound upward on the grid with denominator \(2^{48}\).
The small-cut search can therefore use these bounds at every
candidate without making any finiteness assumption about the
outer remainder. It allows optional parent paths to overlap and
counts them separately, increasing the bound. The inherited root
\(313\) is an actual seed terminal and contributes no path.

## Partition by the small core seed terminals

The [certified list of low core terminals](q5-s2-core-terminal-roots.md)
allows the possible terminal subset to be fixed in a run. Include the
complete forced subtree of each selected terminal and reject any
two with a shared leaf. No terminal selected this way acquires
an omitted ordinary supplier. A different core frontier vertex
must acquire such a supplier. If the remaining core dyadic span
is zero, reject any such frontier. In the zero-span case the
product of the selected terminals, including the seed factor 2,
must equal \(5^e+1\), where \(e\) is the binary charge plus the
charge of the selected core subtrees.

With remaining span \(s\), at most \(s\) core vertices exceed
the small cutoff \(Y\), since each uses at least one dyadic bit.
Their reciprocal sum is at most \(s/(Y+1)\), which can be used
whenever it improves the path bound. The
[search](check_q5_frontier_paths.py) tries every terminal subset
and accepts an unresolved relaxation if any subset survives.
Run \(\texttt{check\_q5\_frontier\_paths.py --core-terminals}\) for
the full partition replay.

## Mandatory binary leaves at charge 21

For each potential first omitted supplier up to the outer cutoff,
compute the roots of its subtree visible at the small cutoff.
They must all be selected frontier vertices of its packet. In
particular they cannot include a declared core seed terminal.
For each selected frontier vertex, take the best path cap among
first omitted suppliers passing this test or beyond the outer
cutoff. This local compatibility test allows independent paths
to overlap and ignores the condition on later omitted suppliers,
so it enlarges the actual available gain.

At \(w=21\), forbidding each of \(7,127,199,499\) in the binary
packet separately empties all four low core-terminal cases.
For a leaf in the binary packet, one of the selected subtrees
must use its leaf bit, so a prohibition is enforced by flagging
that bit in that packet. The four lower-cut searches are exact.
[Replay](q5-mandatory-binary-leaves.out)

The same replay verifies additional required binary leaves at
\(w=33,34,39,40,42,46\). Preassign those leaves to the binary
packet when enumerating possible small core cuts. For each small
core forest, bound the largest binary gain on the complementary
leaf mask by a knapsack over its possible subtrees. Use the
independent outer path cap on every unused leaf. The binary
bound may retain a cut whose binary packet cannot match its
actual gain, which is safe for projecting the possible core
forests. On the core side the compatible frontier paths and
remaining dyadic span still apply.

The resulting projection contains 1,662 candidate core frontiers
at \(w=33\) and 14 at \(w=34\), all with \(313\) as the sole
core seed terminal below \(2^{14}\). Each output row lists the
actual low seed terminals and then the other frontier roots.
Their complete subtrees form the projected core below the
cutoff. [Source](check_q5_projected_core_cuts.py) · [Projected frontiers](q5-projected-core-cuts.out)
