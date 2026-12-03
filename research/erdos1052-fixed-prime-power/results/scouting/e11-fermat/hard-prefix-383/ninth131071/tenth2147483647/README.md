# Charge ceilings with tenth leaf 2147483647

In the late \(3^{11}\) Fermat case with first ten ordinary leaves
\(11,19,23,31,47,127,383,8191,131071,2147483647\), suppose every later
leaf is neutral and the only other charges are at incomparable
nonleaves \(p<q\), each of cost one. Then \(q<2^{52}\).
Arbitrarily many later neutral leaves are allowed.

The [ninth-leaf ceiling](../README.md) starts the descent with
\(q<2^{64}\). To exclude a band \(2^{b+2}\le q<2^h\), delete the upward
path beginning at \(q\). All prescribed leaves survive, as does
\(p\), by incomparability. The [path deletion estimate](../../../leaf-prefix-383-q0-charge-deletion.md)
puts the projection within
\[
  2^{-117}+\frac{6}{2^{b+3}-1}<2^{-b}
\]
of 2. There remains exactly one charged nonleaf. The four bit-\(b\)
menu shards retain every possible label of that charge. For each menu
label \(p<2^h\), its ordinary descendants are forced by the complete
factorizations of their successors. The full continuation then fixes
these labels, returns to the original bit-117 window, and requires
\(2^{b+2}\le q<2^h\). Every continuation closes.

| Charge band | Projection width | Menu labels | Fixed continuations | Projection nodes | Continuation nodes |
| --- | ---: | ---: | ---: | ---: | ---: |
| \([2^{62},2^{64})\) | \(2^{-60}\) | 16 | 6 | 938,054 | 120,313 |
| \([2^{58},2^{62})\) | \(2^{-56}\) | 46 | 15 | 910,107 | 501,494 |
| \([2^{52},2^{58})\) | \(2^{-50}\) | 147 | 87 | 826,662 | 1,737,725 |

The [auditor](audit.py) checks every menu shard, fixed continuation,
and factorization with recursive primality certificates. Build the
same `menu` and `fixed` variants as in the [ninth-leaf replay](../README.md),
then run `python3 audit.py --checker-dir "$scratch"` from this directory.
The shorter `python3 audit.py` audits the saved receipts and
certificates.
