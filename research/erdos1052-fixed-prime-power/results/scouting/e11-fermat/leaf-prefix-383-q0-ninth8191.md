# Ninth-leaf options after 8191 in the zero-charge case

Assume the first eight retained leaves are
\(11,19,23,31,47,127,383,8191\) and all optional leaves are
neutral. The two remaining charges are each paid by a nonleaf.
The ninth leaf must be one of
\(131071,524287,2147483647,2305843009213693951\).

Suppose all omitted leaves have exponents at least 89 in
their Mersenne expressions, or that there is no ninth leaf.
Delete each omitted leaf's upward path. Their labels all
exceed \(2^{88}\). The mandatory nonpure vertex below \(2^{64}\)
and the first charged nonleaf below \(2^{71}\) survive. Neither
their labels nor any of their ordinary children can be on a
deleted path. The projected forest retains the eight prescribed
leaves and spends at least one of the nonleaf charges.
[First charged nonleaf bound](leaf-prefix-383-q0-charge-deletion.md)

The deleted paths cost at most
\(4\sum_{k\ge89,\ k\ \mathrm{odd}}(2^k-2)^{-1}\le6\cdot2^{-89}\)
in gain. With the original deficit below \(2^{-117}\), the
projected gain would lie in \((2-2^{-86},2)\). The
[five-charge exact-eight replay](leaf-prefix-383-q0-ninth8191-projection.out)
excludes this window in 2,701,497 calls. Its
[source](hard-prefix-383/exact-eight-high.cpp) allows one or both
nonleaf charges to survive. Lucas–Lehmer gives the stated menu
from the prime exponents strictly between 13 and 89.

Use the [continuation auditor](leaf-prefix-383-q0-eighth-audit.py)
to check the comparable and incomparable charge searches for
each ninth label. Each expects the original bit-117 window
and the bit-68 bound from charge deletion.

The four-charge exact-nine searches with ninth leaf 131071 or
524287 also exclude bit 86. Their tenth-leaf menus have the
same exponent cutoff and the appropriate lower label. The
auditor uses these menus for full exclusions only after the
corresponding five-charge projection is certified.
[Four-charge exact-nine replays](leaf-prefix-383-q0-tenth-projection-cap4.out)
