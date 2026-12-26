# Five inputs under a condition on two outgoing paths

**Proposed conditional theorem.** Use the rational-point truncated
Vojta inequality and sequence conventions of [HalfTransfer](HalfTransfer.md).
Use [EffectiveInputs](EffectiveInputs.md) for the forest, the small
error condition (2) there and its prefix and side-factor inequalities.
The geometric arguments are written and have not been independently
verified. Heights and payments are in binary logs.

Keep any five individual S-tree arrivals per receiver, or fewer,
and charge the rest to L₅. In each source tree rank these kept
payments by size, resolving ties once. A source may have many more
than five payments, as they may go to different receivers.

For rank i=3,4 draw the paths from the root to the sending rows of
ranks 1 through i−1. Follow the path to the ith sending row. If it
leaves this union, start at the **first new vertex** and stop at
the ith sending row. Let B_i be the sum of log side factors along
this new segment. At a transition the side factor is all output of
the parent except the payment to the next child. Do not count
the edge leaving the old union, any side factor at its parent, or
the final row's output. Put B_i=0 for missing ranks and paths with
no new transitions.

If B₃,B₄≤H_s/20 in every source tree, then with p=101/100,

    ||H||_p = O(P+1+J+M_out+L₅).                                    (1)

This allows five equal inputs. More generally add the p-norm of
max(B₃,B₄) restricted to trees violating the condition to the
right. No condition on the first two paths or on later ranks is
needed. The size assumptions on S and P in EffectiveInputs remain.

## Deleting the new segment

Use a limiting tree with errors o(H_s) as in EffectiveInputs (2).
Normalise log sizes by H_s. Let x_i be the decreasing kept fractions
in the limit and t_i=1−Σ_{j≤i}x_j. We prove that if the first i−1
include a payment to a different root of share at least x_{i−1},
then

    x_i ≤ t_i/2    or    x_{i−1} ≤ t_i + lim B_i/H_s.                (2)

Use a subsequence or ultrafilter fixing all required incidences.
Assume both alternatives fail. In particular x_{i−1}>t_i≥x_i>0,
by the prefix bound. Let W be the product of 1+1/Q over the union
of the first i paths, and F the corresponding product before the
ith is added. Here Q denotes the full power at each vertex.
The proximity of F to 1 at infinity is at least x_{i−1}, since
each vertex on the old paths is at least that large up to o(1)
by tracing payments backwards. For W the proximity is at least x_i.

Write D for the height of W, all of which on the denominator
side comes from the root prime s up to o(1), by cancellation.
The numerator has normalised radical log at most t_i since all
i payments are to S and the total output after cancelling tree
edges is at most 1+o(1). The same abc argument as in HalfTransfer
gives proximity at most t_i. Hence the new segment is nonempty.
Let z be the combined normalised zero weight of W on S outside s.
The earlier payment to a different prime gives z≥x_{i−1}.
Moreover z≥D−t_i because all numerator factors outside S cost at
most t_i. Applying abc with the reduced numerator radical bounded
by D−z gives

    D ≥ z + x_i ≥ x_{i−1}+x_i > t_i+x_i.

Write M for the height of the first new vertex. Its entire subtree
in this union is just the new segment. The old i−1 payments are
outside it, so M≤t_i+x_i by cancellation and the total exit budget.
With Y the last row's successor and A the product of side factors
along the segment, the backward expansion gives

    F=W(1−V),     V=B/(AY),     log B ≤ B_i+o(H_s).

Here B is the positive intercept of HalfTransfer. In particular
0<h*(V)≤M<D. Strict positivity follows because V is the relative
abundance gap of the segment, exponentially small at rate at least
x_i. All factors of AY already occur in the uncancelled numerator
of W. The old truncated count for W,V is at most t_i+lim B_i/H_s.
Thus the two log forms in HalfTransfer contradict independence by
the proximity of F. This is why the terminal cofactor does not
enter B_i.

If dependent, take d=[k(W,V):k(W)]≥2 by the height comparison.
The three-place argument works with the sum over all primes of
S outside s for the zero fibre, since their total log is o(H_s).
Put u=t_i/D. Since D>t_i+x_i and x_i>t_i/2 we have 0≤u<2/3.
The necessary local inequality gives

    (1−u)/e_0 + (u/2)/e_1 + 1/e_∞ < 2/d.

