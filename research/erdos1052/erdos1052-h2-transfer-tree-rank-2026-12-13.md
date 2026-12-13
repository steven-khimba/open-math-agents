# Rank on every spanning transfer tree

Let n be even unitary perfect, a=v₂(n), X_p the full p-power in n,
t_p=v₂(X_p+1) for odd p, and m the number of odd bases.
Put an edge p→q of weight q^v_q(X_p+1) whenever q is odd and divides
X_p+1. The incoming weights at q multiply to X_q and Σt_p=a+1.

Every vertex is reachable from 2. Otherwise the reachable rows have
no outgoing edges to the complement, so their abundance product
∏(1+1/X_p) is at most 2^(Σ_reachable t_p−a) ≤ 1, impossible.

Choose ANY directed spanning tree from 2. Write L for the product of
weights off the tree, w for the number of odd leaves, N for the number
of antichains of odd vertices including the empty one. Let B_p be the
sum of t over the subtree at p, including p. With binary logarithms put

    H = floor(log(2 N L² + 3 L)).

Then m independent differences v of antichain indicators satisfy
|v·B| ≤ H. The corresponding differences of indicators of unions of
their subtrees are independent and have dot products with t bounded
in absolute value by H. In particular

    a+1 ≤ m w^m H,       N ≤ (1+m/w)^w.

Any l<m exceptional subtree costs can be deleted and the gcd of
the remaining B values is at most (l+1) w^l H. This extends the
[seed argument](erdos1052-h2-joint-seed-rank-2026-12-13.md)
to arbitrary depths, including split prime powers. L divides
∏_{odd p} p^(v_p(n)−1). Neither L nor the tree dimensions are
uniformly bounded here, so this does not settle H2.

## The identity

Write O_p and I_p for products of outgoing and incoming off-tree
weights. Define recursively, using tree children only,

    F_p = Z_p O_p ∏_children q (F_q / I_q) − 1     (p odd),
    G = O_2 ∏_children q of 2 (F_q / I_q).

At Z_p=2^t_p we have F_p=X_p and G=2^a+1. Thus the polynomial

    P = 2L G − L ∏ Z_p − 2L

vanishes there. Each expansion choice in G stops at an antichain A
by choosing −1 at its vertices. For U the union of their subtrees
the monomial is ∏_{p outside U, odd} Z_p. Its coefficient in LG is

    (−1)^|A| L ∏_{q in U minus A} I_q / ∏_{p in U} O_p.

Indeed the fully expanded coefficient in G is 1. Stopping removes
the outgoing factors in U and the denominators strictly below A.
The displayed number is integral and has magnitude at most L².
Both correcting terms already have antichain supports (empty and
all children of 2). This proves the coefficient norm bound.

## No nonconstant rescaling

Suppose P vanishes along Z_p=2^t_p x^z_p for all positive real x.
Then G stays strictly positive. Every F_p stays positive too.
Otherwise along a segment from 1 take the first zero of any F_p.
At a child of 2 this forces G=0. Else its parent has value −1,
so crossed zero earlier.

Consequently F_p+1 is at most the fully expanded positive product
in its subtree obtained by omitting every subtraction of 1. This
product is a positive constant times x raised to the subtree sum of
z. It must exceed 1 for every positive x, so every subtree sum is
zero. Subtraction of the child sums gives z=0.

Sort terms by specialised binary exponent a+1−Σ_{p in A} B_p.
Split at consecutive gaps exceeding H. Each lower partial sum at
a split is divisible by the next power of two and smaller in absolute
value by the norm bound, hence zero. Within blocks the consecutive
differences of U indicators must span: an orthogonal nonzero z would
rescale each zero block by a common power of x, just ruled out.
The subtree incidence matrix is triangular with diagonal ones in
parent-first order, giving the asserted rank also for A indicators.

## Width estimate

Partition the odd vertices into w chains by continuing through one
child at every internal odd vertex. An antichain picks at most one
vertex per chain, giving the bound on N by arithmetic-geometric mean.
Each difference row is a sum of w rows, each having at most one +1
and one −1. Any square minor of order j is bounded by w^j by row
multilinearity: each expanded determinant has magnitude at most one
by expansion along a sparse row or zero row sums when none is sparse.

Take m independent rows as a matrix M. The indicator r of all children
of 2 is itself an antichain difference. Express r in the row basis
by replacing one row at a time in the determinant. Each coefficient
has magnitude at most w^m since the denominator is a nonzero integer.
Apply to B to bound r·B=a+1. For the gcd g, take the l discarded
columns of M and one column equal to the remaining columns combined
with coefficients B_p/g. These have rank l+1. In a nonsingular minor
of that order multiply the last column by g and add back the discarded
contributions. Expansion along this column bounds g by (l+1) H w^l.

The exact check in experiments/h2_tree_rank.py enumerates all seven
trees for the five example numbers and checks the identity, block
cancellations and both ranks. It is a finite check only.

## Exact cost of the transfers

The bound H above can be replaced throughout by the floor of the log
of the primitive coefficient norm below. It takes only a linear number
of rational operations on the tree once the off-tree products are known.
In particular, one can bound it above by floor(log(D(2 N E + 3))),
where the following products run over off-tree edges p→q with weight w_pq.
Write T_v for the subtree including v, and b(q) for the parent of q.

    D = ∏_{q outside T_p} w_pq
    E = ∏_{p outside T_{b(q)}} w_pq.

These are exactly the least common multiples of the reduced denominators
and absolute numerators, respectively, of the coefficients of G. In
particular, an edge from an ancestor costs nothing in D. An edge from
anywhere below the recipient's parent costs nothing in E.

To prove this fix q. Only payments into q affect its valuation. In the
coefficient for A, an off-tree payment p→q appears to power

    1[b(q) in U] − 1[p in U].

This follows because q is strictly below a cut vertex precisely when
its parent belongs to U. Different antichains give different monomials,
as the minimal elements of U recover A. If b(q) is outside U, the
largest denominator at q comes from including every possible source
outside the ancestor path through b(q). This is attainable: take U to
be the complement of that path, a union of whole subtrees. There is
no self-payment, so these sources are exactly those with q outside T_p.
If b(q) belongs to U, the largest numerator at q is attained at
U=T_{b(q)}. For a binary parent that cut is forbidden but the proposed
numerator at q is then 1 anyway, attained at the empty cut. These
extrema need not be simultaneous, which is why the statement uses lcm.

Set P₀ = D(2G − ∏ Z_p − 2). Its leading coefficient is D, odd.
For each prime dividing D there is a coefficient of DG coprime to
that prime by minimality of D. Doubling and subtracting multiples of
D preserves this property, so P₀ has content one.

For an exact norm, put R_p = O_p / ∏_{children q} I_q and compute

    M_p = 1[p ≠ 2] + R_p ∏_{children q} M_q,
    c = (−1)^(number of children of 2) R_2.

Disjoint variables make coefficient norms multiply across children.
At an odd vertex the subtraction of one introduces a separate monomial
because the other summand contains Z_p. Thus M_2 is the norm of G,
whose constant coefficient is c. Adjusting the leading and constant
terms gives

    ||P₀||₁ = D (2 M_2 − 1 − 2|c| + 2|c−1|).

The checker compares both lcm formulas, content and this recurrence
against explicit expansion. For the largest example L=125 in all three
trees, whereas (D,E) is (125,1) once and (25,25) twice. For the latter
two trees removing the content reduces the actual log floors from
16 and 14 to 14 and 12 respectively. This still leaves the growth of
the primitive norm and the number of vertices uncontrolled.
