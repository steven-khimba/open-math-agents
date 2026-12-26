# A radical bound for arbitrarily many matched binary contributions

**Proposed conditional theorem for Erdős 1052.** This uses the
truncated Vojta input and the curve and product arguments of
[TerminalRadical](TerminalRadical.md) and [SaturatedPaths](SaturatedPaths.md).
These inputs and their applications have not been independently
verified. No surface factor classification or summability of the
limiting graph is required here. Logs are binary.

For unitary perfect n let a=ν₂(n), X_v=v^e_v its full powers,
H_v=log X_v, and t_v=ν₂(X_v+1) for odd v. Remove 2 and the seeds
(primes dividing 2^a+1). On the remaining vertices allow edges
y→z when z divides X_y+1. A matching uses each source at most once
and each target at most once. A target may itself be a source.
Give y→z weight t_z, and for fixed C>0 let M_C be the maximum
matching weight using edges with H_y≤C t_z. Write M for the
maximum without the height test.

As a tends to infinity,

    log rad(n) ≥ 2a + M_C − o_C(a).                                  (1)

There is no bound on the number of vertices, on log n, or on how
small individual shares t_z/a may be. If log n=O(a), then

    log rad(n) ≥ 2a + M − o(a).                                      (2)

In either case one may also allow a row y with no selected incoming
edge to serve arbitrarily many distinct targets if they all divide
y+1 and e_y is odd. Such a row needs no height test in (1). The
target restriction still holds. In particular with log n=O(a),
if all but o(a) binary units have such a combined assignment,
log rad(n)≥3a−o(a) and log n≥4a−o(a). A fixed shortfall below
this radical bound requires a proportional unmatched weight,
including possible loss on seeds and their direct recipients.

The proof below addresses a conflict in charging individual edges.
An incoming edge might have to use its target's budget, which the
outgoing edge also wants. Just summing individual edge bounds
would count that prime twice.

## A bounded path at its own scale

For each odd row put u_v=log(v+1)−t_v≥0. For a fixed number of
edges, consider any directed simple path or directed simple cycle
with distinct odd vertices and H_y≤C t_z on each selected edge.
Only the factorisations and divisibilities along the edges are
needed here. As T=Σ_edges t_z tends to infinity,

    Σ_vertices u_v ≥ T − o_C(T),                                    (3)

with the length bound also fixed. To prove uniformity suppose the
loss is at least εT along a sequence. Work at scale T, with K the
field of rational sequences of negligible height. Every source has
height ≤CT and each target has log base ≤CT. Write b,c,s for the
limiting log base, binary payment and u, divided by T, so s=b−c.

Discard edges with c_z=0, losing no limiting weight. The remaining
pieces are disjoint paths or cycles. Each target has b_z≥c_z>0.
Each source has positive b_y and fixed exponent. Otherwise apply
[SaturatedPaths (2)](SaturatedPaths.md) at scale H_y comparable
to T, starting with y^e_y and taking the integer z dividing its
shift, with prime set {2}. This contradicts positive c_z because
t_z=ν₂(z+1) for t_z>1. A final target need not have bounded
exponent.

Partition a piece into maximal consecutive blocks of primes on
one curve, meaning transcendence degree one over K. This is an
equivalence relation among these transcendental elements. In a
cycle start just after a change of class, unless the whole cycle
is one block. Charge to each block its internal edges and the
edge leaving the block if present. Let that exit have target w.

**Exit estimate.** Each vertex v of the block satisfies s_v≥c_w
when there is an exit. Start with the v-line marked at 0,∞,−1,
whose slack is at most s_v by the height and truncated count
comparison. This also holds if e_v is even since then t_v=1.
Adjoin the last vertex of the block algebraically and expose its
full shift. If it is v itself just expose the shift. These steps
cannot increase slack. The independent w-line marked at 0,∞,−1
now costs at most −c_w in slack since w is already covered.
This proves the assertion.

