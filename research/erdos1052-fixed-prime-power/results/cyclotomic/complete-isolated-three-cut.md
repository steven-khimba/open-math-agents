# Complete numerical cuts with isolated ordinary 3

Fix the repeated prime \(q\ne3\), a total binary-side charge \(w\),
and the normalized gain \(R=q^w/2^{\lfloor\log_2(q^w)\rfloor}\).
After deleting the binary supplier of ordinary \(3\), the remaining
forest has isolated ordinary \(3\), and every other ordinary label
is \(1\bmod3\). This holds in the [high-height setting](isolated-three-charge-cap.md#finite-witnesses-with-no-hypothesis-of-isolated-3-before-deletion)
when \(q\) is absent from the binary seed. The test below bounds the
entire numerical cut of this forest. It allows arbitrary width,
depth, and any number of early charged vertices or forks.

## The cut is a finite packing problem

Fix \(Y=2^B\). For each prime \(p\le Y\) with \(p\equiv1\pmod3\),
\(p\not=q\), factor \(p+1\). Its ordinary children and all their
descendants are forced. Process the labels in increasing order,
rejecting a proposed subtree if an ordinary child is ineligible,
or if two children duplicate an ordinary descendant. It is enough
to record the set of leaf labels below each child: two subtrees
sharing any vertex share one of its forced descendant leaves.

The possible numerical cut forests are therefore obtained by
choosing a collection of the surviving subtrees with disjoint
leaf sets, and adjoining isolated \(3\). The total charge of the
chosen subtrees must be at most \(w\). This list can include cuts
that cannot extend to a full forest, which only enlarges the
search. Every genuine cut is included. Each candidate root with
span \(S_p\) and charge \(J_p\) contributes the exact gain
\(2^{S_p}q^{J_p}/p\) by cancellation.

The [replay](check_complete_isolated_three_cut.py) computes the
greatest cut gain at most \(R\) when an exact maximum is needed,
or tests for a gain in the required interval and stops at the
first surviving value. For the first available leaf,
it either skips that leaf or takes one subtree using it. In the
latter case, it removes every leaf of the chosen subtree and
spends its charge. A memoized upper bound for the gain available
from the remaining leaf set and charge is exact for this finite
packing problem, since it uses the same recurrence without a
gain ceiling. That bound either prunes a branch or supplies its
attained maximum when the entire branch lies below \(R\). All
gain comparisons use exact rational arithmetic.

## Bounding the part above the cut

Let \(L\) be the number of eligible leaf labels at most \(Y\).
Each cut terminal other than isolated \(3\) contains at least one
of these leaves. Its first omitted supplier, if any, starts an
upward path of reciprocal sum at most \(2/Y\). Omitted neutral
leaves have distinct odd spans \(k\ge B+1\). With \(k_0\) the
first such odd integer, their paths contribute at most
\(8/[3(2^{k_0}-2)]\).

An omitted charged leaf has shift \(2^b q^j\), where \(j\le w\)
and the shift is \(2\bmod3\). For fixed \(j\), start at the least
\(n_j=2^b q^j>Y+1\) of that residue, with \(b\ge1\). The later
shifts lie in the geometric progression of ratio four. A sum of
geometric bounds on their upward paths gives at most
\(8/[3(n_j-2)]\). Thus an upper bound on the reciprocal sum of all
omitted vertices is
\[
       U=\frac{2L}{Y}+\frac{8}{3(2^{k_0}-2)}
                    +\sum_{j=1}^w\frac{8}{3(n_j-2)} .
\]
The omitted gain is at most \(1/(1-U)\). This tail estimate uses
the available charged *leaf shifts* rather than paying a full
\(2/Y\) for each of the \(w\) charge units.

For a finite binary exponent with \(v_2(a)=t\), the cut gain
after deletion must be at least
\[
        \frac{R(1-U)}{(1+2^{-2^t})(1+1/(2^{t+1}+1))},
\]
among cases with \(R>1+2^{-2^t}\) so that the gain normalization
is unique. The bound rises with \(t\). If the computed exact cut
maximum is smaller, this excludes the lane at that height and
every greater height where \(q\) is absent from the seed.

## A full width-free exclusion for the \(53,78\) lane

At \(Y=2^{20}\), the replay for \(q=53\) has only 170 eligible
subtrees and nine possible leaf labels. For \(w=78\), the cut
maximum is below the required gain at \(t=16\). This excludes
the entire lane at \(t\ge16\) by the numerical-cut argument
alone, including forests with many early exceptions. The
[full replay output](complete-isolated-three-cut.out) also
tests charge budgets \(1\) through \(180\) for six repeated primes
and verifies 789 exclusions at \(t\ge16\). In 343 of those lanes the
target is at least \(4/3\), so the isolated vertex on its own does
not account for the exclusion.

| Repeated prime | Excluded charges at \(t\ge16\) | With target at least \(4/3\) |
| ---: | ---: | ---: |
| 11 | 124 | 51 |
| 17 | 114 | 39 |
| 19 | 110 | 40 |
| 23 | 147 | 71 |
| 41 | 148 | 72 |
| 53 | 146 | 70 |

## Packets without ordinary 3

If the tested forest excludes ordinary \(3\), its other labels
are still \(1\bmod3\). Use the same packing problem with initial
gain \(1\) instead of \(4/3\). For any reference band
\([R_-,R_+]\) for the full forest gain, the cut gain must belong
to \([R_-(1-U),R_+]\). This uses neither a distinguished binary
height nor a binary supplier deletion. To test the rational
targets used above with two-sided precision \(2^{-128}\), run
the checker with `--without-three`.
The replay excludes 785 such bands across the six repeated primes,
including \((q,w)=(53,78)\) and \((53,82)\). In a packetwise
decomposition, at most one packet can contain ordinary \(3\), so
two distinct packets cannot both have reference gains from these
excluded bands under the verified charge and precision bounds.
[Exact output](complete-no-three-cut.out)
