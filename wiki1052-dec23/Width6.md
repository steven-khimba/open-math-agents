# Distinct primes even with unrestricted merging

Use the bounded-radical ancestry in [Backwards5](Backwards5.md).
The first result requires only that ancestry and the rational abc
bound on repeated copies. The second uses the two-line truncated
Vojta inequality as well. The external inputs and geometric
deductions are conditional. All logs are binary.

Take a sequence with a=ν₂(n) tending to infinity, log rad(n) ≤ Ca,
and one odd z returning t_z ≥ εa to 2. In an ultralimit put
c=lim t_z/a, b_v=lim log v/a. Write D_i for the odd primes at
shortest backwards distance i from z, m_i=|D_i|, R_i=Σ_{D_i} b_v.
Each layer is finite, and Σ R_i ≤ C. Put D₀={z}.

## A bound for the actual number of vertices

Regardless of the number of mergers,

    Σ_{i≥1} 1/m_i ≤ 2C/c,        Σ_{i=1}^L m_i / L² → ∞.            (1)

Here the quotient in the second expression divides the whole sum.
An explicit lower bound for that sum is c L²/(2C). More precisely
the same argument applies to any consecutive block of layers with
only the local radical costs on the right. This strengthens the
simple path count in a different direction. Large numbers of paths
need not by themselves imply large numbers of distinct vertices.

Indeed the incoming weight to the ball of radius i−1 from outside
is at least c, by summing the column identities and the outgoing
inequality with the leak at z. Every such edge goes from D_i to
D_{i−1}, since an edge into a closer vertex would shorten the
distance. Hence

    c ≤ Σ_{v∈D_{i−1}} b_v d_i(v) + R_i ≤ m_i R_{i−1}+R_i,          (2)

where d_i(v) counts distinct suppliers in D_i. The cost of copies
after the first is at most R_i by the row abc calculation in
Backwards5. In particular m_i is positive. Divide by m_i and sum
to get (1) by Cauchy–Schwarz, using the vanishing tail sum on the
last half of the layers for divergence.

If the width is nondecreasing then m_i/i tends to infinity. Without
monotonicity the conclusion applies in density. For each fixed B,
only o(L) of the first L layers have m_i ≤ Bi, since those indices
have summable reciprocals. The limiting statements transfer to
finite prefixes by fixing the length first, as in Backwards5.

### Uniformity issue

A bounded sum of reciprocals alone need not have uniformly small
tails across a family of graphs. Thus for arbitrary graphs the
preceding divergence is pointwise. What transfers immediately is
the explicit c L²/(2C) bound with c replaced by ε at each fixed L,
and the existence, for every A and starting depth, of a depth
within a uniformly bounded range where A L² is attained. Indeed
use disjoint dyadic blocks. Each block (L/2,L] on which the total
through L is below A L² costs at least 1/(4A) in reciprocal sum.
More than 8AC/ε such blocks cannot all fail. This last assertion
needs only fixed finite layers and hence transfers to actual n.

## Faster growth unless one algebraic class dominates per recipient

Work over the field k of height o(a) in the sequence field. Within
D_i group suppliers by algebraic dependence over k. This is an
equivalence relation since every supplier has positive base rate,
hence is transcendental over k. For each v in D_{i−1} independently
keep the largest group among its D_i suppliers, breaking ties
arbitrarily. Let r_i(v) count the discarded suppliers and put

    U_i = Σ_{v∈D_{i−1}} b_v r_i(v).

Then

    U_i² ≤ 2(m_i−1) R_i R_{i−1},    Σ_{i≥1} U_i / √m_i ≤ √2 C.       (3)

For two suppliers x,y in distinct classes the total base rate of
their shared recipients is at most b_x+b_y. Use the independent
product of the two lines marked at the axes and their power shifts
as in [TwoTerminalCircuit](TwoTerminalCircuit.md#budgets-on-finite-sets).
The shifts have fixed exponents at each fixed depth. The radical
of their union loses at least one copy per shared recipient.
Summing over unordered pairs in distinct classes costs at most
(m_i−1)R_i. At v write d=d_i(v) and let the class sizes be n_j.
The number of those pairs sharing v is

    (d²−Σ n_j²)/2 ≥ d(d−max n_j)/2 ≥ r_i(v)²/2,

with zero contribution for d=0. Multiply by b_v and apply
Cauchy–Schwarz. This gives (3) after using 2√(xy)≤x+y.

In particular if U_i is bounded below away from zero eventually,
then Σ 1/√m_i converges and the ball size divided by L³ tends
to infinity by Jensen on the last half of the layers. Conversely,
if m_i=O(i²), for every δ>0 the indices with U_i≥δ have summable
reciprocals. Outside these indices the incoming weight after
retaining one class per recipient is at least c−δ−R_i. Moreover
discarding any fixed number K of suppliers per recipient costs
at most K R_{i−1}+R_i=o(1). Thus bounded class sizes cannot
account for this concentration. [Path5](Path5.md) excludes a
single infinite rank-one set, but allows arbitrarily large finite
classes changing with the layer. The choice of class here may
depend on the recipient even within a layer.

## Finite version of the first estimate without external inputs

Use actual binary logs. Let h be the shortest distance from z
backwards to 2. For 1≤i<h put

    B_i = Σ_{v∈D_i} log v,
    Q_i = Σ_{u∈D_i} log((X_u+1)/rad(X_u+1)),
    λ_z = t_z − log(1+1/X_z).

Also put B₀=log z. Every odd vertex leaks positive weight to the
binary row after subtracting its own abundance increment. Thus
the same boundary count gives

    λ_z Σ_{i=1}^{h−1} 1/m_i ≤ Σ_{i=1}^{h−1} (B_{i−1}+Q_i/m_i).

All statements here permit arbitrary cycles in the original graph.
If h=1 the sum is empty. Existence of h follows from the same
positive leak on the whole backwards closed set if 2 is absent.

[Exact finite checks](check_width6.py) verify the multiplicative
cut estimates on [15 layers and four adjacent pairs](width6.log)
in the five examples. They also check the accounting T_i≤E_i+E_{i+1}
in [Growth6](Growth6.md) before the binary source enters. These
tests do not verify the asymptotic or external inputs.
