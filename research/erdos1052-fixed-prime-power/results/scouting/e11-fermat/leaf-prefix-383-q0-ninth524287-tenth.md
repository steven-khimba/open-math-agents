# The tenth leaf after ninth leaf 524287

Take the late \(3^{11}\) Fermat prefix \((23,31,47,127,383)\), eighth
leaf 8191 and ninth leaf 524287. Suppose every later leaf is neutral
and the two charged nonleaves are incomparable and each spend one
unit of charge. Then the tenth leaf is \(2147483647\) or
\(2305843009213693951\).

Both charged nonleaves have labels below \(2^{48}\) by the
[separate charge certificates](leaf-prefix-383-q0-ninth524287-high-charge.md).
Suppose the first omitted leaf has Mersenne exponent at least 89,
or there is no tenth leaf. Deleting the upward paths of all omitted
leaves preserves both charged vertices, their incomparability, the
nine prescribed leaves, and the required nonpure vertex below
\(2^{64}\). All deleted labels exceed \(2^{88}\). The loss of gain
is at most \(4\sum_{k\ge89,\ k\ \mathrm{odd}}(2^k-2)^{-1}
\le6\cdot2^{-89}\). The retained gain is therefore in
\((2-2^{-86},2)\), since the inherited deficit is below \(2^{-117}\).

The [bit-86 exact-nine projection](leaf-prefix-383-q0-ninth524287-tenth-projection.out)
excludes that window with both charges and the early nonpure vertex
required. It also retains their actual incomparable shape, the label
ceiling \(2^{48}\), and the bit-57 reciprocal inequality on their
labels. The four depth-15 shards each traverse the same
78,844 calls at the split depth and each continues one residue class
of the ordinal modulo four. Their total is 7,847,851 calls.

The next possible neutral leaf must have a Mersenne prime exponent
between 19 and 89, with both endpoints excluded. The exact
Lucas–Lehmer check in the auditor gives exponents 31 and 61,
which yield the two displayed labels.

## Replay

The [floor patch](leaf-prefix-383-q0-ninth524287-tenth-floor.patch)
adds a lower-gain check for unspent charges to the capped
continuation checker. At each cut, any still-owed positive
nonleaf below the certified ceiling \(H\) contributes at least
\(1+1/(H-1)\) to the gain. It is distinct from all still-owed
prescribed leaves. If the rounded lower gain for these required
vertices reaches 2 the continuation is impossible. The patch also
widens the candidate enumeration windows once all prescribed leaves
are present. The same candidate-generation rule covers each larger
window. The [exact-nine patch](leaf-prefix-383-q0-ninth524287-tenth-exact-nine.patch)
excludes optional leaves and removes their tail allowance while
keeping all other completion conditions.

From this directory, compile both variants, then run the
[auditor](leaf-prefix-383-q0-ninth524287-tenth-audit.py).

~~~sh
scratch=$(mktemp -d)
cp hard-prefix-383/eight-charge-deletion-capped.cpp "$scratch/eight-required-charge-floor.cpp"
patch "$scratch/eight-required-charge-floor.cpp" < leaf-prefix-383-q0-ninth524287-tenth-floor.patch
cp "$scratch/eight-required-charge-floor.cpp" "$scratch/charge-floor-exact-nine.cpp"
patch "$scratch/charge-floor-exact-nine.cpp" < leaf-prefix-383-q0-ninth524287-tenth-exact-nine.patch
c++ -O3 -std=c++20 "$scratch/eight-required-charge-floor.cpp" -lgmpxx -lgmp -o "$scratch/direct"
c++ -O3 -std=c++20 "$scratch/charge-floor-exact-nine.cpp" -lgmpxx -lgmp -o "$scratch/exact-nine"
python3 leaf-prefix-383-q0-ninth524287-tenth-audit.py --checker-dir "$scratch"
~~~

## Tenth-leaf continuations

The [direct shard replay](leaf-prefix-383-q0-ninth524287-tenth-direct-shards.out)
excludes tenth leaf 2147483647 at the original bit-117 window.
Its four shards share a depth-15 census of 74,427 and use
8,954,043 calls in total. The continuation allows arbitrary later
neutral leaves. The same auditor checks this certificate in addition
to the exact-nine projection.

The same direct replay excludes tenth leaf \(2305843009213693951\).
Its four shards share a depth-15 census of 74,187 and use 8,182,221
calls. This closes both tenth-leaf options and hence the entire
incomparable branch with ninth leaf 524287 and no later charged
leaf.
