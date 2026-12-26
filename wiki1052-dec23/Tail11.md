# Counting repeated primes at every height after one choice per target

Let n be unitary perfect. Include **all** its prime bases, including
2. Write X_v=v^e_v, H_v=log₂ X_v and w_uv=ν_v(X_u+1) log₂ v.
At each target keep any one positive input, including at 2. Let
I_v and O_v be the total weights of the discarded incoming and
outgoing payments respectively. Put b_v=1 at 2 and zero elsewhere.

**Conditional result.** For every T>0, with an absolute constant,

    #{v : e_v≥2, H_v≥T}
       ≪ Σ_v [min(1,O_v/T) + min(1,(I_v+b_v)/T)].                  (1)

The unit correction can be absorbed if at least two odd primes occur,
since I₂≥1 then. This includes all selected cycles. Neither the number
of split primes nor the number of inputs to any prime is restricted.
Use the rational-point truncated inequality of
[VojtaTwoSteps](VojtaTwoSteps.md) or alternatively the local
bounded-degree input of [RepeatedFlow](RepeatedFlow.md).

In particular for 0<s<1,

    Σ_{e_v≥2} H_v^s ≪ (1−s)^(-1) Σ_v [O_v^s+(I_v+b_v)^s].          (2)

The constant is uniform in s. For an edge version choose a largest
payment at each target, including 2. Each right side sum in (1)
or (2) is bounded by the unit contribution plus twice the corresponding
sum over all remaining individual payments by subadditivity.
Keeping totals as in (1) saves when many payments share an endpoint.
This complements the circulation bound of [RepeatedFlow](RepeatedFlow.md)
and the seed-tree estimates of [SelectedTrees](SelectedTrees.md).

Let m count odd primes and U count odd exponent-one primes.
If the total weight of discarded payments is o(m log m), then
U/m→1 as m→∞. In fact it suffices for this small total to hold
after deleting payments **internal** to any o(m)-vertex set. Those
endpoints contribute o(m) after clipping at T=log₂ m, and fewer
than √m repeated bases have height below T. Equivalently a positive
density of repeated primes forces Ω(m log m) discarded weight
outside every such internal set. This applies even to a set
containing 2. Many suppliers outside it paying into it remain possible.

**Quantiles.** More precisely list the repeated heights R₁≥R₂≥…
and put A_v=I_v+O_v+b_v. There is a fixed c>0 such that after
deleting the largest floor(cj) vertex budgets A_v, the remaining
sum is at least c j R_j for every available j. Indeed the right
side of (1) is at most twice Σ min(1,A_v/T). Take T=R_j and
choose c at most one fourth the reciprocal of the constant in
(1). Since A_v counts both ends, even after ignoring payments
internal to any floor(cj) vertices the remaining discarded edge
weight is at least (c j R_j−1)/2. This applies separately to
every selection, with the same c.

## Three repeated occurrences

On a walk along kept edges charge each step u→v

    L_uv = log₂((X_u+1)/2^w_uv) + |H_v−w_uv|.

Here 2^w_uv is the actual integer payment. The second term is
|I_v−b_v|. For any positive length segment with total cost L,
the end value is r times the initial value plus t, with r,t
positive rationals of log height O(1+L). Each step multiplies
X_u+1 by a rational with numerator times denominator at most
2^L_uv. Every odd-to-odd step costs at least one. An odd-to-binary
step of cost below one must have X_u+1=2^a, where a=e₂,
since its two cost terms are nonnegative integers. This occurs
at 3→2 in n=60. Then X_u is coprime to 2^a+1 so it cannot
follow a binary source. Also u is simple since an even exponent
gives 2 modulo 8 and an odd exponent greater than one gives
an odd cofactor greater than one after dividing by u+1. Thus
there are at most L+1 such steps, each preceded by an odd-to-odd
step unless initial. Binary sources cannot be consecutive. The
length is at most 4L+3, so expanding
the compositions gives the assertion. Heights differ by O(1+L).

