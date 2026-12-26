# Many onward suppliers per tree, even after deleting entire rows

This is a written deduction using the rational abc statement
[OpenAI, log_radical_bound](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L19-L26).
The statement was checked against that revision. The external proof
has not been rebuilt here. Logs are binary, X_v=v^ν_v(n) for a
unitary perfect n, a=ν₂(n) and H_v=log X_v. A payment is the full
prime part of X_v+1 at the receiving prime.

## A tree inequality

Choose a set S of odd primes dividing n. Keep at most one incoming
payment at every odd vertex outside S and none at S. From each
s in S follow kept edges to form its tree. The trees are disjoint
and acyclic by uniqueness of the kept input. They need not cover
all other vertices. Let

    D_S = 1 + Σ_{s in S} log s,
    j_s = sum over nonroots of log(full power / kept input),
    z_v = total log payment at v to {2} ∪ S,
    o_s = total remaining log output from the tree after removing
          its kept child edges and all payments counted in z_v.

Delete any k rows per tree, including possibly the root, and let
T_s be the sum of z_v left. The deletion only changes the count.
It does not prune the graph. Every row may pay many destinations.

**Claim.** For fixed k≥0 and every 0<η<1/2,

    T_s + o_s + 2j_s ≥ (2^(−k)−η) H_s
                       − η j_s − D_S − log(2a+2) − O_η(1).       (1)

There is no bound on tree height, incoming multiplicities or the
exponents in the deleted rows. The factor D_S charges each possible
destination prime once per tree, irrespective of how many copies
are actually sent. In the proof one may restrict its sum to the
root and the recipients in S actually paid by the tree.

## Proof by sorting the deletions

Suppose the deleted z values are h₁≤…≤h_m with m≤k. For each
i retain the rows marked i through m and all their ancestors.
Let B multiply the extra input ratios of retained nonroots and
L multiply the outputs of the retained vertices after removing
retained child payments. Put N=X_s B. Cancellation gives

    1 < L/N = ∏_{retained v}(1+1/X_v) < 2,
    log N ≤ H_s+j_s.

Every retained vertex has H_v≥h_i−1−j_s. This holds at the marks
because z_v≤log(X_v+1), and along each path to the root a parent
is at least as large as the child's kept input. Thus, for E=L−N,

    log E ≤ log L−h_i+j_s+log(2a+2).

Indeed E/L is at most the sum of 1/(X_v+1) and there are at most
a+1 odd vertices by the binary valuation identity.

Put u_i=Σ_{j<i} h_j. We have

    log rad(NL) ≤ D_S+j_s+o_s+T_s+u_i.

All payments into S or 2 from retained vertices are covered by
D_S, as is s. The newly exposed child payments leading to removed
subtrees are bounded by the product of those subtrees' outputs,
by cancellation and abundance. Those outputs use only the remaining
o_s factors, undeleted z values and the earlier deleted rows.
The exposed subtrees are disjoint. No copy of an earlier payment
needs to be charged twice.

Apply abc to N/g+E/g=L/g with g=gcd(N,E), absorbing the bounded
heights into a constant. The log radical is at most log rad(NL)
plus log E−log g. The residual term −η log g is favourable. Hence

    h_i ≤ u_i + C_s,
    C_s = T_s + o_s + 2j_s + η(H_s+j_s+1)
          + D_S + log(2a+2) + O_η(1).

Starting at zero, u_{i+1}≤2u_i+C_s gives Σ h_i≤(2^k−1)C_s.
For the unpruned tree H_s+j_s≤T_s+o_s+Σ h_i. Combining proves
(1) with room to spare. This also handles m=0 directly.

## Application to the secondary returns

Use [SharedFlow](SharedFlow.md) with its notation A=G√(at),
t=log log a, P=a+1−Σh_last+J and Y=2^((log a)^(1−ε/4)).
Suppose along a sequence that P≤C A for a fixed C≥1. Let U
be all the selected path interiors, and R the remaining odd
vertices. Choose any S⊆R containing every member of R up to Y,
subject to

    |S|(D_S+log(2a+2))=o(A).                                     (2)

For example S may contain every member of R up to a^(1/4−δ)
for fixed 0<δ<1/4, using only the trivial count of integers.
More generally (2) permits sparse additional bases of much larger
size. Keep no input at U or S. At each vertex of R outside S keep
a largest input from any supplier, including 2 or U. Let M_out
sum the log weights of all other inputs there. **No input at any
member of S contributes to M_out.**

