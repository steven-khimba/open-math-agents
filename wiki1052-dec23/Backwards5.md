# A factorial lower bound for simple backwards paths feeding one large return

Assume [rational abc](Height.md) and the bounded radical ancestry
deduction of [DiffuseReturn4](DiffuseReturn4.md), with its
[Path4](Path4.md) inputs. This is a conditional draft. No rank
assumption is needed. All logs are binary.

Take unitary perfect numbers with a=ν₂(n) tending to infinity,
log rad(n) ≤ Ca and one odd row z returning ≥ εa copies to 2.
In the limiting odd ancestry of z put

    b_u = lim log u/a,   H_u = e_u b_u,   w_uv = lim ν_v(X_u+1) log v/a.

Move from v to any supplier u with probability w_uv/H_v, starting
at V₀=z. Write d(v) for the number of suppliers. Almost surely

    (∏_{i<L} d(V_i))^(1/L) / L → ∞.                              (1)

Moreover, if W_L counts only simple backwards paths of length L from z,

    W_L ≥ (ε L/(2C))^L,
    W_L^(1/L) / L → ∞.                                             (2)

Thus even exponentially many simple paths at every depth are insufficient.
Almost surely only finitely many steps use a payment of more than
one copy of its target prime.
With at most B recipients per supplier in this ancestry, the number
of distinct endpoints is at least W_L/B^L. Mergers are otherwise
unrestricted. The original walk in (1) may revisit vertices.

## Occupation bound

Pass to an ultralimit. At each fixed depth all ancestors have positive
base rate, fixed exponents, no binary supplier and finitely many
suppliers, by DiffuseReturn4. Thus the union is countable and

    Σ_u w_uv = H_v,      Σ_v w_uv ≤ H_u − ε [u=z],
    Σ b_u ≤ C,           sup H_u ≤ 2C.

The last bound follows from the line estimate with vanishing
fixed loss. For the original walk use F=w. For a second walk enumerate
all finite simple directed cycles in this countable ancestry.
At each cycle subtract the minimum residual weight on its edges
from every edge of that cycle. Call the decreasing limit F.
Every cycle now has a zero edge. Incoming and outgoing totals
decrease equally at each vertex, also in the limit by domination
by the summable incident weights. Thus for either choice

    J_v = Σ_u F_uv ≤ H_v,     Σ_v F_uv ≤ J_u − ε [u=z].

On vertices with J_v>0 let P_vu=F_uv/J_v. Positive transitions
stay in this set. For the second walk all sampled paths are simple.
For either walk the row vector J satisfies ε δ_z + J P ≤ J.
Iteration and monotone convergence give

    ε Σ_{i≥0} Pr(V_i=u) ≤ J_u,
    E Σ_{i≥0} b_{V_i}/J_{V_i} ≤ C/ε.                               (3)

Since b_v/J_v ≥ 1/e_v, exponents tend to infinity almost surely,
and no vertex is visited infinitely often. Other leaks are permitted.

## Walk probabilities

For each supplier u, abc at X_u+1 bounds the cost of all repeated
copies after the first by b_u on the limiting scale. The bound is
b_u+ηH_u for each fixed η>0 before sending η to zero. Apply this
first to each finite subset of recipients and take the supremum.
Thus Σ_{v:w_uv≥2b_v} w_uv ≤ 2b_u, since an integer multiplicity
m≥2 satisfies m≤2(m−1). By (3), the expected total number of
steps using such edges is at most 2C/ε, even with repeated visits.

In fact let p_i=P_{V_i,V_{i+1}} be the sampled probability.
For v=V_i and u=V_{i+1}, one has

    p_i ≤ b_v/J_v + (w_uv−b_v)/J_v.

The first term sums in expectation to at most C/ε by (3). For
the second, sum first over all visits to v, using (3), then over
u with F_uv positive. This costs at most Σ_{v,u:F_uv>0}
P_vu (w_uv−b_v)/ε ≤ C/ε by the repeated-copy bound. Hence

    E Σ_{i≥0} p_i ≤ 2C/ε.                                          (4)

Use the second walk for (2). The length L distribution is finite.
Its entropy is E Σ_{i<L} −log p_i ≤ log W_L. By Jensen applied
jointly to the random path and a uniform step, the entropy is at
least L log(ε L/(2C)). This proves the explicit bound.
In fact Σ p_i is finite almost surely, so L(∏_{i<L} p_i)^(1/L) → 0.
To see this apply AM–GM after omitting a fixed prefix, take the
upper limit and then send the prefix length to infinity.
For each fixed A>0 the paths of probability ≤ (AL)^(−L)
eventually carry at least half the mass. This proves (2).

For (1) use the original walk. Given V_i=v the expected p_i is
Σ_u P_vu² ≥ 1/d(v) by Cauchy–Schwarz. Thus

    E Σ_{i≥0} 1/d(V_i) ≤ 2C/ε.

The same AM–GM argument proves (1). In fact on almost every walk
d(V_i)/e_{V_i} tends to one. The conditional probability of a
multiple-copy transition is at least 1−d(V_i)/e_{V_i}, and the
sum of its expectations is finite by the preceding count.

## Finite consequence and limitation

For fixed C, ε and L, all sufficiently large a under the hypotheses
have at least the explicit lower bound in (2) for the number of
actual simple odd backwards paths of length L from z. Otherwise take an
ultralimit of violations. Each fixed finite family of distinct
limiting paths occurs simultaneously on the original sequence
on an ultrafilter-large set. The same argument for each fixed A
gives the stronger bound (AL)^L for all sufficiently large L,
then sufficiently large a depending on L. There is no uniform
growth rate here for L as a function of a.

The proof gives no lower bound for the radical cost per path. Rapid growth with arbitrarily small prime rates and extensive
merging remains possible. It does not settle finiteness.

## A finite inequality without any conjectural input

For any unitary perfect n, use unnormalised log weights. Keep the
binary source and delete all edges into 2. At each odd z the
incoming excess is now

    λ_z = t_z − log(1+1/X_z) > 0.

Remove cycles as above. Write D for the following actual cost,
where the source u may be 2 and targets v are odd,

    D = Σ_{v odd} log v + Σ_{uv:w_uv>0} (w_uv−log v).

From z walk backwards on the residual graph until 2. This always
terminates since the graph is finite and acyclic and every odd
vertex has positive incoming excess. Let l_z be the mean length
and M_z the number of simple directed paths from 2 to z in the
original graph. Then

    M_z ≥ (λ_z l_z / D)^l_z.

Indeed (3) on odd vertices holds with λ_z in place of ε, by
using the substochastic matrix killed at 2. The last transition
is charged at its odd target just like every other transition.
The calculation of (4) gives E Σ p_i ≤ D/λ_z, summing over the
steps actually taken. Give each pair of a sampled path and one
of its steps the path probability divided by l_z. This is a
probability measure, with mean step probability at most D/(λ_z l_z).
Jensen bounds the entropy of the complete stopped path from below
by l_z log(λ_z l_z/D). It is at most log M_z, proving the claim.
The bound may be below one. It need not show that l_z is large.

[Checks](check_backwards5.py) on the [five examples](backwards5.log)
test cycle removal, occupation, step costs and the entropy comparisons.
They use floating-point logs and do not test any external theorem.