For a walk with three repeated occurrences in order, even allowing
returns, their heights are O(L). Here is a rational-point proof
of the local step in RepeatedFlow. Otherwise pass to sequences at
scale H the first such height, with L=o(H) and H→∞ since L≥1. Indeed a repeated odd
source costs at least one. If the walk begins at 2 the next
source is odd and cannot use the zero-cost step just described.
Between any two occurrences write A X+B=D Y with positive integral
coefficients of log o(H). The common divisor of the terms divides B.
Rational abc gives H≤H/e_X+H/e_Y+o(H). Thus all three are squares.
Writing them p²,q²,r², the two forward equations from the first give

    p²+C = D₁ q²,        p²+C' = D₂ r²,

with small positive rational coefficients and C'>C, because
the second step adds a strictly positive constant. On the p-line
over the small rational sequence field mark 0,∞ and the four
distinct roots of the two left sides. Its log canonical height
is 4 log₂ p+o(H). The count is at most log₂(pqr)+o(H), impossible.
Descend the coefficients to their finitely generated parameter
field over ℚ and take the product of a smooth projective base
model with the line. Outside bad base divisors the two marks
are étale, disjoint from each other and the axes. Their closures
have relative degrees two each. After resolution over the bad
base locus all vertical discrepancies cost o(H) by comparison
with pullbacks of effective base divisors. The point is generic
since p has positive relative height and the small field is
relatively algebraically closed. This is the moving-mark argument
of [ThirdStep10](ThirdStep10.md). Alternatively use RepeatedFlow's
three-square estimate directly on the affine equations.

## Pruning without losing cycles

Call a repeated vertex of height at least T marked. Follow the
kept edges in the direction of payment. Keep the vertices that
can reach a mark, including the marks themselves. Each retained
vertex still has exactly one incoming kept edge in this subgraph.
The count of vertices of outdegree zero therefore equals the sum
of outdegree minus one over the branching vertices.

Each kept edge leaving this subgraph enters a descendant tree
entirely outside it. These trees are disjoint, since indegree is
one and no cycle can be entered from outside itself. At each vertex

    Σ_{kept children w} w_vw + O_v
       = H_v + log₂(1+1/X_v) ≥ w_parent,v − b_v.

Summing shows that each entering weight is paid by the sum of
O_v+b_v in its tree. Each sink in the retained graph is marked.
Its outgoing weight is at least T, paid by its own O_v and the
trees just described. These budgets are disjoint between sinks,
so their number is bounded by the right side sum in (1) since
clipping individual budgets at T preserves a total of at least T.
The same count bound holds for branching vertices.

Remove branching vertices and sinks. The remaining graph is a
union of directed paths and cycles. There are at most twice the
sink count in paths, since every path starts just after a branch,
and the sum of branching outdegrees is at most twice the sink
count. In each path group consecutive marks in triples, leaving
at most two over. The segments spanning the triples are edge-disjoint.
On a cycle do the same if there are at least three marks. For one
or two marks go round at most twice to get three occurrences,
so every edge is used at most twice.

Each charged segment costs at least cT by the local step. At a
source on it, all other kept outputs go into the disjoint trees
outside the retained graph. Its first cost term is therefore paid
by O_v and the tree charges. The second is bounded by I_v+b_v
at the next vertex. Clipping each individual budget at T preserves
a total of at least min(c,1)T per segment. Each budget is used
only a bounded number of times. This proves (1). Integrate against
s T^(s−1) dT from zero to infinity, using

    ∫ min(1,x/T) s T^(s−1) dT = x^s/(1−s),

to get (2).


[Finite checks](check_tail11.py) and [output](tail11.log) cover
1,017,393 marked graphs without self-loops through six vertices
and all 55 supplier selections in the five examples. They test
pruning and payment identities, not the height inequality.
