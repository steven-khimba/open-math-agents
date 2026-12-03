# Compulsory merges for prescribed \(3^{11}\) Fermat prefixes

Fix the first six leaves after deleting the charged terminal, in the
range \(a=2^t\), \(t\ge94\). The two smallest leaves are 5 and 11,
and the edge from 5 to 19 is mandatory. Factor out \(6/5\), treat
19 as a synthetic leaf of charge one, and search unary forests with
this leaf, 11, and the next four prescribed leaves. The gain target
after scaling is \(10935/8192\), and the total charge budget is seven.
The unary replay allows every charged unary edge affordable after
paying for the six leaves. An additional smooth-shift leaf through the
largest prescribed leaf is forbidden. Such a label has no ordinary
prime divisor in its shift and cannot be an internal vertex.

In all sixteen tested prefixes the replays exclude the
interval of radius \(2^{-b}\) below the scaled target. The first replay
gives ten rows with \(b=60\) or \(67\), and the deeper replay gives four
more with \(b=76\) and two with \(b=84\).
The target itself cannot be the gain of a finite unary forest with
ordinary roots. Its reduced denominator is a power of two, whereas the
ordinary root denominator is nontrivial, odd and coprime to the numerator.
[Unary replay ledger](leaf-prefix-unary.out) · [Deeper replay ledger](leaf-prefix-unary-deep.out)

## Bounding a required merge

Retain every vertex with at most one descendant leaf, counting the
vertex itself when it is a leaf. This gives a unary forest of the type
searched above. The full gain is less than \(R=6561/4096\) and greater
than \(R-2^{-94}\). The excluded interval forces the logarithmic gain
omitted by the projection to exceed
\[
  \bigl((6/5)2^{-b}-2^{-94}\bigr)/R.
\]

The omitted vertices are covered by upward paths from the lowest
omitted vertices. The sets of leaves below these starting vertices
are pairwise disjoint. A starting vertex above two distinct leaves
\(p,q\) is at least \(2pq-1\), because its two children containing
those leaves have sizes at least \(p,q\), respectively. Choose a leaf
threshold \(Y\), let \(H\) bound the sum of reciprocals of actual
leaves above \(Y\), and let \(N\) bound the number of actual leaves
at most \(Y\). The paths from starts assigned two high leaves have
combined logarithmic gain at most \(H^2\), using
\(2/(2pq-2)\le2/(pq)\) and summing over unordered pairs. For mixed
pairs the bound is \(H/4\), since the smaller leaf is at least 5 and
each chosen high leaf is used once. If every start above two low
leaves exceeds \(Z\), those starts contribute at most
\(2\lfloor N/2\rfloor/(Z-1)\). Counting a later common ancestor in
more than one path only increases this bound.

The exact bounds in the audit make the sum of these three contributions
smaller than the forced logarithmic loss. Thus each certified prefix
requires a merge at a supplier at most \(Z\) with two leaves at most
\(Y\) below different children. The audit derives \((Y,Z)=(2^{57},2^{65})\)
for the \(b=60\) prefixes and \((2^{67},2^{72})\) for the \(b=67\)
prefixes. For all four \(b=76\) prefixes, \(Y\le 2^{75}\) and
\(Z\le 2^{81}\). The last two prefixes give \((Y,Z)=(2^{78},2^{89})\).
These are necessary conditions for each prefix.
[Computed thresholds](leaf-prefix-unary-thresholds.out)

If the forest has exactly one merge, all omitted vertices lie on the
single path from its supplier \(p\) upwards. The required loss is then
at most \(2/(p-1)\). Substituting each certified \(b=60,67,76,84\) in the
loss inequality bounds \(p<2^{b+2}\). A search under the one-merge
assumption can apply this tighter cutoff.

Run `python3 leaf-prefix-unary-audit.py --replay` to reproduce the
successful unary searches and the rational comparisons.

## Using the current roots in the continuation search

Before the first merge, each current open root represents exactly one
leaf. For a state with next label at least \(L\), let \(H\) bound the
sum of reciprocals of future leaves and let \(r_0\) be the smallest
current open root. The contributions from a pair of future leaves and
from a mixed pair are bounded in total by \(H^2+H/(r_0-1)\). Use
\(H\le(j+2)/(L-1)\), where \(j\) is the charge still available. For
each open root \(r\), choose the smallest other open root \(s\) and
assign the upper bound \(1/\max(L-1,2rs-2)\) to \(r\). The two endpoints
of any actual pair together cover the logarithmic gain of its merge
path. Each root can participate in at most one lowest merge, so summing
these assignments gives an upper bound for the old-root pairs.

If the sum is below the certified loss, the continuation can be
discarded unless a merge already occurred. The experimental patch takes
the certified gap bit count as its final command-line argument, after
the four prescribed leaves. It must be used only with a row and gap
from the thresholds ledger. The node caps in the replay do not count
as exclusions.
[Continuation search patch](leaf-prefix-merge.patch)
