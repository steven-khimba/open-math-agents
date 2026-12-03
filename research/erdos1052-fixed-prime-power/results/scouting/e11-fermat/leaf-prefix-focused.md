# Nested replay for \((23,31,47,191,383)\)

The [eighth-leaf audit](leaf-prefix-eighth.md) leaves 6143, 8191 and
131071 as the possible eighth leaves of this first-seven prefix.
Successive projections onto exactly eight or more leaves bound the
next leaf just as in the seventh-leaf proof. The focused audit starts
from those three eighth choices and recursively tests coverage. A
completed continuation closes the entire subtree at its prefix. A
projection closes it only when every required next label is closed.
[Continuation evidence](leaf-prefix-focused.out) · [Coverage audit](leaf-prefix-focused-audit.py)

The continuation at \((23,31,47,191,383,8191,131071,524287)\)
is partitioned at depth fifteen. The corrected checker counts 10,311
calls at that depth and excludes all twelve shards in 8,801,238 nodes.
All three eighth-leaf continuations therefore close. With the other
seventh leaves already excluded, this proves that the entire first-six
prefix \((23,31,47,191)\) is impossible. [Shard output](leaf-prefix-focused-shards.out)

## A sharper upper bound after the first neutral parent

The matching test approximates the gain from the first shared parent
of a subset of the current open roots. Suppose that parent is known
to be at least \(L\) but less than \(16L\), and the remaining unreserved
charge is zero. Its least possible label in the subset is \(p\).
For the path above \(p\), the next parent either has shift \(2^k p\)
for some \(k\ge1\), or uses another ordinary child. Such a child has
label at least 11 because the smaller available prime 5 was already
consumed by 19. Thus a mixed parent is at least \(22p-1\). Screen the
unary labels below that point, and let \(s\) be the smaller of the
first surviving candidate and \(22p-1\). The whole path from \(p\) has
gain at most
\[
  \frac{p+1}{p}\left(1+\frac{2}{s-1}\right).
\]
For any later possible first label \(p'\) of the same subset,
\(p'\ge2p+1\). The original telescoping cap at \(p'\) is therefore
at most \(1+1/p\), already covered by the displayed estimate.
For a singleton keep the large-parent fallback as an independent
possibility and take the maximum of its original cap and the improved
small-parent cap. The large parent can include an ordinary child that
has yet to enter the cut. In that case its shift need not be a dyadic
multiple of the small parent's shift.

Some runs use the [tightened target](e11-charged-root-floor.md).
The proof and replay patches are linked below.
[Neutral-parent patch](leaf-prefix-deep-second-parent.patch) ·
[Deep projection patch](leaf-prefix-projection-deep.patch) ·
[Budgeted projection patch](leaf-prefix-projection-budget.patch)

Build the regular `projection` and `deep` sources as described in the
[eighth-leaf replay](leaf-prefix-eighth.md). Each linked patch applies
to a fresh copy. The first patch uses `deep.cpp`, and the other two use
`projection.cpp`. With no executable arguments, the following verifies
the saved ledgers and reports the uncovered prefixes.

~~~sh
python3 leaf-prefix-focused-audit.py
~~~
