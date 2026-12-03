# Bounding the seventh leaf in the remaining Fermat prefixes

For each of the nine first-six prefixes left after the first two
complete shard replays, an exact-six search excludes a normalized gain
in \((2-2^{-b},2)\). The search fixes the first six leaves, allows any
unused charge, and allows continuations with no early merge or charged
nonleaf. The nine certificates use \(b=47,49,54\).
[Exact-six ledger](leaf-prefix-six.out) · [Exact-six patch](leaf-prefix-six.patch)

Suppose a full retained forest realizes one of the prefixes. Remove
the entire upward path from each leaf after the sixth. Every remaining
vertex retains all its children. The first six leaves remain, because
the removed paths start at larger labels. The resulting exact-six
forest still satisfies the inherited charged-label cutoff and its gain
is below 2. Thus the original forest has at least seven leaves.

Let \(j\) be the charge left after the first six leaves, and let
\(H(L,j)\) be the summed reciprocal cap for leaves above \(L\) from the
screened Mersenne tail and charged-leaf knapsack. The gain lost when
removing the paths is at most twice their log-gain, hence at most
\(4\sum 1/(p-1)\) over the removed leaves \(p\). A path counted several
times only enlarges the bound. If the seventh leaf were above \(L\),
the exact-six gain would be above \(2-2^{-b}\) whenever
\[
  2^{-95}+4\frac{L}{L-1}H(L,j)<2^{-b}.
\]
For an individual seventh candidate \(p\) of charge \(c\), reserve its
own term \(4/(p-1)\) and use the smaller tail budget \(j-c\) above \(p\).
The multiplier for converting those later reciprocals to \(1/(q-1)\)
is at most \((p+1)/p\). Charge used by internal vertices is allowed to
remain in the leaf budget, which can only enlarge the upper bound.
The resulting list has 168 first-seven prefixes across the nine rows,
and every candidate label is below \(2^{47}\).
[Menu and audit](leaf-prefix-seventh-menu.out) · [Audit source](leaf-prefix-seventh-audit.py)

## Replaying individual seventh leaves

The continuation checker can fix the seventh label while allowing
arbitrarily many later leaves, and it uses a sharper cutoff \(2^{92}\)
for positive-charge vertices. Indeed a charged label \(p\) is
\(2\bmod3\), so its smallest candidate parent \(2p-1\) is composite.
Any actual parent has label at least \(4p-1\), and the telescoping path
cap from \(p\) is \(1+3/(2p-1)\). Removing that path from the retained
forest loses normalized gain at most \(6/(2p-1)\). If \(p\ge2^{92}\), then
\(2^{-95}+6/(2p-1)<2^{-90}\). The new forest is therefore in the
inherited cap-four exclusion interval and keeps the mandatory leaves
5 and 11. This proves the smaller cutoff using the existing cap-four
certificate. [Cap-four source and scope](../fermat-e11-reserved-cuts.md)

Apply the [seventh-leaf patch](leaf-prefix-seven.patch) to the
mandatory-leaf checker. Pass the four extra prescribed leaf labels
followed by the seventh label. A prefix is eliminated only when every
option in its menu has been excluded by a complete continuation replay.
[Continuation output](leaf-prefix-seventh-continuations.out) ·
[1.6 million-node retries](leaf-prefix-seventh-retry-1600k.out) ·
[2.2 million-node retries](leaf-prefix-seventh-retry-2200k.out)

Run the menu and continuation audit from this directory. The two
executable arguments also replay all successful entries. To build them,
start with the `events.cpp` from the [event replay](leaf-prefix-shared-parent.md).

~~~sh
cp events.cpp mandatory.cpp
patch mandatory.cpp < leaf-prefix-mandatory.patch
cp mandatory.cpp six.cpp
patch six.cpp < leaf-prefix-six.patch
c++ -O3 -std=c++20 six.cpp -lgmpxx -lgmp -o six
cp mandatory.cpp seven.cpp
patch seven.cpp < leaf-prefix-seven.patch
c++ -O3 -std=c++20 seven.cpp -lgmpxx -lgmp -o seven
python3 leaf-prefix-seventh-audit.py --checker ./six \
  --continuations leaf-prefix-seventh-continuations.out --seven-checker ./seven \
  --retry leaf-prefix-seventh-retry-1600k.out 1600000 \
  --retry leaf-prefix-seventh-retry-2200k.out 2200000
~~~
