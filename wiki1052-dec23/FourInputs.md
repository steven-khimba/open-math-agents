# What failure of a four-input bound would force

Use [ThreeInputs](ThreeInputs.md) with L now measured after keeping
the largest **four** individual arrivals per target. Use its rational
abc input. Write B=P+1+J+M_out+L. Consider all sequences in the
same regime, with the same fixed C and the size condition (2) in
[RadicalTail](RadicalTail.md). All conclusions below are written
deductions. The final path assertion also needs truncated Vojta.

Either for some fixed p>1 we have ||H||_p=O(B), or the following
patterns occur for arbitrary fixed depth and accuracy along examples
with a tending to infinity. More precisely the patterns are necessary
along a diagonal sequence violating the bounds for p decreasing to 1.

* At a typical root sampled with weights H_s^p, the four kept
  incoming payments each have fraction 1/4+o(1) of H_s. The
  outgoing kept payments in decreasing order have fractions
  1/2,1/4,1/8,... up to o(1) at every fixed rank.
* This holds simultaneously at every root reached by following
  any bounded ranks forward or any of the four inputs backwards,
  for any fixed number of steps. Each such height dominates its local error terms.
  In particular following the largest output gives arbitrarily
  long chains of **distinct** roots with successive heights in
  ratio 2+o(1). The third output similarly halves the height.
* In the actual arithmetic trees every fixed ranked payment i
  comes from a distinct row of height (2^(−i)+o(1)) H_s.
  Thus that payment consumes essentially its entire output.
  Under [CompressedReturns](CompressedReturns.md), on paths to
  the first and third rows, even after deleting any fixed number
  of the largest side factors, the remaining side factors have
  total log size bounded below by a positive fraction of H_s.
  This last conclusion holds at every fixed rank except possibly
  the second, where a return to the same root is possible.

## Why the limiting profile is compulsory

Put p=1+u with u decreasing to zero, N=||H||_p. For each fixed
u choose examples far enough out that B/N=o(u²) along the
diagonal, and use η=u³ in ThreeInputs. This choice is possible
if the asserted asymptotic bounds fail for every p, by taking
successively large violations for each fixed p. Equivalently one
can make this argument within any one sequence with unbounded
ratios for every p.

Trim the kept edges separately at each source using the prefix
rule there with Y_k=(1−2^(−k))H_s for **all** k. RadicalTail's
error is uniform in k here. Indeed its proof has the same constant
in h_i≤Σ_{j<i} h_j+C_s independently of the number of marks.
Alternatively take only k through a fixed cutoff depending on u,
then charge the remaining 2^(−k)H_s to trimming. The removed
mass per source is ≤ηH_s+e_s using the all-prefix version.
Its vector over sources has norm o(u²)N by the size condition
and the bounds on Σe_s. The removed individual edges have at
most the same norm, and summing at targets costs at most 4^(1−1/p)
by Hölder. Consequently the trimmed incoming totals h satisfy
0≤h≤H and ||H−h||_p=o(u²)N.

Let x_i be the sorted trimmed edge sizes at a source divided by
its height. Let y_j be the four trimmed inputs at a target divided
by its height, padding zeros. Use probability H_s^p/N^p on roots
and denote expectation by E. With g_i=2^(−i) we obtain

    4^(−u)(1−o(u²)) ≤ E Σ y_j^p = E Σ x_i^p ≤ Σ g_i^p = 1/(2^p−1).

The left inequality is Jensen and the norm estimate. The right
one is weak majorisation. Both outer expressions have first
derivative −log_e 4 at u=0, so both mean slacks are O(u²).

For clarity, these slacks control actual profiles even for
unbounded list lengths. For x the function
D(t)=Σ(g_i−t)_+−Σ(x_i−t)_+ is nonnegative by prefix comparison.
Its integral against p u t^(p−2) on [0,1] is the power slack.
For p≤2 this density is at least u. Thus the expected integral
of D is O(u). On every interval [δ,1] the functions are uniformly
Lipschitz with constant 2/δ by the unit mass bound. Hence D tends
uniformly to zero there in probability. This determines each
fixed prefix sum by minimising kt+Σ(x_i−t)_+ over t≥0. For the
lower bound on t<δ use monotonicity of the positive-part sum,
losing at most kδ from the minimum for g. Then let δ decrease.
For y the convexity bound (t^p)''≥pu on (0,1] shows the expected
sum of squared deviations from its four-entry mean is O(u).
That mean tends to 1/4 by the incoming norm estimate. Trimming
has vanishing relative size in probability at both ends by the
same norm bounds, so these assertions transfer to original edges.

Discard roots whose local error
D_S+log(2a+2)+O_η(1)+j_s+o_s is non-negligible relative to H_s.
Their probability tends to zero by the summed error estimate.
The same reasoning applies to external and discarded inputs.
Thus typical heights dominate the **local** errors, which is all
the arithmetic argument requires.

