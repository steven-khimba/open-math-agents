# Highest charged leaf with first neutral 8191

For \(p=26388279066623\) and \(n=8191\), the parent ledger excludes
comparable charges and proves \(q<2^{62}\). The same path-reinsertion
calculation excludes the successive still-possible bands at gain bits
52, 44, 38, 32 and 30. It chooses the first reinserted children from
the projected slots with the slot above \(p\) excluded, since \(q\)
is incomparable with \(p\). That slot may enter at a later point if
the two paths eventually meet. The five successful replays use
239,238, 263,695, 411,726, 1,286,909 and 1,065,234 nodes. They imply
\(q<2^{32}\), so \(q<p\). The next wider band at bit 28 reached its
1,900,000-node cap.

Below \(2^{32}\), the neutral leaf options are 8191, 131071, 524287
and 2147483647 beyond the prescribed first seven. The charged leaf
\(p\) cannot belong to any subtree below \(q\). In the carrier menu
use all these neutral options as possible atoms, including any that an
individual forest may omit. The menu generation and interval frontier
intersection are the same as for the closed pair in the parent note.
The resulting 13,832 charged nonleaf labels have arity counts 3,215,
5,895, 3,775, 903 and 44 from one through five.

The full search at gap bit 114 with charge arity at least three closes
in 129,083 nodes. Arity two closes in 839,565 nodes. Thus only unary
\(q<2^{32}\) remains in this pair. No condition on the number of
further neutral leaves is used in either run.

Run `python3 audit.py` to regenerate the menu and verify source hashes,
ledger endpoints and arity coverage. Pass `--checker-dir` with the
compiled `nonleaf-charge-compatible-incomparable` and
`leaf-charge-highp26388-carrier` binaries to replay the proved rows.

In the unary remainder, the bit-28 reinsertion test with a single
child for \(q\) closes in 1,505,345 nodes, giving \(q<2^{30}\). The
parent ledger requires a second added neutral leaf in
\(\{131071,524287,2147483647\}\). The two larger options are excluded
with the unary carrier menu in 818,552 and 241,606 nodes respectively,
using the earlier deadline \(q<2^{32}\). The remaining option is
131071. The unary projection replay uses the
`nonleaf-charge-compatible-unary` binary from the parent directory.

With second neutral 131071 retained, the bit-26 and bit-24 unary
reinsertion cases give \(q<2^{26}\) in 1,594,801 and 1,522,670 nodes.
The two cases without M19, distinguished by whether M31 is present,
close in 700,539 and 764,717 nodes, using the earlier deadline
\(q<2^{30}\). Hence 524287 is compulsory as the third added neutral
and the tenth ordinary leaf. The presence of M31 is still optional.

The bit-22 unary reinsertion replay closes in 1,541,097 nodes, so
\(q<2^{24}\) remains. The regenerated menu at this bound contains
425 unary labels in nine distinct least-atom classes. The terminal
searches below retain the compulsory second neutral 131071 and use
slightly weaker deadlines \(2^{28}\) or \(2^{26}\). These scopes
include the entire respective classes at \(2^{24}\), including any
choice of further neutral leaves.

| Least atom | Candidate labels below \(2^{24}\) | Replay deadline exponent | Nodes |
| ---: | ---: | ---: | ---: |
| 11 | 154 | 26 | 828397 |
| 19 | 139 | 26 | 506688 |
| 23 | 43 | 26 | 833275 |
| 31 | 49 | 26 | 385297 |
| 47 | 15 | 28 | 674185 |
| 127 | 5 | 28 | 727928 |
| 383 | 14 | 28 | 245963 |
| 8191 | 4 | 28 | 150584 |
| 524287 | 2 | 28 | 230269 |

This completes the high charged leaf pair. The audit regenerates all
three final menus, verifies their hashes, and checks that every
least-atom class in the smallest menu has a terminal run.
