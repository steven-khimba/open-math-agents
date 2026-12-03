# Exact-ten projection, shard one

This covers one of four disjoint depth-15 shards of the bit-86
exact-ten projection with prescribed tenth leaf 524287. All
continuations have exactly ten leaves. The gain interval is
\((2-2^{-86},2)\), with two incomparable cost-one charged nonleaves.

The initial replay reached 10,138 positions, completing all assigned
ordinals strictly below 10,137. The [first resume](first-resume.out)
kept the same split census, skipped only those positions and deferred
67 ordinals. The [late resume](late-resume.out) reran those 67 at
ceiling \(2^{54}\) inside the split and closed 66, taking 2,622,940
nodes including the one capped position. The [last-ordinal replay](last-ordinal.out)
closed ordinal 14,409 after 278,497 position nodes. Both later passes
reported the same 49,215-position census.

The [scoped ceiling patch](../exact-ten-late-ceiling.patch) leaves all
checks before depth 15 unchanged for this replay. At an assigned
position, it rejects any previously selected charge label at least
\(2^{54}\), then temporarily tightens the charge ceiling for the
entire position. Previously selected charge labels are recognizable
by their residue 2 modulo 3 at that size, since all prescribed charged
leaves are much smaller and later leaves are neutral. Restoring the
original ceiling on return or exception preserves later split positions.

The [auditor](audit.py) checks exactly which positions each pass
covers. For numerical replay, pass `--checker-dir` with the original
exact-ten executable named `baseline`, the distinct-origin variant
named `origins`, and the latter source with the scoped ceiling patch
applied and compiled as `late`.
