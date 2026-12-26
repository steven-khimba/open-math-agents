# A local obstruction from a whole binary divisor

Use binary logs. Let n be unitary perfect, a=ν₂(n) tending to infinity,
X_p=p^ν_p(n), and t_p=ν₂(X_p+1) for odd p. A payment p→q to an
odd prime is the entire q-part of X_p+1. A recipient is split when
it has at least two suppliers, including 2. A branching row here is
**odd** and has at least two distinct odd recipients.

**Unconditional written result.** Fix an odd integer l≥1 dividing a
and put b=a/l. Suppose the number of split primes and the number
of branching rows are bounded. The following three conditions cannot
hold together.

1. All but o(a) bits of 2^b+1 occur on a bounded number of primes.
2. On each branching row all but o(a) bits of its odd output occur
   on a bounded number of primes.
3. log rad(n)=O(a).

The other factors of 2^a+1 are entirely unrestricted. In particular
if odd outdegrees are bounded as well, a linear radical cap forces
the bits of **every** such divisor to escape every fixed number of
prime factors by a positive proportion. Equivalently for fixed bounds,
l and k, there is ε>0 such that any k primes miss ≥εa bits for all
sufficiently large a. In the first formulation the same constant
can be used for the alternative of missing ≥εa bits on some
branching row, for fixed bounds on the retained counts.

In fact under 1 and 2, without 3, some subsequence has arbitrarily
long contiguous blocks of prime rows with log sizes uniformly
(λ+o(1))a, for a fixed λ>0, and total intervening binary cost o(a).
This does not bound a in general. It allows both a diffuse binary
factorisation and a single branching row with many substantial
outputs.

The new step is a common rational weighting in the finite-digit case.
It lets the [digit argument](FixedPaths.md) use only **part** of the
binary row. The complement need not have small abundance denominator.
The argument also permits a partial payment at every selected top.

## 1. Keeping the scale bounded

Discard all but a fixed number of payments on each branching row as
in 2. The total discarded log weight is o(a). In each nontrivial
strongly connected component of the remaining odd graph, each
vertex has at least one internal outgoing edge. Its cycle rank
(number of edges minus number of vertices plus one) is bounded by
one plus the sum of the excess outdegrees at the branching rows.
Thus [Feedback (1)](Feedback.md) gives max log X_p=O(a).
That proof works for arbitrary discarded edges by replacing each
edge with an outside source and sink of the same weight. In
particular no bound on binary degree is required.

## 2. A bounded list of paths with unrestricted external inputs

Colour the binary copies from 2^b+1 separately. This is possible
since l is odd. Start with the bounded list from 1, marking each
recipient of a retained coloured payment. In the remaining odd
graph follow every edge from those recipients. Include its endpoint
and continue. A reachable odd row has only o(a) bits of output
outside the reachable set, in total over all such rows.

Mark every reached split prime and every reached branching row.
Also mark the reached recipients of retained edges from branching
rows. Cut every retained odd edge incident to any marked vertex.
Every unmarked reached row receives its full power from one
retained predecessor, since it is unsplit and was reached by an
odd edge. Before cutting, each unmarked row has at most one odd
output and none was discarded there. The uncut links are pure,
X_i+1=2^t_i X_next, so powers strictly decrease. There are boundedly
many paths including marked singletons. Indeed every unmarked
path begins just after a marked row of bounded retained outdegree.
A path ends at a head. Every retained edge between paths goes
from a head to a top, since an unmarked recipient of a cut edge
has a unique predecessor. Payments discarded from branching rows
cannot enter the interior of a path.

Take subsequences fixing path labels and all limiting log rates
(log size divided by a) of tops, head-to-top payments, coloured
payments and path costs. Here and below limits can equivalently
be taken along a nonprincipal ultrafilter. Keep just positive-rate
tops reached by positive-rate coloured payments and then by
positive-rate head payments. Every output omitted from their heads
has total log size o(a), as there are boundedly many paths. Every
retained top j receives a coloured part B_j, payments P_ij from
retained heads i, and one aggregate of **all** other inputs. These
are powers of the same prime, allowing 1. Use actual coloured
payments to retained tops, including any previously omitted copies.
Then

    2^b+1 = D ∏ B_j,                       log D=o(a),
    X_i = 2^s_i c_i ∏ P_ij − V_i,          log c_i=o(a).

Here X_i denotes the top, c_i the remaining odd head output, s_i
the sum of the path's binary costs, and V_i the sum of 2^u over
the cumulative costs u before each row, starting with u=0.
One can include discarded head-to-top payments in P_ij. They
have zero rate.

Let H_i>0 be the top rate, S_i the cost rate and P the matrix
with entries rate(P_ij)/H_j. Then H=S+PH and P is column
substochastic. The coloured shares make their columns deficient.
Every column can reach a deficient column along reversed payments.
Consequently the spectral radius is less than one, as in
[FixedPaths §1](FixedPaths.md). This uses reachability solely
from the chosen divisor.

## 3. If there are few high rows

Suppose for every fixed η>0 the number of selected rows of log
size ≥ηa stays bounded. As in [PathAccumulation §1](PathAccumulation.md),
the limiting positions u/a in each list can accumulate only at
H_i. This follows directly from log X_row=log X_i−u+O(1) by
telescoping the partial abundance. A row of nonzero P has positive
head rate. Hence on such a row V_i/X_i tends to zero, since
V_i<2^s_i and S_i<H_i.

