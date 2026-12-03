# Tight separation margins from one pure-chain sweep

The interleaved pure-chain sweep optionally records the numerator of
each strict pruning comparison. If a positive rational gap is \(a/b\)
and \(b<2^D\), the gap exceeds
\[
  2^{\,\operatorname{bitlen}(a)-1-D}.
\]
Here \(D\) can be the sum of the bit lengths of the denominator
factors. Taking a common lower bound for all comparisons in the
finite rejection tree certifies a neighborhood of the target in a
single sweep.

Use the notation of the [interleaved sweep](pure-chain-interleaved-gains.md).
For the comparison to a target endpoint \(A/B\), the exact positive
numerator and denominator of the relevant difference are as follows.

| Pruned region | Positive gap numerator | Gap denominator |
|---|---:|---:|
| Minimum \(N/H\) exceeds the upper endpoint | \(NB-HA\) | \(BH\) |
| The upper gain bound \(NS/[L(S-U)]\) is below the lower endpoint | \(LA(S-U)-NBS\) | \(BL(S-U)\) |
| Taking a proposed next prime \(p\) exceeds the upper endpoint | \(NB-p(HA-NB)\) | \(BHp\) |

In the last row, \(N\) and \(H\) are the values before skipping any
digits and \(p\) is the largest skipped label. During a chain of
no-mark skips, \(N/H\) stays invariant. Smaller skipped labels have
a larger prohibited minimum \(N(1+1/p)/H\), so bounding the single
largest skipped label suffices for the skipped decisions at that
state. All three rows use strict comparisons. The same rejection tree
therefore excludes the closed target interval and its extension by
the recorded open radius on both sides.

The option changes only the reported separation and the calculation
of its certificate. For example, the charge-seven J12 sweep uses
1,605 nodes with or without the option. Its separation bound improves
from \(2^{-661}\) to \(2^{-42}\).

For the [fixed-root \(3^{11}\) lane](pure-chain-tight-margin-e11.out),
the same one-pass calculation excludes the gain \(10935/8192\) in
745,137 nodes with symmetric radius \(2^{-64}\). Replay with

~~~sh
python3 results/cyclotomic/check_interleaved_pure_chain_gain.py \
  --compress-starts --earliest-event --target-skips --tight-margins \
  --charge 7 --bits 95 --max-precision 95 --max-steps 22000000 \
  --ratio 10935 8192 --require 19:1 11:1 --forbid 5 7 17 67 83 331 661
~~~
