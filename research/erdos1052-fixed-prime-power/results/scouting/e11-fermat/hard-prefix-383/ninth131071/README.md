# Both remaining charges below \(2^{64}\) after ninth leaf 131071

Take the late \(3^{11}\) Fermat case with first nine leaves
\(11,19,23,31,47,127,383,8191,131071\). Suppose all later leaves
are neutral and the other two charges lie at distinct nonleaves
\(p<q\). In either ancestry shape, \(q<2^{64}\).

If \(q\ge2^{64}\), delete its upward path. This preserves \(p\) and all
leaves. The deficit in normalized gain is less than
\(2^{-117}+6/(2^{65}-1)<2^{-62}\). The smaller charged vertex is
below \(2^{71}\) by the [two-path deletion bound](../../leaf-prefix-383-q0-charge-deletion.md).
The resulting forest has exactly one positive nonleaf, with one
unit of charge. The four bit-62 replays search this projected window
with the same depth-15 census of 12,083 positions. Together they
leave 72 possible labels for \(p\). At a feasible projected prefix
the checker records its already selected charge label. Descendants
of that search prefix can only keep the same charge label and so
cannot add another label to the menu. The earlier deduplication is
restricted to work at or beyond the split to preserve the census.

For each projected label the full bit-117 continuation prescribes it
as the smaller charge and requires all of its ordinary descendants.
It also requires \(q\ge2^{64}\), and runs once with comparable and once
with incomparable charges. All 144 continuations prove. Their code
allows all charge labels below \(2^{95}\), a relaxation of the
[certified cutoff](../../e11-charged-root-floor.md).

The [auditor](audit.py) checks all four menus, the exact subtree
factorizations and their primality certificates, and all 144
continuations. To replay from this directory, build both variants
from the shared sources and patches.

~~~sh
scratch=$(mktemp -d)
cp ../eight-residue.cpp "$scratch/menu.cpp"
patch "$scratch/menu.cpp" < ../../leaf-prefix-383-q0-ninth524287-high-charge-menu.patch
patch "$scratch/menu.cpp" < ../../leaf-prefix-383-q0-ninth524287-high-charge-menu-required.patch
patch "$scratch/menu.cpp" < menu-sharded.patch
cp ../eight-charge-deletion-capped.cpp "$scratch/fixed.cpp"
patch "$scratch/fixed.cpp" < ../../leaf-prefix-383-q0-ninth524287-high-charge-fixed.patch
patch "$scratch/fixed.cpp" < fixed-ancestries.patch
c++ -O3 -std=c++20 "$scratch/menu.cpp" -lgmpxx -lgmp -o "$scratch/menu"
c++ -O3 -std=c++20 "$scratch/fixed.cpp" -lgmpxx -lgmp -o "$scratch/fixed"
python3 audit.py --checker-dir "$scratch"
~~~

## The incomparable tenth leaf

The [comparable-charge certificate](../../leaf-prefix-383-q0-ninth131071-comparable.md)
excludes that ancestry altogether. For incomparable charges, if the
tenth ordinary leaf is absent or has Mersenne exponent at least 89,
delete all the omitted leaves' upward paths. All deleted labels exceed
\(2^{88}\), so the projection retains both charges, the mandatory
early nonpure vertex, the nine prescribed leaves, and the original
incomparable shape. The removed gain is at most \(6\cdot2^{-89}\) by
the [path estimate](../../leaf-prefix-383-q0-ninth524287-tenth.md).
Together with the inherited deficit below \(2^{-117}\), this gives
the bit-86 window. Four [exact-nine shards](exact-nine86.out) close
that window at the certified charge ceiling \(2^{64}\), with a shared
depth-15 census of 60,802 and 8,993,203 calls in total. The only possible
tenth leaves are 524287, 2147483647 and 2305843009213693951.

For numerical replay of the projection, build the exact-nine binary
as in the [preceding ninth-leaf proof](../../leaf-prefix-383-q0-ninth524287-tenth.md)
and pass its path to `python3 audit.py --exact-checker`.

The [direct tenth-leaf ledger](tenth-direct.out) excludes 2147483647 and
2305843009213693951 at bit 117. Their four-shard depth-15 censuses are
54,190 and 53,907, and their totals are 10,538,902 and 9,519,399 calls,
respectively. The continuations allow arbitrary later neutral leaves.
Build the direct binary from the same preceding proof and pass its path
under `--direct-checker` to replay both exclusions. Independent ceiling
certificates give \(q<2^{52}\) for the continuations with these tenth
leaves. [Tenth leaf 2147483647](tenth2147483647/README.md) ·
[Tenth leaf 2305843009213693951](tenth2305843009213693951/README.md)
