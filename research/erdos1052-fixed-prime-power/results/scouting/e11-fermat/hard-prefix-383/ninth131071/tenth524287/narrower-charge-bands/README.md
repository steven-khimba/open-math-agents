# Both charged labels below \(2^{50}\) at tenth leaf 524287

The scope is the late \(3^{11}\) Fermat case with first ten ordinary
leaves \(11,19,23,31,47,127,383,8191,131071,524287\), all later leaves
neutral, and exactly two incomparable charged nonleaves \(p<q\).
Each nonleaf spends one unit. The [preceding bands](../README.md) give
\(q<2^{58}\).

If \(q\ge2^{54}\), remove its upward path. The resulting forest still
contains \(p\) and all ten prescribed leaves. The deficit in normalized
gain is less than
\[
  2^{-117}+\frac{6}{2^{55}-1}<2^{-52}.
\]
The four bit-52 menu shards visit 2,539,355 nodes over a common 8,985
split positions and leave 705 possible labels for \(p\), of which 541
lie below \(2^{58}\). All 541 fixed continuations close in 30,238,231 nodes, using each
compulsory subtree and the full bit-117 window. Thus \(q<2^{54}\).

When \(p\ge2^{54}\), removing the upward path from \(p\) preserves
\(q\) and all prescribed leaves, with the same bound on the deficit.
Hence \(q\) also lies in the same bit-52 menu. The
[two-sided fixed patch](fixed-two-sided.patch) applies this second
restriction only for those \(p\). It also includes the gain from the
still unselected \(q\) at the inherited ceiling as a lower bound.
The compulsory subtree and owed prescribed leaves are disjoint from
\(q\), so this last gain is counted once.

To replay, build the original `menu64` and `fixed` sources from the
[preceding bands](../README.md) and apply `fixed-two-sided.patch` to
the fixed source. Compile the resulting source as `fixed-two-sided`.
The [auditor](audit.py) checks successor factorizations with recursive
primality certificates, the four menu shards and every fixed
continuation. It also regenerates the second-charge menu.

~~~sh
python3 audit.py --checker-dir "$scratch"
~~~

The same argument for \(2^{50}\le q<2^{54}\) uses loss below
\(2^{-117}+6/(2^{51}-1)<2^{-48}\). The bit-48 projection has 2,165
labels, of which 1,249 are below \(2^{54}\). Its four menus take
1,920,461 nodes and all 1,249 full fixed continuations close in
56,326,882 nodes. This gives \(q<2^{50}\). The second-charge menu
applies when \(p\ge2^{50}\), by deleting its path and retaining \(q\).
`python3 audit.py --bits 48` checks this band. Add
`--checker-dir "$scratch"` to replay it numerically.

A [separate eleventh-leaf experiment](incomparable-origins.md) uses
distinct origins for the two charged nonleaves at each search cut.

The [exact-ten shard-one audit](exact-ten-shard1/README.md) independently
closes one of the four projection shards after the scoped charge descent.