Its left side is affine in u. At zero it is at least 2/d because
e_j≤d. At 2/3 it is at least 2/d by the same Riemann–Hurwitz
calculation as in EffectiveInputs, with coefficients 1/3,1/3,1.
This contradiction proves (2). The proof works at any fixed i≥2.

## The power sums

Set q=1/(2^p−1). Use the prefix rule x_i≤t_i and the capped
geometric list argument in EffectiveInputs. A remaining allowance
R contributes at most q R^p. All numerical bounds below are upper
or lower bounds rounded outwards in [the exact calculation](check_five_branches.py).

First suppose the largest payment goes to a different root.
Write x,y,z,w for the first four fractions with zeros appended.
We have 2x+y≤1, by the side-factor inequality when x>1/3 and
by ordering otherwise. In addition to the prefix bounds, (2) gives

    x+y+3z≤1      or   x+2y+z≤1.05,
    x+y+z+3w≤1    or   x+y+2z+w≤1.05.

Under these constraints the outgoing p-power sum is ≤0.984,
strictly below 5^(1−p). Here are details of the finite reduction.
For R=1−x−y−z−w, the remaining list is capped at w. If R≤w
use q R^p. For (k+1)w≤R≤(k+2)w, 0≤k<24, use
k w^p+q(R−kw)^p. For R≥25w use 24 w^p+(R−24w)(1/26)^(p−1)
since w≤1/26. These bounds plus the first four powers are convex
on each indicated polytope after fixing the two disjunctions.
The maximum is attained at a vertex. The script enumerates all
independent sets of four active constraints, tests feasibility and
bounds hundredth roots by rational bisection. The largest upper
bound is below 0.983981 at (1/3,1/3,1/9,1/9).

Now if the largest payment is a self payment, set it aside at
both ends even if it is small. Normalise the residual list by
R=1−x≥1/2. At this receiver there are at most four remaining
inputs. Write a=y/R. If a≤0.46 the cap gives an upper bound
0.46^p+q·0.54^p<0.986 on the normalised residual power sum.
If a>0.46 and the second payment goes elsewhere, (2) for i=3
gives z/R≤max((1−a)/3,1−2a+0.05/R)≤0.18.
Use the cap for one step and the geometric bound thereafter,
giving a^p+0.18^p+q(0.82−a)^p<0.986 by convexity on [0.46,0.5].
Both bounds are strictly below 4^(1−p).

For the remaining case use a separate class whenever the second
payment also returns to this root and is at least 0.4 times the
residual height. The outgoing normalised bound is q<0.9865.
The incoming sum is at most that residual height, so the second
payment is at least 40% of the incoming sum. Jensen gives an
incoming coefficient at least 0.4^p+3·0.2^p>0.9865, by minimising
over the other three shares. Outside this class a second self
payment has a≤0.4 in the limit. Empty lists may use the first
case. The bounds apply to limiting lists since the tail beyond
rank k has power sum O(k^(1−p)) uniformly.

## Summation

For each of the three receiver classes the outgoing coefficient
is strictly smaller than the incoming one. As in EffectiveInputs,
outside trees with H_s bounded by a fixed multiple of the local
error E_s, the outgoing bound holds with any fixed intermediate
coefficient and the residual height is at least H_s/3. This follows
by contradiction using the limiting argument, fixing the classes
along a subsequence. Use Jensen's incoming bounds at every root.
Setting aside a self payment does not change the difference of the
residual height and the remaining incoming sum. Its total is at
most P+1+M_out+L₅. Applying the same weighted norm comparison as
in EffectiveInputs proves (1). For exceptional trees with B_i>H_s/20
charge their entire H_s≤20 max(B₃,B₄) in the source p-norm,
using the outgoing mass bound H_s+j_s+1. This proves the extension.

[Exact output](five_branches.log) covers the power sums and low
degree comparisons. The full proof is not formalised. Neither
the two side budgets nor the general incoming tail beyond five
are bounded here.

[Lean checks](FiveBranches.lean) cover the affine interpolation,
the range of u, the residual cap and two Jensen comparisons
([axioms](FiveBranches.log)).

**Follow-up.** [FiveInputs](FiveInputs.md) removes both side budgets
under the same geometric input with exponent 1001/1000.
