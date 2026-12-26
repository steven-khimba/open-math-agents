# Level cuts including the binary column

Let n be an even unitary perfect number. Use binary logs for heights and let
X_i run over the full prime powers including X_0=2^a. There are m odd
vertices. Write x_ij for the log of the j-th prime part of X_i+1,
H_i=log X_i for odd i and H_0=a+1. Thus each column sums to H_j.
Put M=max H_i and c=log(4(m+1)).

**For every fixed real r>1** we have

    Σ_j H_j^r − Σ_ij x_ij^r ≥ (1−1/(2^r−1)) M^r − O_r(c M^(r−1)).    (1)
    Σ_ij x_ij log(H_j/x_ij) ≥ 2M − O(log²(2M)).                        (2)

Zero terms are omitted. These extend the periodic argument of
[Entropy](Entropy.md) through the binary scale. They allow any number of
paths and impose no upper bound on log n. For r=2 the sum of products
of distinct suppliers at a common recipient, counting ordered pairs,
is at least (2/3)M²−O(cM). Below we also show that a large gap in the
[return tail](ReturnTail.md) forces a *single simultaneous flow* from
small odd vertices into the largest binary suppliers.

## Balancing and the cut

Set δ_i=log(1+1/X_i), so Σ δ_i=1. Add separate parallel payments of
weight δ_i from 0 to each odd i. The resulting edges y have equal row
and column sums L_i=H_i+δ_i for odd i and L_0=H_0. Put A=max L_i.

For any nonempty set S of vertices with L_i≥t, let I and O be the
integer products of the original entering and leaving payments.
Cancellation gives

    2^[0 in S] O / I = ∏_S (1+1/X_i).

The excess over one is at least 1/I by integrality and positivity.
It is at most 2 Σ_S 1/(X_i+1) by taking the reciprocal product.
Since X_i+1≥2^(t−1), log I≥t−c. Thus for 0<t≤A

    F(t) = c + Σ_{L_i<t≤L_j} y_ij ≥ t.                                (3)

The same cut estimate holds with H in place of L, using original edges.

## Moments

Write b=(1−1/(2^r−1))/(r−1) and use natural logs for the continuous
limit r=1, where b=2 ln 2. Define

    C(y,L)=y(L^(r−1)−y^(r−1))/(r−1),     f(z)=C(z,1),
    g(u)=((u−1)−(u^r−1)/(2^r−1))/(r−1),    1≤u≤2.

At r=1 these are y ln(L/y), −z ln z and b(u−1)−u ln u. Extend g
periodically with period one. It is concave on [1,2], nonnegative
and zero at both endpoints. Put V(t,F)=t^r g(F/t). For fixed F≥t,
writing F/t=u+k with 1≤u<2 and k a nonnegative integer gives

    F t^(r−2) − r b t^(r−1) − ∂_t V = k(1+g'(u))t^(r−1) ≥ 0.

Indeed the minimum of 1+g' on this interval is
r(1−2^(r−1)/(2^r−1))/(r−1), with limit ln 2. Integrate between jumps
by continuity across periodic breakpoints.

Order vertices by increasing L, breaking ties arbitrarily. For each
upward edge from i to j use part of C(y,L_j) to pay the integral of
y t^(r−2) from L_i to L_j. The remainder is C(y,L_i).
At vertex i let U be its upward outgoing sum and W its downward
incoming sum. Grouping the remainders and the whole downward costs
there yields at least

    L_i^r (f(U/L_i)+f(W/L_i)) ≥ L_i^r f(d),
    d = fractional part of ((U+W)/L_i).

The inequality follows by concavity with fixed sum, minimising at an
endpoint of the feasible interval. The jump of F is U+W−L_i, processing
ties one at a time. By concavity and periodicity the increase of V is
at most L_i^r g(1+d). Indeed a shift by d has greatest increment starting
at 1 on the unwrapped interval, and a shift wrapping past 2 has greatest
increment ending at 1+d. Moreover g(1+d)≤f(d) since

    (1+d)^r − 1 ≥ (2^r−1)d^r,

by monotonicity of (x+1)^r−x^r at x=1/d≥1. The endpoint d=0 and r=1
follow by continuity. Thus the costs pay for all positive jumps.

Integrating from c to A when A>c, starting just after any jumps at c
and ending before any jumps at A, gives

    Σ_edges C(y,L_target) ≥ b(A^r−c^r) − O_r(c^r) − c ∫_c^A t^(r−2) dt.

Here the initial potential is O_r(c^r) and the terminal one nonnegative.
For r>1 multiply by r−1 and remove the artificial payments. Increasing
the column heights added at most r A^(r−1) to their r-th moment. For
r=1 the change in natural entropy is at most ln A+1+ln(m+1), by
Σδ_i=1 and concavity. Since m≤a+1≤M, (1) and (2) follow, including
the trivial regime A≤c by enlarging constants.

The leading constants are sharp for balanced graphs satisfying (3).
Take a peak A=2^N and leaves 1,1,2,4,...,2^(N−1), each joined both
ways to the peak with its full weight. The cut bound holds with c=1.
Only the peak contributes. The geometric series gives the constants
in (1) and (2). Arithmetic realisability is a separate question.

## Simultaneous routing into the top k binary suppliers

Order odd vertices by decreasing t_i=x_i0. Put R=Σ_{i>k} t_i,
T=t_k−1, D=(T−R−c)_+. Use only the original odd-to-odd edges, with
capacities x_ij. **There is a flow of value D into the first k vertices**
such that, simultaneously for every 0<s≤T, at least (s−R−c)_+ units
originate at vertices H_i<s. This statement is vacuous for D=0.

Indeed every target has H_i≥T and H_0≥T. For any cut separating all
odd vertices H_i<s from the targets, add 0 to the target side. Every
vertex there has H_i≥s. The original entering capacity is at least
s−c by the cut argument. At most R enters 0, proving the odd cut
bound. Apply max-flow min-cut with the low vertices connected to a
common source and the targets to a common sink by sufficiently large
capacities. Introduce the low vertices in increasing height groups,
augmenting the previous flow to a maximum at every stage. Simple
augmenting paths never reverse a source edge, so earlier injections
are preserved. Equivalently take a maximum additional flow in the
residual network and discard its cycles. Stop at total D, truncating
the last augmentation as needed. This treats all real s since the
source sets are nested with finitely many distinct values.

In particular for D>0, integrating the number of paths crossing each
level upwards, weighted by their flow, gives

    Σ_{i,j odd} x_ij [min(H_j,T)−max(H_i,R+c)]_+ ≥ D²/2.              (4)

Every path starting below s ends at or above s. Since x_ij≤H_i for odd
i,j, the left side is at most

    Σ_{j odd, H_j>R+c} (H_j²−Σ_i x_ij²).

The same proof allows any nonnegative density on the interval [R+c,T].
Unlike a bound on total column defects, the routing assertion forces
connectivity to the specified targets. When returns already have
geometric tails D can vanish, and the moment bound permits a large
binary contribution. These estimates alone do not rule out that case.
