# First-parent bounds at different cutoffs for each open root

At a numerical cut with next label at least \(L\), let \(r\) range
over the open roots. A first parent of \(r\) that also uses an unseen
ordinary child is at least \(2rL-1\). Its whole upward path therefore
has gain at most \(1+2/(2rL-2)\). This bound can be charged to each
open child separately, allowing overlap in the upper bound.

For a proposed exact subset \(D\) of open children, let \(r_*\) be
its smallest member. If a parent uses exactly that subset and is
below \(2r_*L-1\), enumerate the possible \(2^k3^j\prod D-1\) and
screen the first eligible value separately for each charge \(j\).
The continuation gain from that value uses the screened first unary
successor bound from the [charge replay](hard-prefix-383/README.md).
Any later value of the same subset and charge is at least twice as
large plus one, and its telescoping upper bound is no larger than
the factor for the first parent alone.

If a parent of the exact subset is at or above \(2r_*L-1\), the
individual fallback for \(r_*\) already bounds its whole path. Other
members of the subset may each use their fallback, which only
increases the bound. Thus it is safe to omit exact-subset candidates
above their own cutoff. In particular every singleton always has its
fallback available alongside any smaller exact parent.

Use a partition of the current open roots to maximize the product
of these options, charging the exact cost for each selected small
parent. In the exact optional-leaf-charge mode, the existing bounds
for prescribed and optional future leaves can be held fixed while
optimizing the first-parent allocation. Charge spent farther along
paths is relaxed. The resulting maximum bounds every actual gain
continuation. It can be applied in addition to the earlier bounds.

[Checker patch against eight-tight.cpp](leaf-prefix-open-matching.patch)
