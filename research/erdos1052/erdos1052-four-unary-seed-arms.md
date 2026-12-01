# Fixed transfers with four unary seed arms

Fix an odd total binary transfer \(T\). Suppose the binary simple
forest has at most four seed roots, each simple tree is a unary
path, and repeated odd transfer within the forest occurs only at
its terminals. If \(T\) has no proper divisor of the form
\(2^b+1\) with \(b\) a power of two, there are only finitely many
unitary perfect numbers with these properties. In particular this
holds for every fixed prime transfer, with no bound on arm lengths.

Let \(D\mid T\) be the direct repeated part of \(2^a+1\). A unary
arm with terminal successor \(v+1=2^u d\) is a pure prime path from
anchor \(d\mid T\). The anchors thus range over a fixed finite set
of odd numbers. Fix them and \(D\) on a subsequence of any proposed
infinite family. With at most three roots, the
[fixed odd seed theorem](erdos1052-three-moving-pure-roots.md) and
the corresponding one- and two-root statements bound \(a\). The
[residual enumeration](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite)
then bounds the full solution. With four roots the same reasoning
applies if any one root is bounded, by absorbing that fixed root
into \(D\). It suffices to consider four growing roots.

## The direct factor in a growing family

There cannot be four growing roots at \(D=1\). If \(a\) is odd,
one is 3. If \(a\) is even, one root is \(2\bmod3\) since the seed
has that residue. Its order for 2 makes it \(1\bmod4\), so its last
edge has cost one and its predecessor is \(0\bmod3\). The
predecessor is necessarily prime 3 or the fixed original anchor,
making that root bounded as well.

Write \(a=bm\) with \(b\) a power of two and \(m\) odd. If \(m\)
is composite, choose a proper divisor \(d\ge\sqrt m\). The factors
\(2^{bd}+1\) and \((2^{bm}+1)/(2^{bd}+1)\) both grow as \(a\)
grows. Allocate prime copies from \(D\) and the four endpoints to
these two factors. Each factor requires at least two endpoint
copies, by the [single-root layer obstruction](erdos1052-charged-layer-count.md#a-single-root-cannot-absorb-a-growing-layer).
Thus \(2^{bd}+1\) is a fixed divisor of \(D\) times two pure
endpoints on a subsequence. This contradicts
[two-root finiteness with arbitrary odd anchors](erdos1052-fixed-seed-odd-anchors.md).
If \(m\) is prime and \(b\) grows, the same argument applies after
splitting off \(2^b+1\). The case \(m=1\) has bounded \(a\), as the
order of 2 modulo any prime dividing \(D>1\) fixes \(b\).

The remaining case is fixed \(b\) and growing prime \(m\). The roots
have order \(2bm\) for 2, since their sizes rule out the order
\(2b\) of a divisor of \(2^b+1\). Hence all roots are \(1\bmod m\).
Reduction of \(D\prod P_i=2^{bm}+1\) modulo \(m\) gives
\(D\equiv2^b+1\pmod m\), and therefore \(D=2^b+1\).

By hypothesis this Fermat factor cannot be a proper divisor of \(T\).
If it equals \(T\), the [total Fermat transfer theorem](erdos1052-direct-fermat-pure-forest.md#exact-total-fermat-transfer-forces-the-empty-forest)
forces an empty forest for \(b\ge8\). For \(b=1,2,4\), the
[small-transfer classification](erdos1052-compressed-suppliers.md#exact-searches-on-the-binary-forest)
already gives finiteness. This eliminates the proposed growing family.
