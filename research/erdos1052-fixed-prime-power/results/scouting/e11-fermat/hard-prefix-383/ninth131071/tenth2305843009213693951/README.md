# Charge ceiling with tenth leaf 2305843009213693951

Take the late \(3^{11}\) Fermat case with first ten ordinary leaves
\(11,19,23,31,47,127,383,8191,131071,2^{61}-1\). Suppose all later
leaves are neutral and the only other charges are at incomparable
nonleaves \(p<q\), each of cost one. Then \(q<2^{52}\).
Arbitrarily many later neutral leaves are allowed.

The [ninth-leaf ceiling](../README.md) gives \(q<2^{64}\). If
\(q\ge2^{52}\), delete its upward path. This preserves \(p\) and all
leaves. The deficit in normalized gain is less than
\[
  2^{-117}+\frac{6}{2^{53}-1}<2^{-50}.
\]
The proof uses the same [path estimate and continuation method](../tenth2147483647/README.md)
as for tenth leaf \(2^{31}-1\).

The four bit-50 projected menus take 719,662 nodes over a common
9,569-position depth-15 census and give 73 possible labels for \(p\).
Of these labels, 67 are below the inherited ceiling \(2^{64}\).
Each corresponding bit-117 continuation fixes the ordinary subtree
of \(p\) and requires \(2^{52}\le q<2^{64}\). All 67 close in
1,329,060 nodes total.

The [auditor](audit.py) checks the menu and continuation receipts and
verifies the successor factorizations with recursive primality certificates.
Build the same `menu` and `fixed` variants as in the
[ninth-leaf replay](../README.md), then run
`python3 audit.py --checker-dir "$scratch"` from this directory.
The shorter `python3 audit.py` audits the saved receipts and
certificates.
