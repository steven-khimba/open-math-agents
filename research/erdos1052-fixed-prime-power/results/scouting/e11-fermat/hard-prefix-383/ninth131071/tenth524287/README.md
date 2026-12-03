# Both charged labels below \(2^{58}\) at tenth leaf 524287

This is the remaining tenth leaf in the case with ninth leaf 131071,
two incomparable positively charged nonleaves \(p<q\), and neutral
later leaves. The [ninth-leaf certificate](../README.md) gives
\(q<2^{64}\).

For \(q\ge2^h\), delete its upward path. The smaller charge and all
ordinary leaves remain. The deletion cost plus the inherited deficit
is less than \(2^{-117}+6/(2^{h+1}-1)<2^{-(h-2)}\). Thus a projected
menu can use bit \(h-2\) to enumerate the possible \(p\) values. Each
menu has four depth-15 shards sharing the census 8,985.

The bit-58 menu has 129 labels. At each label the full continuation
requires its actual descendant closure and \(2^{60}\le q<2^{64}\).
All 129 prove. The bit-56 menu has 213 labels, of which 189 are
below the new ceiling \(2^{60}\). All 189 continuations for
\(2^{58}\le q<2^{60}\) prove. Thus both charged labels are below
\(2^{58}\). The continuations allow arbitrary later neutral leaves.

Run the [auditor](audit.py) to verify the exact gain receipts, factor
and primality certificates, and full continuation coverage. For
numerical replay, build the two sources described in the parent
directory. Apply `menu-ceiling64.patch` to its built menu source,
compile that variant as `menu64`, and keep the parent fixed
continuation executable named `fixed`. Pass their directory under
`--checker-dir`.