Use the small field k, the binary shift field F and the sequence
field K of [FixedPaths §§2–4](FixedPaths.md). In each column use
the incoming parts above, including the arbitrary aggregate.
A **single** integer functional L on the additive group of all
the finitely many incoming rates, cost rates, 1/l and, when finite,
all limiting digit positions, can be chosen arbitrarily close
after rescaling to their real values. Indeed this finitely
generated subgroup of the reals is free abelian. Approximate
the values on a basis by rationals and clear denominators.
Preserve strict positivity of all positive rates and of the
positive differences H_i−u_limit in the finite case.

On each column divide the restriction of L by the positive
generator of its image to get a primitive functional. Construct
the kernel parameters T as in FixedPaths §3. Set

    h_i = L(H_i),        Q_ij = L(rate(P_ij))/h_j,
    f_j = L(rate(B_j))/h_j,         M_ii = 1+V_i/X_i.

The column normalisations cancel in these ratios. We have
Qw<w for a positive vector w by choosing the approximation
close enough to P. Also MQw<w eventually by the head observation
above. The parameters T are algebraically independent over F(V)
by FixedPaths §§2–4. In detail the narrow-box count uses only
powers of distinct column primes, including the aggregates.
The monic reductions at 2 use the displayed top equations with
small c_i and the strict weight inequality. They make the main
variables algebraic over the reduced kernel parameters, regardless
of where the aggregate came from. The right-hand gap argument
for digits uses only the accumulation property just proved.
These steps do not use full column sums or the binary equation.

Every derivation vanishing on k and T therefore satisfies, writing
z_i=∂X_i/X_i,

    ∂P_ij/P_ij = Q_ij z_j,          ∂B_j/B_j = f_j z_j.

This follows from the actual monomial representations modulo
small factors, since only the main variable in each column is
differentiated. The inverse of I−MQ exists and is nonnegative.
Furthermore fᵀ(I−MQ)⁻¹ is strictly positive in every coordinate,
by the finite positive-rate paths from coloured inputs. These
are statements in the ordered sequence field, obtained at actual
indices by the convergent geometric series for each matrix.

If some limiting digit set is infinite, apply the derivation of
[PathAccumulation §3](PathAccumulation.md) fixing F, with ∂V_i≥0
and at least one strict inequality. Extend it fixing T and then
to K in characteristic zero. The top equations give

    (I−MQ)z = −(∂V_i/X_i)_i.

Thus fᵀz<0, whereas differentiating the coloured product gives
fᵀz=0. This rules out the infinite case even with arbitrary
external inputs.

## 4. The finite-digit case

When each limiting position set is finite, group the digits at
each position r as 2^floor(ra) times a positive element of k.
Indeed after scaling, all exponents lie uniformly in [−o(a),o(a)]
and there are at most a+1 summands. Use just the finitely many
binary shifts for these groups, the s_i and b. Define on their
field over k

    ∂(2^u) = L(lim u/a) 2^u,            ∂k=0.

This is well defined. In every finite Laurent relation the terms
at each distinct limiting rate vanish separately. After collecting
a rate, any nonzero coefficient relative to one representative
shift is in k*, so the largest surviving rate dominates all others
in real absolute value. The proposed rule thus respects every
relation by additivity of L. Extend fixing T and then to K.

Differentiating the top equations and using h_i=L(S_i)+∑ Q_ij h_j
now yields

    (I−MQ)(z−h) = ((h_i V_i−∂V_i)/X_i)_i ≥ 0.

Each digit rate is at most H_i, and the zero digit alone gives
strict positivity. Consequently fᵀz≥fᵀh=L(1/l). But the exact
coloured product gives

    fᵀz = L(1/l) 2^b/(2^b+1) < L(1/l).

The strict comparison takes place in the sequence field before
passing to any real limit. This contradiction replaces the usual
small-denominator argument, which would fail for the unrestricted
complement.

## 5. Conclusion

Thus some positive scale has unboundedly many rows on a single
pure path along a subsequence. The prime-block argument of
[FixedPaths §6](FixedPaths.md) applies verbatim using the O(a)
height bound and the total binary budget a+1. It uses classical
real logarithmic forms. This proves the claimed radical divergence.

## 6. Other divisors and local hypotheses

The same proof works with any divisor Y of 2^a+1 of positive log
rate y having a representation

    Y = ∑ d_i 2^u_i

with boundedly many positive rational coefficients of log height
o(a) and integer shifts O(a). Include their rates in the domain
of L and preserve their strict comparisons with y. Positivity
gives y=max lim u_i/a. In §4 the exact logarithmic derivative is
a weighted average of L(lim u_i/a), hence at most L(y). This
already contradicts the strict inequality fᵀz>fᵀh=L(y).
Thus even one large divisor of bounded binary weight supported
on boundedly many primes is enough. In particular a prime factor
of positive log rate with bounded binary weight suffices.

Only the reached region matters for the graph bounds. It suffices
to have boundedly many reached splits and reached branching rows
after deleting odd edges of total log weight o(a) there, and
bounded retained outdegrees there. For the height bound apply
Feedback to the reachable subgraph with all external inputs as
sources, **provided their log sum is O(a)**. Alternatively assume
the reached heights are O(a) directly. Under a linear radical cap
and the original global branching hypothesis, the split bound
therefore need only hold on the reached region. In particular
condition 2 and a bounded global count of branching rows suffice
for the height argument irrespective of global split count.