**Internal edges.** Call a vertex fast if s_v<c_v. If the block
contains no fast vertex, pay each internal edge from its target.
The first vertex is free to pay the exit by the exit estimate.
For a whole cycle with no exit use every target once.

If the block contains a fast vertex, use the common curve of the
block with the reduced union of all poles. The proof of
[TerminalRadical (4)](TerminalRadical.md#two-prime-estimate)
works at scale T, using the fast vertex to force one pole and
a rational centre at 2. In a positive parameter with this centre
at zero, every vertex is an irreducible polynomial up to scalars
with positive leading coefficient. Every internal target takes
value −1 at zero because its c is positive. Thus it has a positive
root in a real closure. Its polynomial divides the supplying shift
by the evaluated Bézout argument there. At the positive root the
supplier takes value −1, so the target divides the supplier plus
one. In particular each internal arrow v→z satisfies s_v≥b_z
since the binary part of v+1 has at least t_v bits. Pay each
internal edge from its source. The last vertex can pay the exit.
A singleton block needs only the exit estimate. This proves (3).

## Arbitrary lengths and the global budget

The selected graph is a disjoint union of paths and cycles. For
fixed L≥2 keep components of at most 2L edges. In every longer
component number the edges consecutively and delete a residue
class modulo L of least total weight. This costs at most T/L
in that component and leaves paths of at most 2L edges, including
the possible wrap around a cycle. Distinct surviving components
share no vertex.

It suffices to work on sequences with log rad(n)=O(a), since
M_C≤a+1. The number m of odd prime factors is then o(a) by
the factorial bound. Fix ε>0. Apply (3) with relative loss ε
to all remaining components above its fixed threshold. The total
weight below threshold is O_{C,L,ε}(m)=o(a). Thus the original
matched weight is at most the sum of u_v over its vertices plus
(ε+1/L)(a+1)+o(a). Let ε decrease and L grow after taking the
limit. For the optional shared rows set all their edges aside
first. Their sources occur nowhere in the remaining graph, and
each u_y pays all its set-aside t_z up to Σ log(1+1/z), by
divisibility of the product of those z into the odd part of y+1.
The total error is o(a).

Seeds cost a+o(a) in log radical by the line inequality at 2^a,
and have t_v≤2 by the seed order test in TerminalRadical. The
identity Σ t_v=a+1 therefore gives

    Σ_nonseed u_v = log rad(n) − 2a + o(a).

This proves (1). From an unrestricted matching delete edges with
H_y>C t_z except the optional shared rows. Their total weight is
at most (log n)/C by distinctness of the sources. For log n≤Ba
let C grow after applying (1), proving (2).

## Fixed-list strengthening

If a bounded number of targets carry a+1−o(a) binary units with
an unrestricted matching, the bound is strict by a fixed positive
fraction of a, even without log n=O(a). Indeed under radical rate
at most three every individual H_y is O(a) by the line inequality.
Keep the positive limiting targets. Their matched edges satisfy
a common fixed height test. The block argument and the optional
linear charges use only finitely many nonseed vertices, whose
surplus sum is strictly below one by the
[reserve argument](StrictPair.md#why-the-finite-surplus-inequalities-are-strict).
This is a contradiction. The same sequential argument gives fixed
η,δ>0 for at most k matched targets of total weight ≥(1−η)a.

## Checks and limitations

[Lean](DiffuseMatching.lean) checks the block accounting, rotation
average, final addition and discarded weight ([log](DiffuseMatching.log)).
[Integer tests](check_diffuse_matching.py) compare the ordinary
maximum matching with exhaustive enumeration on the five known
examples and all 4,096 loop-free directed graphs on four vertices
with fixed target weights. They also check 4,500 long path and
cycle partitions ([output](diffuse_matching.log)). These are finite
controls. They do not prove the geometric input, a lower bound
on M for unknown n, or a contradiction for larger radicals.
