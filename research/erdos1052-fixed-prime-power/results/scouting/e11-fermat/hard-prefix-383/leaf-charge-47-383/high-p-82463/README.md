# Charged leaf 824633720831 with first neutral 8191

The parent ledger gives \(q<2^{66}\) and excludes the comparable
shape. The five successful path-reinsertion bands at bits 56, 48,
40, 34 and 30 give \(q<2^{32}\). The same carrier menus as for the
other high charged leaves apply because \(q<p\). At the original
gain gap, arity three or higher closes in 130,302 nodes and binary
\(q\) closes in 851,753 nodes.

For unary \(q\), the second added neutral labels 2147483647 and
524287 are excluded in 242,732 and 829,019 nodes. Thus 131071 is
required. Unary reinsertion at bits 28 and 26 proves \(q<2^{28}\).
The two cases after 131071 without 524287, distinguished by whether
2147483647 appears, close in 683,941 and 744,328 nodes. Thus 524287
is the third added neutral. With 131071 retained, the bit-24 and
bit-22 unary bands sharpen the deadline to \(q<2^{24}\).

The 425 unary labels in the final menu split into nine least-atom
classes. All original-gap replays retain 8191, 131071 and 524287 and
permit arbitrary further neutral leaves.

| Least atom | Nodes |
| ---: | ---: |
| 11 | 633154 |
| 19 | 380045 |
| 23 | 660380 |
| 31 | 272794 |
| 47 | 529227 |
| 127 | 546322 |
| 383 | 119698 |
| 8191 | 86616 |
| 524287 | 171124 |

This completes the pair with charged leaf 824633720831 and first
additional neutral 8191. `audit.py` checks the ledger and regenerates
the carrier menus. Its optional full replay uses the same generic
carrier and path-reinsertion binaries as the sibling pair with
charged leaf 51539607551.