In each S-tree set aside any b binary payments, for a fixed b.
Let H be the remaining binary weight in these trees only.
Independently delete the transfers to S from any k rows per
tree. Write F_sr for the remaining log payment to r in S from
the tree of s, including possible returns r=s. Put L_s=Σ_r F_sr.
Taking the union of the two lists of rows in (1) gives

    Σ_s L_s + H + J + (3+η)M_out
      ≥ (2^(−b−k)−η) Σ_s H_s − o_η(A).                          (3)

Indeed Σj_s≤M_out. Each o_s factor enters U, costing part of J,
or enters a vertex of R outside S via an unkept edge. Thus
Σo_s≤J+M_out. Unselected edges inside the same tree are allowed.

Let f_s count the simple terminal inputs used in SharedFlow from
U into s after the specified input erasures, with empty target list.
These inputs are separate from all F_sr. By SharedFlow with c=2C,

    Σ f_s ≥ (2C/(4C²−1)−o(1)) A − J,    f_r+Σ_s F_sr ≤ H_r.       (4)

Payments counted by SharedFlow into U itself cost at most J.
In particular, if J+H+M_out=o(A), then ΣH_s≫_C A and

    Σ_s L_s ≥ (2^(−b−k)−o(1)) Σ_s H_s.                            (5)

This follows by taking η to zero after the lower limit. It does
not require a bound on ΣH_s/A, even if the same set of primes
keeps receiving transfers around cycles. The remaining mass must
be supplied by rows other than any fixed number **per tree**,
a stronger deletion allowance than a single fixed global count.

## Iterating with capacity constraints

First restrict F_sr to the part that can actually be supplied from
the root of the tree. Treat the log weights as real flow. At every
row the incoming log weight exceeds its odd outgoing weight, so
route the difference to a sink. In each tree supply H_s at its root
and all extra inputs at their receiving rows. Treat all non-tree
outputs as exits, including an unkept edge back into this same tree.
Decompose from these supplies to the exits and sinks along the
kept tree. Discard all portions originating at extra inputs.
This removes at most j_s in total at the exits. Denote the retained
parts of F_sr by B_sr. They have row sum ≤H_s. Their individual
routes from the root fit simultaneously on the kept edges. Fix this
decomposition before any further history-dependent deletions.

Under the same small-error hypothesis, fix any positive depth d.
Even after those deletions, at least

    (2^(−(b+k)d)−o(1)) Σ f_s                                     (6)

bits in the following fractional routing reach depth d. Begin
with g₀=f and set g_{i+1}(r)=Σ_s g_i(s) B_sr/H_s. These are
weights on walks from one S-tree to another. At each vertex the
sum of visits through every finite depth is ≤H_r. Indeed if
Σ_{i=0}^j g_i(s)≤H_s, then the next cumulative sum at r is
at most f_r+Σ_s F_sr≤H_r. In particular no transfer uses more
than its own capacity across all levels combined. The same holds
for internal edges, since each visit uses the fixed root routes
scaled by its weight divided by H_s.

For a fixed η the local proof of (3) gives
Σ_r B_sr≥(2^(−b−k)−η)H_s−e_s with e_s≥0 and Σ e_s=o_η(A),
including the further j_s just discarded.
Use g_i(s)≤H_s to get Σ g_{i+1}≥(2^(−b−k)−η)Σ g_i−o_η(A).
Iterate for fixed d, apply (4), then let η decrease. This proves
(6) without inferring any bound on the number of repeated visits.

The deletion can depend on the previous walk. For example forbid
all earlier sending rows along each walk, in addition to the k
fixed exclusions. At step i this uses at most k+i exclusions in
the current tree. The same induction works by bounding each history's
allowed weight from below with the same e_s, and using the original
B_sr as an upper capacity. Thus (6) holds with the extra factor
2^(−d(d−1)/2) and no repeated sending row on a walk. Different
walks may share rows.

## What this leaves open

The result permits repeated visits to the same **receiving** prime.
A tree may have many different rows all paying one stop. Neither
(5) nor (6) proves unbounded weight growth, and they make no
claim for d growing with a. The other possibilities include a large
binary tail or large merging cost outside S.

[Lean](RadicalTail.lean) checks local algebra, recurrence and capacity
inequalities ([axioms](RadicalTail.log)). The tree proof and
asymptotic deductions are written.
[Finite controls](check_radical_tail.py) check products, cut gaps and
radicals on the five known examples, plus synthetic capacity and
extra-input controls ([counts](radical_tail.log)). These do not
verify the external abc inequality or the full proof.
