# A small non-pure vertex in the \(3^{11}\) Fermat branch

Suppose \(a=2^t\) with \(t\ge94\) and repeated part \(3^{11}\).
Delete the unique charged terminal from the binary forest. The
remaining forest must contain a charged ordinary nonleaf at
most \(2^{64}\), or two ordinary leaves each at most \(2^{57}\)
whose least common supplier is at most \(2^{64}\). The bound
allows any number of ordinary leaves.

The [fixed-core reductions](q3-charge-bounds.md#reusing-the-odd-case-gap-in-the-pure-fermat-branch)
show that the terminal spends one charge, has label greater than
\(2^{t+2}\), and is a nonleaf. Thus deleting it preserves all
ordinary leaves and leaves charge at most seven. That forest
excludes the core labels \(7,17,67,83,331,661\) and contains the
leaves \(5,11\) and the edge \(5\to19\).

## The retained pure chains

Keep the rank-one portions of all leaf paths, stopping each
before its first charged nonleaf. A retained rank-one vertex
lies above just one ordinary leaf. The edge \(5\to19\) is
retained because \(19+1=4\cdot5\) and its charge is zero.
Represent this pure collection by fixing roots \(19\) and \(11\)
and multiplying the resulting gain by \(6/5\) for the original
leaf \(5\). Reserve two charge units for the original leaves
\(5,11\) and forbid their duplicate use. The other forbidden
labels are those of the fixed core.

The original target gain is \(R=6561/4096\), so the reduced
target after removing the factor \(6/5\) is \(10935/8192\).
The [fixed-root replay](e11-required-roots-one-sided-gap.out)
excludes the closed interval of width \(\delta=2^{-59}\)
immediately below that reduced target, including the target.
It closes in 745,137 nodes. Consequently the retained pure
collection has gain at most \(R-(6/5)\delta\).

If \(G\) is the binary gain after deleting the charged terminal,
then
\[
 R-2^{-94}<G=\frac{R}{(1+2^{-2^t})(1+1/r)}<R
\]
for the deleted terminal \(r>2^{t+2}\). The removed non-pure
part of this forest therefore contributes logarithmic gain at least
\[
 \frac{(6/5)\delta-2^{-94}}{R}>\frac{74}{100}\delta.
\]

## Counting low merges without counting every low leaf pair

Call leaves at most \(Y\) low. Cover vertices above at least
two low leaves by the upward paths from the minimal vertices
with that property. The starting vertices are incomparable, so
their low descendant sets are disjoint by supplier uniqueness.
Each uses at least two low leaves and is a least common
supplier of a pair of them. There are at most
\(\lfloor N/2\rfloor\) such paths if there are \(N\) low leaves.

Let \(c\) be the number of charged low leaves. At least two
are present, namely \(5,11\), and at most \(7-c\) charged
nonleaves remain. Cover the discarded rank-one part by paths
from those charged nonleaves. If no bounded configuration
exists, all these paths and the minimal low-merge paths start
above \(Z\). Each low-merge path has log gain at most
\(2/(Z-1)\). A path starting at a charged label \(p\) first
ascends to a vertex at least \(4p-1\). Its multiplier
cannot be two, which would give a multiple of three.
Its total gain is at most
\((1+1/p)(1+2/(4p-2))=1+3/(2p-1)\).
Its log gain is thus below \(3/(2(Z-1))\).

Among vertices with both a low and a high leaf, take the
minimal ones. Their high leaves are disjoint. A minimal
vertex is the least common supplier of some high leaf \(h\)
and a low leaf \(p\ge5\); its path has log gain at most
\(1/(ph-1)\le1/(4h)\). Summing those paths gives at most
\(W_{\rm high}/4\), where \(W_{\rm high}\) is the leaf
reciprocal sum above \(Y\).

For the remaining vertices with at least two high leaves, a
pair \(h,h'\) has least common supplier at least \(2hh'-1\)
and its upward path has log gain at most \(2/(hh')\).
The sum over unordered pairs is at most \(W_{\rm high}^2\).
Overlapping paths only increase these bounds.

The [exact mass check](e11-fork-threshold.out) bounds those
masses by a charge-indexed knapsack over possible leaf
labels \(2^b3^j-1\). It reserves the two known low charges.
For any cost \(j>0\), only the largest possible reciprocal
weights are needed, since at most \(\lfloor5/j\rfloor\)
additional leaves of that cost can occur. The neutral
tail uses a geometric summation past exponent 120.
The low neutral count is at most six at \(Y=2^{57}\), so
\(N\le6+c\). The maximal low contribution in units of
\(1/(Z-1)\) is
\[
 \max_{2\le c\le7}
 \left(2\left\lfloor\frac{6+c}{2}\right\rfloor+\frac32(7-c)\right)
 =\frac{31}{2}.
\]
At \(Z=2^{64}\), the combined upper bound is less than
\(0.56\delta\), contradicting the required logarithmic gain.

## Replay

~~~sh
python3 check_interleaved_pure_chain_gain.py --compress-starts --earliest-event --target-skips \
  --charge 7 --bits 95 --max-precision 95 --max-steps 22000000 \
  --ratio 10935 8192 --gap-bits 59 --one-sided \
  --require 19:1 11:1 --forbid 5 7 17 67 83 331 661
python3 check_e11_fork_threshold.py
~~~

The [independent early-leaf replay](../scouting/e11-fermat/leaf-prefix-menu.md)
narrows the third and fourth leaves to seven pairs and the
third through sixth leaves to 503 tuples. The whole-forest
search uses these bounds as necessary conditions. The
[shared-parent and matching replays](../scouting/e11-fermat/leaf-prefix-shared-parent.md)
record the current exclusions. The Fermat branch remains open.
The [charged-unary replay](charged-unary-gap.md#a-bounded-merge-or-two-charged-nonleaves-in-the-311-packet)
also gives a charged-count alternative at a larger cutoff.
