# A deadline for the first charged nonleaf in the 383 lane

For the late \(3^{11}\) Fermat prefix \((23,31,47,127,383)\), suppose every optional leaf has charge zero and exactly two nonleaves \(p<q\) each spend one unit. Then \(p<2^{71}\). If the two charged nonleaves are comparable in the forest, then \(p<2^{70}\).

Delete both upward paths starting at \(p,q\). The kept forest remains downward closed and retains all its leaves, since no ordinary leaf is an ancestor of either charged nonleaf. Neither deleted path contains a fixed contribution to the normalization. The only possible charge remaining beyond the fixed initial contribution is the three units on leaves 23, 47 and 383. The deletion can remove the mandatory early nonpure vertex, so the projection permits its absence. The [bit-68 replay](leaf-prefix-383-q0-charge-deletion-68.out) excludes every three-charge projection with gain in \((2-2^{-68},2)\). The [bit-76 replay](leaf-prefix-383-q0-charge-deletion-76.out) gives a narrower gap and uses the same [patch](leaf-prefix-383-q0-charge-deletion.patch).

A charged label \(x\) is \(2\bmod3\). Its first parent is at least \(4x-1\), since \(2x-1\) is divisible by 3. Every subsequent prime grows by at least the map \(z\mapsto2z-1\). Hence the product of gains on the removed path is at most \(1+3/(2x-1)\). Overlaps can only decrease the removal cost relative to counting both paths. The original deficit is below \(2^{-117}\), so the projection gap requires
\[
2^{-68}<2^{-117}+\frac{6}{2p-1}+\frac{6}{2q-1}.
\]
This gives \(p<2^{71}\). It also gives a bound for \(q\) once \(p\) is known whenever \(6/(2p-1)<2^{-68}-2^{-117}\). For comparable charges, the deleted union is only the upward path from \(p\), so the \(q\)-term drops out and \(p<2^{70}\). [Retained gain window](e11-charged-root-floor.md)

From this directory, prepare and replay an isolated checker.

~~~sh
scratch=$(mktemp -d)
cp hard-prefix-383/eight-residue.cpp "$scratch/charge-deletion.cpp"
patch "$scratch/charge-deletion.cpp" < leaf-prefix-383-q0-charge-deletion.patch
c++ -O3 -std=c++20 "$scratch/charge-deletion.cpp" -lgmpxx -lgmp -o "$scratch/charge-deletion"
E11_OPTIONAL_LEAF_CHARGE=0 E11_NONLEAF_POSITIVE_KIND=1 E11_CHARGE_SCREEN_PARENTS=1 \
  "$scratch/charge-deletion" e11-fermat 68 800000 0 1 0 23 31 47 127 383
~~~

This deadline may be used together with the [four-option eighth-leaf split](leaf-prefix-383-q0-eighth.md).

## Eighth leaf 131071

Once the eighth leaf is prescribed as 131071, the same projection excludes the wider \((2-2^{-55},2)\) interval in 18,169 calls. Both charged upward paths leave that prescribed leaf in place. Substituting \(55\) for \(68\) in the reciprocal inequality gives first charged label \(p<2^{58}\), or \(p<2^{57}\) if the two charges are comparable. The [eighth-specific replay](leaf-prefix-383-q0-charge-deletion-eighth131071-55.out) uses the same patched source.

~~~sh
E11_OPTIONAL_LEAF_CHARGE=0 E11_NONLEAF_POSITIVE_KIND=1 E11_CHARGE_SCREEN_PARENTS=1 \
  "$scratch/charge-deletion" e11-fermat 55 1000000 0 1 0 23 31 47 127 383 131071
~~~

For this eighth leaf, deleting either charged upward path by itself retains at most four charge units. The [four-charge replay](leaf-prefix-383-q0-charge-deletion-eighth131071-cap4-68.out) excludes that projection's \((2-2^{-68},2)\) interval in 521,854 calls. If either charge label \(x\) were at least \(2^{70}\), then its single path loss would be bounded by \(6/(2x-1)\), and \(2^{-117}+6/(2x-1)<2^{-68}\) would put the projected gain inside the excluded interval. Thus **both** positive nonleaves are below \(2^{70}\) in this eighth-leaf lane.

Use the patched source above with its Fermat-initialization charge cap raised from three to four. This change is the only difference from the three-charge projection source.

~~~sh
E11_OPTIONAL_LEAF_CHARGE=0 E11_NONLEAF_POSITIVE_KIND=1 E11_CHARGE_SCREEN_PARENTS=1 \
  "$scratch/charge-deletion-cap4" e11-fermat 68 1800000 0 1 0 23 31 47 127 383 131071
~~~

## Eighth leaf 8191 and ninth leaf 524287

Prescribing these two leaves, the three-charge projection excludes
\((2-2^{-57},2)\). The four-charge projection excludes
\((2-2^{-67},2)\). Each additional prescribed leaf is neutral and
survives deletion of any charged nonleaf's upward path. Thus if
\(p<q\) are the two cost-one nonleaves, then
\[
  2^{-57}<2^{-117}+\frac{6}{2p-1}+\frac{6}{2q-1}.
\]
In particular \(p<2^{60}\). The four-charge projection gives
\(p,q<2^{69}\) by removing either path separately. Neither bound
requires that there be exactly nine leaves in the original forest.
[Three-charge replay](leaf-prefix-383-q0-charge-deletion-ninth524287-cap3-57.out)
[Four-charge replay](leaf-prefix-383-q0-charge-deletion-ninth524287-cap4-67.out)

From the two compiled projection binaries described above, replay as follows.

~~~sh
export E11_OPTIONAL_LEAF_CHARGE=0
export E11_NONLEAF_POSITIVE_KIND=1
export E11_CHARGE_SCREEN_PARENTS=1
"$scratch/charge-deletion" e11-fermat 57 1600000 0 1 0 23 31 47 127 383 8191 524287
"$scratch/charge-deletion-cap4" e11-fermat 67 1600000 0 1 0 23 31 47 127 383 8191 524287
~~~
