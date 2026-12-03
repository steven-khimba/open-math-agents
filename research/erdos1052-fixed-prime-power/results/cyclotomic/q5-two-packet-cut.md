# Joint numerical cuts for the first two 5-core heights

Let \(q=5\), \(w\le180\), and \(v_2(a)\ge2\). The branch
\(v_2(e)=1\) is excluded in full. At \(v_2(e)=2\), the joint
cut excludes 50 further charges beyond the earlier allocation
bound. The [refined frontier and terminal search](q5-frontier-paths.md)
excludes \(w=20,45\), and the [whole-core replay](q5-s2-exact-core.md)
excludes \(w=14,15,21\), leaving 42 charges open in that
core-height case.

The [binary Fermat-factor replay](q5-binary-fermat-heights.out)
already excludes binary heights 2 through 12. For the remaining
heights \(t\ge13\), remove the binary terminal which supplies
ordinary \(3\). Its label is at least \(2^{t+2}+1\ge32769\).
Then \(3\) is isolated in the binary packet, and every other
ordinary label in both packets is \(1\bmod3\). Let
\(D=\lfloor\log_2(5^w)\rfloor\), \(R=5^w/2^D\), and \(T=2/R\).
The full reduced binary gain is at least
\(R/[(1+2^{-8192})(1+1/32769)]\), and at most \(R\).
If the core exponent has height \(s\), its gain is at least
\(T/(1+5^{-e_0})\), where \(e_0\) is the smallest positive
integer at least \(w\) with \(v_2(e_0)=s\). The core gain is
at most \(T\) and the core dyadic span is at most \(D\).

When \(s=1\), the core seed inherits ordinary terminal \(13\)
from \(5^2+1\). Its forced subtree is \(13\to7\).
When \(s=2\), the seed inherits ordinary terminal \(313\) from
\(5^4+1\), with subtree \(313\to157\to79\).
The required subtree is preassigned to the core. No other chosen
subtree on either side may share a leaf with it, and its span and
gain are used in the initial core state.

The remaining roots at cutoff \(Y=2^{14}\) are enumerated by
forced shifts, as in the [joint 257 cutoff](q257-two-packet-cut.md).
It packs both cuts simultaneously with disjoint leaf masks,
under binary charge and core span budgets. Both sides use
the sharper, label-dependent upper bounds on paths outside the
cutoff and a small-prime sieve on possible omitted leaf labels.
The [exact replay](check_q5_two_packet_cut.py) finds 167 eligible
subtrees on 14 leaves. After the exclusions from the [prior
allocation](q5-high-height-allocation.md), it closes 51 further
charges at \(s=1\), leaving only \(w=2\). It closes 49 further
charges at \(s=2\). Increasing the cutoff to \(2^{15}\) excludes
\(w=95\) at \(s=2\), even with the looser binary correction
\(1+1/32768\). [Exact output](q5-two-packet-cut.out)

For \(s=1,w=2\), the core span bound is \(D=4\), and its forced
subtree \(13\to7\) already spends four units. No other ordinary
core vertices can be present. Its sole terminal is therefore
\(13\), so \(5^e+1=2\cdot13\) and \(e=2\). Hargrave's
independently replayed exponent bound for repeated part \(5^2\)
then gives \(a\le43\), contradicting \(t\ge13\).
[Hargrave's statement and verification package](https://doi.org/10.5281/zenodo.24709184)