A set of probability o(1) has total incident trimmed edge pth
power o(N^p) on either side by the row and column mass bounds.
Stepping along a fixed positive fraction of one's height into
that set therefore has probability o(1). Induction proves the
finite neighbourhood assertion, using the original edges too
since the discarded norm is negligible. Ratios follow by dividing
the two fractions of the same edge. This reasoning never needs
a uniform bound on the number of roots.

## Arithmetic at a typical root

Normalise heights by H_s. The sum of the largest i transfers
tends to 1−2^(−i). They must be from distinct rows since i−1
rows can supply at most 1−2^(1−i)+o(1). The same prefix bound
for whole z rows shows each such row has z equal to its ranked
payment up to o(1), by applying it to every initial segment.

Retain the ancestors of these i rows including the rows themselves.
The radical estimate in RadicalTail costs at most 2^(−i)+o(1)
in normalised units, by charging all other outputs. In its gap
estimate one can use the actual minimum retained height in place
of h_i−1−j_s, where here h_i denotes the smallest marked payment.
Thus abc bounds the minimum by 2^(−i)+o(1). Ancestors are no
smaller than their descendants up to o(1) by the extra input
bound. All earlier ranked rows have strictly larger height, so
the ith row itself has the claimed height.

For a different target r, both log s and log r are o(H_s).
The starting exponent tends to infinity and every path vertex
has height ≤H_s+j_s. The path avoids r since roots have no kept
inputs. The moving-set form of CompressedReturns with set {r}
therefore forbids o(H_s) transition loss after any fixed number
of deletions. Extra inputs contribute only o(H_s), leaving the
side factors as claimed. This part uses the additional unverified
geometric input. The moment argument alone does not.

### The side factors must separate other ranked rows

Fix a rank i other than two and a number m. On the path to its
sending row, each earlier vertex has one side factor after removing
the edge used by the path. For any fixed K≥i, no other top K row
is on that path eventually. Such a row spends all but o(H_s) on
its own payment and cannot feed the remaining path. Similarly no
other top K row lies below the ith. Assign the other top K rows
to their first divergence vertices from this path.

The side factors at unassigned vertices have total log size at
most (2^(−K)+o(1))H_s. Indeed each off-path subtree's entering
payment is bounded by the sum of its exit logs by cancellation.
The subtrees are disjoint, and the total exit budget after the
top K payments is at most that amount. This also covers payments
directly out of the path other than its continuation.

Choose K large enough that 2^(−K) is less than half the positive
loss fraction for m deletions. There must be more than m distinct
assigned vertices, since otherwise deleting those factors would
contradict the loss bound. Each assigned vertex diverts at least
(2^(−K)−o(1))H_s, by tracing the corresponding payment back to
the divergence and allowing the total extra input j_s and total
abundance log at most one. Thus the compulsory losses cannot
consist solely of arbitrarily many negligible factors.

## A sharp obstruction for abstract flows

For levels i=0,...,m use 2^i vertices. Each sends its jth fraction
2^(−j), j≥1, to level k=i+j−2. Reflect k=−1 to 0 and discard
k>m. For k≥0 before reflection the sources are precisely levels
0 through min(m,k+1), one payment per source. Hence there are
at most 4·2^k−1 incoming edges. The reflected payment takes the
one vacant slot at level zero. Distribute by cycling through the
targets at each level, giving indegree at most four. Distinct
edges from the same source may use distinct sending rows.

Inject one unit at the unique root on level zero. Set each height
equal to expected visits by the resulting random walk before exit,
including its initial visit. The expectation is finite since every
step has exit probability at least 2^(−m−2). Edge weights equal
source height times the specified fraction. Thus all incoming
deficits sum to one, and all outgoing deficits sum to one by
conservation. All geometric prefix bounds hold exactly.

Yet the height at level zero is exactly 2(m+2). The unreflected
step has mean zero since Σ j 2^(−j)=2. Reflection adds 1/2 to
the expected increment at zero only. The mean level at exit is
m+2 by geometric memorylessness. Summing expected increments
up to and including exit gives the formula, justified by the
finite expected time and uniformly bounded absolute first moment.
Consequently **no** p-norm, even the maximum, is bounded by a
constant times the two deficits in this abstract model. One can
also eliminate self edges by doubling every vertex and switching
copies on every step, injecting one unit into each root copy.

This construction does not obey any asserted prime identities.
It tests only the prefix, capacity and deficit inequalities. It
explains why sharpening the moment calculation without additional
arithmetic information cannot suffice.

[Exact balance checks](check_four_inputs.py) solve the aggregate
level equations for 23 depths up to 64 ([output](four_inputs.log)).
[Lean](FourInputs.lean) checks only the slot arithmetic, final drift
identity, slack division and strict growth arithmetic ([output](FourInputs.log)).

**Follow-up.** [HalfTransfer](HalfTransfer.md) excludes the first
two ranks together under the full truncated Vojta input. The
abstract flow obstruction remains valid for the size bounds alone.
