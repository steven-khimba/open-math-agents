# Charged leaf 51539607551 with first neutral 8191

The parent ledger gives \(q<2^{62}\) and excludes the comparable
shape. The five successful path-reinsertion bands at bits 52, 44,
38, 32 and 30 give \(q<2^{32}\). Above this threshold the full
charged-leaf gain is still handled exactly in the projection. Below
it, \(q<p\), so the charged leaf cannot occur in the subtree of \(q\).
The same finite carrier menus as for the larger charged leaf apply.

The full gain search excludes arity three and higher in 159,240
nodes using the weaker deadline \(q<2^{34}\). It excludes arity two
in 862,861 nodes using \(q<2^{32}\). In the unary scope, the next
neutral cannot be 2147483647 or 524287, closed in 244,378 and 844,131
nodes, leaving 131071. Unary reinsertion at bits 28 and 26 proves
\(q<2^{28}\) in 1,488,953 and 1,881,027 nodes. The two cases after
131071 without 524287, distinguished by whether 2147483647 appears,
close in 717,292 and 782,662 nodes. The third additional neutral is
therefore 524287.

This reduces the search to charged leaf 51539607551, additional
neutrals 8191, 131071 and 524287 at ranks eight through ten, and
one incomparable unary charged nonleaf \(q<2^{28}\), with
arbitrarily many further neutral leaves. `audit.py` checks the
ledger and regenerates the carrier menus. Its optional full replay
uses `leaf-charge-highp-carrier`, `leaf-charge-highp-carrier34`, and
the two path-reinsertion binaries in the sibling and parent folders.

With all three additional neutral leaves retained, unary reinsertion
bits 24 and 22 sharpen the deadline to \(q<2^{24}\), in 1,237,335
and 1,221,672 nodes. The compatible 425 unary labels occupy nine
least-atom classes. The original-gap runs use the wider deadline
\(q<2^{28}\) and close every class in the smaller menu.

| Least atom | Calls |
| ---: | ---: |
| 11 | 695822 |
| 19 | 449842 |
| 23 | 710532 |
| 31 | 323870 |
| 47 | 554133 |
| 127 | 591244 |
| 383 | 186399 |
| 8191 | 112733 |
| 524287 | 234518 |

This completes the pair with charged leaf 51539607551 and first
additional neutral 8191, with any number of further neutral leaves.
