# A split or repeated forks near almost every sparse height scale

**Conditional argument for review.** This uses the rational-point
truncated Vojta input, with the torus facts of [PrefixTorus](PrefixTorus.md)
and the height and discrepancy conventions in [Rank6](Rank6.md)
and [SaturatedPaths](SaturatedPaths.md). These geometric arguments
and external inputs have not been independently verified here.
All logarithms are binary.

Take unitary perfect numbers with full powers X_v = v^{e_v},
H_v = log X_v, h_v = log v, m = ω(n) and L = log log n.
Include the row at 2. A payment v→w means w divides X_v+1.
Call w split if it has more than one supplier, counting 2.

Suppose m ≤ C L. Fix any positive integer r. For each η > 0
there is a fixed B such that,
apart from at most ηL integer scales j between 1 and L,
with T = 2^j one of the following occurs.

* A supplier v pays a split prime w, with H_v and h_w both
  in [T/B,BT].
* There is a descending path of odd whole payments in the band
  with at least r different forking suppliers. At each counted
  fork the supplier pays both the next path vertex and another
  distinct odd prime by whole payments. Here whole means the
  recipient has just this one supplier. The full heights of all
  path and selected side vertices, and the base logs of every
  selected recipient, lie in [T/B,BT].

In particular long chains of whole payments alone cannot serve
as the alternative to split payments in [PrefixPaths](PrefixPaths.md).
The present result also works with no relation between a = ν₂(n)
and T. More generally the same almost-everywhere conclusion holds
on any set of M dyadic indices with m = O(M), T/log m tending
uniformly to infinity and max H_v/T tending uniformly to infinity,
with exceptional allowance ηM. Hence it also applies on the lower
bands of PrefixPaths. In either version disjoint bands give
linearly many distinct suppliers and distinct recipients
(measured separately).

Here and below the local argument only assumes the sparsity and
tail conditions stated in the next section. No global upper
bound for log n in terms of a is imposed.

## The local setting

If the assertion fails, take bad scales with B tending to infinity.
As in [the scale choice in PrefixPaths](PrefixPaths.md#choosing-the-scale),
one can choose a bad scale per example with the following properties,
for either x_v = H_v or x_v = h_v.

* There are boundedly many values in [T/R,RT] for each fixed R.
* The sum of x_v ≤ T is O(T), and the sum of x_v ≤ δT is
  o_{δ→0}(T) uniformly.

Indeed each row is in O(l+1) bands of width factor 2^l and the
sum of x_v/T over indices with x_v ≤ 2^{−l}T is at most 2^{1−l}.
Markov's inequality with bounds c(l+1)^3 and c 2^{−l/2},
respectively, excludes fewer than ηM/2 indices simultaneously
for all l ≥ 0 if c is sufficiently large. In the first version
one can first omit o(L) extreme indices so T/log m and
max H_v/T tend to infinity, since max H_v ≥ (log n)/m.

We can impose one further requirement in making this choice.
On all odd vertices draw the whole payments from odd suppliers.
This finite graph is a forest oriented from roots to leaves,
since each child has just one supplier and full powers decrease.
For any k ≥ 1 retain vertices with a descending path of at least
k edges. Each leaf in the retained forest has an original subtree
with at least k+1 vertices. These subtrees are disjoint, and the
number of vertices having at least two retained children is at
most the number of retained leaves. Thus at most m/(k+1)
vertices have two children both starting paths of k edges.
Choose k_l so large that the sum of (2l+1)m/(k_l+1) over
integers l ≥ 1 is below ηM/4. These k_l can be fixed using
the bound on m/M. Exclude indices j with any such vertex for
k_l having H_v in [2^{−l}T,2^l T], for every l simultaneously.
This leaves admissible bad indices.

Pass to the sequence field at scale T and use ultralimits. Write
k for the small field, U for its multiplicative enlargement to
all rational sequences of height O(T) with log radical of numerator
and denominator o(T), and K for the relative algebraic closure
of k(U) inside the sequence field. Write ρ(f) = lim log|f|/T and
b(f) = lim h(f)/T with h the ordinary logarithmic height of a
rational. Put ρ(0) = −∞. We call a row visible if 0 < ρ(X_v) < ∞.
There are only finitely many visible rows in every fixed compact
interval of positive rates.

We can exclude the binary row from visibility by discarding
o(M) indices initially. For each visible row v retain the odd
recipients w with positive base rate. They have a unique
supplier by the absence of the first alternative, so their full
powers divide X_v+1 and are smaller than X_v. In particular
the retained children are visible. A priori the list might be
infinite, through rates tending to zero. To address this point
we include a further degree condition in the choice of scales.
If d_v is the number of whole odd children in the original forest,
then Σ d_v ≤ m. The same band count and Markov argument as for
the numbers of rows bounds Σ d_v over [2^{−l}T,2^l T] by
c(l+1)^3 for all l, after increasing c. The retained list is
therefore finite. The second scale bound for h_v controls the
total distinct support of all remaining factors. We have

    X_v+1 = d'_v ∏_{w retained} X_w,       d'_v ∈ U, d'_v ≥ 1.         (1)

Here the d'_v are integers. The resulting descending forest
is locally finite. An infinite descending path has rates tending
to zero by the band count and distinctness. It has fewer than
r forks, since otherwise a finite initial segment and its selected
side children would witness the forbidden second alternative.
Every witness here involves only finitely many strictly positive
rates and hence lies in the expanding bands eventually.

## Finite and infinite descents

Call a row active if its retained subtree is infinite. Every
other X_v belongs to K by applying (1) from the leaves upwards.
Each active vertex has at least one active child by finite degree.
It has at most one by the k_l exclusion, choosing l to cover the
parent and then following each child for k_l steps. Thus an active
vertex has a unique infinite ray. Beyond a finite point on this
ray there are no side children.

On such a purely unary tail write Y = X_v, y_N for the full power
N steps further down, D_0 = 1 and D_j for the product of the
first j multipliers. Then

    Y = D_N y_N − ∑_{j=0}^{N−1} D_j,      D_N ∈ U,
    b(y_N) → 0,       ρ(D_N) = ρ(Y) − ρ(y_N).                        (2)

The rates of D_N are nondecreasing and take infinitely many
distinct values. Such a Y cannot belong to K. Otherwise each
y_N would also belong to K. By parts 2 and 4 of PrefixTorus
each of these integers is a finite sum of U terms with negligible
denominator individually. For the latter assertion use the local
term comparison in part 4 at the supporting primes, since the
whole value is integral. Thus all terms of D_N y_N have rate
at least ρ(D_N). By rate separation in part 3, each distinct
lower rate among the D_j must occur in a fixed representation
of Y. The D_j have the same sign in (2), so they cannot cancel
one another. This is impossible as N grows.

For any active row Y, the finite segment before its unary tail
only changes Y by an invertible affine map over K by (1), since
all side subtrees are finite. Thus every active Y is outside K
and is a bounded power of a prime of positive rate. A diverging
exponent would give Y ∈ U. In using (2) for the original Y below,
we write Y = D_N y_N − B_N with B_N ∈ K and D_N = c D_N^*
where c ∈ K* is a fixed positive integer sequence and D_N^*
is the product on the unary tail, in U. The coefficient c
is a product of the multipliers and side powers before the tail.

## Derivatives in tiny coordinates

In the field argument r now denotes the size of an independent
list, unrelated to the requested fork count. Take any finite
independent list Y_1,…,Y_r of active powers over
K. Their descendants y_{i,N} can be used instead by (2). Write
β_N = Σ_i b(y_{i,N}), so β_N → 0. For a nonzero f algebraic over
K(Y_1,…,Y_r), the following comparison holds for each i,

    b((y_{i,N}/f) ∂f/∂y_{i,N}) ≤ β_N + 2b(f),                         (3)

with zero derivative harmless. All derivatives fix K. To verify
(3), take finite data over k, including any needed elements of K
by algebraic extension from finitely many U coordinates. Begin
with a transcendence basis from those U coordinates and the
small coefficients as in PrefixTorus. On the finite cover with
the y coordinates and f, use the reduced union of the zeros and
poles of the basis coordinates, the y coordinates and f.
The truncated count is bounded by the right side of (3) on the
normalised scale. The top log forms using dlog y_i or replacing
it by dlog f are sections of that same log canonical bundle.
Their ratio is the expression in (3). The height comparison
of [Rank6](Rank6.md#simultaneous-reduction-of-all-late-jacobian-ratios)
gives the bound. Coefficient parameters may be added before the
finite extension, preserving independence by the choice over K.

Every active Z algebraic over this list is **affine linear in
the Y_i over K**. Indeed use its own representation
Z = D'_N z_N − B'_N as in (2). Then

    ∂Z/∂Y_i = (D'_N/D_{i,N}) (z_N/y_{i,N})
                              ((y_{i,N}/z_N) ∂z_N/∂y_{i,N}).

The first factor belongs to (c'/c_i)U and the other factors
together have height rate tending to zero by (3). For any
fixed nonzero derivative, dividing it by c'/c_i therefore gives
an element of U, since multiplication by a member of U does
not affect log radical rate. Thus each derivative is in K.
Subtract the corresponding linear combination of the Y_i. The difference has all derivatives zero,
hence is algebraic over K by separability and belongs to K.

We record two more derivative estimates.

1. For a fixed finite independent list of arbitrary rational
   coordinates W over K, differentiation with respect to any
   one W_i has a bounded cost in real rate on the relative
   algebraic closure of K(W). In particular there is a constant
   c depending only on the list such that

       ρ(∂f/∂W_i) ≤ ρ(f) + c.                                        (4)

   One can use the same c for growing finite lists if the total
   coordinate height rates and |ρ(W_i)| stay bounded. To see it,
   form the product with the W-lines and their axes, allowing
   slack σ ≤ 2Σ b(W_j). Pull back by the finite extension needed
   for f. On a log resolution the zero height of the old top log
   form is at most σ by the count on the old boundary. Adding
   the remaining reduced zero and pole components of f costs at
   most σ in real local height, since the finite count increment
   misses that real contact. The ratio of log forms as in (3)
   now bounds the positive real rate of (W_i/f) ∂f/∂W_i by 2σ.
   This is the proof of [PrefixTorus, part 3](PrefixTorus.md#3-separating-rates)
   with slack retained. Only the displayed heights enter after
   normalisation, since each application uses fixed finite data.

2. At a fixed independent active list one can rescale ∂/∂Y_i
   by a nonzero a_i ∈ K so that for δ = a_i ∂/∂Y_i and any
   f in the relative algebraic closure of K(Y_1,…,Y_r),

       b(δf/f) ≤ 2b(f).                                              (5)

   Choose a_i with b(a_i/D_{i,N}) → 0. It is c_i times a
   diagonal choice of the unary products D^*_{i,N}. For M ≥ N
   their quotient is an integer of rate at most b(y_{i,N}).
   More explicitly choose increasing finite stages on nested
   ultrafilter-large sets so at stage j the first j products
   exist, their individual rates are within 1/j of their limits,
   and the jth has log radical at most T/j. Use the largest
   available stage up to the sequence index. The resulting
   product has the stated properties by divisibility. Now
   δf/f equals the expression in (3) times a_i/(D_{i,N}y_{i,N}).
   Send N to infinity after taking height rates. This proves (5).

## Finitely many independent upper rows

Let

    C = ∏_{H_v>T} (1+1/X_v) = 2 ∏_{H_v≤T} X_v/(X_v+1),
    F_R = ∏_{T<H_v≤RT} (1+1/X_v).

The height of C is O(T) by the lower-scale sum bound, and
its denominator has small log radical. Indeed every lower
supplier's positive-rate target is whole and lies below it,
so cancels there. The small and nonvisible parts cost o(T)
by the two lower-scale estimates. For every fixed R > 1,

    0 < C/F_R − 1 ≤ 2m 2^{−RT},                                      (6)

since max H_v/T tends to infinity. The product F_R has a fixed
finite list along the ultrafilter. Call its rows upper, allowing
all fixed R. There is at least one such row because b(C) is
finite and C > 1.

There must be an active upper row. Otherwise F_R ∈ K for all R.
If C were transcendental over K, (4) with coordinate C applied
to C−F_R would contradict (6). Thus C ∈ K and by PrefixTorus,
parts 2 and 4, C has a fixed finite expansion into U terms.
But the positive expansion of [PrefixPaths](PrefixPaths.md#keeping-the-starting-count-independent-of-the-path-length)
applies to the finite descents for each F_R. Explicitly put
z_v = 1/(X_v+1). At a leaf this is 1/d'_v, otherwise it is
(1/d'_v) ∏_w z_w/(1−z_w), with one quotient for each child.
Expand these expressions from the leaves up, and finally ∏(1−z_v)^{-1}, by positive geometric sums.
For each fixed R take enough terms to get error of rate at most
−R, possible since the finite set of z_v has strictly negative
rates. For any one fixed upper row of rate x and integer j
with jx < R the expansion contains a positive summand of rate
−jx from its jth power. Choose j missing from the finite rate
list of C, then R > jx and truncations of order at least j.
Separation of U rates contradicts (6).

Next C is algebraic over K and finitely many active upper rows.
Otherwise select from each F_R an independent basis of its active
rows over K. In (4) take C as one additional coordinate. The
others can be replaced by descendants of total height rate at
most one by (2). Differentiation in C holding these coordinates
fixed annihilates F_R. Thus (6) again contradicts (4) with a
constant independent of R.

Fix a finite independent active list Y_1,…,Y_r of upper rows
over which C is algebraic, with K understood. In fact **all**
active upper rows are algebraic over this list. If not, add
one such independent Z and extend to a basis for any larger
finite F_R containing it and the original list. Differentiate
in Z holding the other basis rows fixed. Formula (4) holds with
a uniform constant by replacing the additional rows other than
Z by arbitrarily small descendants. By the affine conclusion
above, δ²X_v = 0 for each row in F_R, where δ denotes this
derivative. Write

    Jδ(f) = δ(δf/f).

Then Jδ is additive on products, Jδ(C) = 0 and

    Jδ(1+1/X_v) = (2X_v+1)(δX_v)² / (X_v²(X_v+1)²) ≥ 0.              (7)

These are identities in the ordered sequence field. The term
of Z is strictly positive of a fixed finite real rate. However
(4) twice on (6) gives ρ(Jδ(C/F_R)) ≤ −R+O(1). Positivity in
(7) contradicts this for large fixed R. In particular r ≥ 1.

## Only finitely many active primes in the lower numerator

Here we give the valuation detail needed when arbitrarily many
paths might cross the cut. For any active power Z = p^e, let
w_p be the moving order ν_p. Its value on nonzero rational
sequences of height O(T) is a bounded integer, hence fixed
along the ultrafilter. Write b_p = ρ(p) > 0.

We claim that w_p is trivial on K. Moreover, on any independent
active list W_1,…,W_s over K containing Z, the centre on the
affine coordinate space over K is precisely the generic point
of Z = 0. Start with a fixed finite collection of coefficients
in K, enlarged as needed, and replace the independent list by
tiny descendants t_i at depth N, as in (2). In these coordinates
W_i = D_i t_i − B_i with D_i,B_i ∈ K. The t_i are p-units
for N large. Each D_i is a p-unit since its U part has small
support and its other factors are nonactive side powers whose
primes differ from the active prime p. In particular B_i
is integral at p by this identity. For the coordinate Z,
its B_i is a p-unit as well.

Suppose first a witness in K has nonzero w_p. On the old K
model include this witness and all D_i,B_i, resolving their
maps to the line and exposing their zeros and poles. The model
is saturated, since a finite subset of K is obtained by finite
extension from a finite torus of small-support coordinates,
then boundary enlargement. At the centre the old boundary has
s₀ ≥ 1 components because of the witness. On adding the t-lines
with axes the slack is at most Σ_i b(t_i). Their axes miss
the centre. The extra equation D_i t_i = B_i for the coordinate
Z gives at least one further condition beyond the s₀ components,
since its coefficients are units at the old centre. Thus the
centre has codimension at least s₀+1. Blowing up its smooth
generic locus gives positive log discrepancy and costs at least
b_p in normalised height. This contradicts Σ_i b(t_i) < b_p
for N large. Here the local order is an integer and the formula
for the discrepancy in codimension d through s₀ boundary
components is d−s₀, as in [Rank6](Rank6.md#the-local-calculation-at-a-moving-prime).
This proves triviality on K.

Now the centre on the old model is generic. All affine changes
from t to W are invertible over K. Any further independent
equation at Z = 0 would give codimension at least two in the
open torus over the old field. Taking its finite coefficients
into the model, the same blowup gives a contradiction. This
proves the claim. As usual the centres and fixed open conditions
are considered on each fixed model before taking the ultralimit.
At the moving prime p the local order is the order of the ideal
at that centre, since the finite coordinate orders are bounded
integers and p tends to infinity.

Apply this to active lower powers Z with w_p(C)>0. If Z were
independent over K(Y_1,…,Y_r), apply the claim to the enlarged
list. The valuation would be trivial on K(Y_1,…,Y_r), hence
also on its algebraic extension containing C, impossible.
Thus Z is an affine linear polynomial in the fixed Y by (3)
and its consequence. Replace a basis entry by Z using a nonzero
linear coefficient. The claim now identifies the reduction on
the original Y-space with the generic point of its affine
hyperplane Z = 0.

Fix once a nonzero polynomial relation for C with coefficients
in K[Y_1,…,Y_r] and nonzero constant coefficient P(Y).
Reduction at p shows P vanishes along that hyperplane, so Z
divides P. Distinct p give distinct hyperplanes, since
proportionality over K is impossible by triviality on K and
the distinct prime supports. Thus **only finitely many** such
active Z can occur. This does not assume any bound on the number
of physical crossings in n.

## Opposite signs of the second logarithmic derivatives

Let Q be the product of those finitely many active lower powers
Z with w_p(C)>0. They occur in the reduced numerator to their
full exponents. Indeed an offsetting lower payment would come
from a visible supplier, hence would give the whole power.
A positive-rate prime here is odd, so the factor 2 in the
lower product is irrelevant.

For each fixed ε > 0 we can write

    C = Q c_ε W_ε,      c_ε ∈ K*,      b(W_ε) → 0 as ε → 0.           (8)

Indeed the denominator of C is in U. In the numerator retain
the finitely many lower rows with H_v ≥ εT. If the base rate
is zero its contribution is in U. Otherwise the power is
present in full or absent by the same nonsplit argument.
All nonactive full powers belong to K. After removing Q the
remaining small rows cost at most the sum of H_v ≤ εT divided
by T in the ultralimit, which tends to zero. This proves (8)
for sufficiently small ε. In particular W_ε is algebraic over
K(Y_1,…,Y_r), regardless of the rows used to construct it.

Choose δ as in (5) for one fixed Y_i. Since δc_ε = 0,
(5) applied to (8) shows

    b(δ(C/Q)/(C/Q)) ≤ 2b(W_ε).

Let ε decrease. The fixed derivative ratio therefore belongs
to k and is killed by δ. Hence

    Jδ(C) = Jδ(Q) = − Σ_{Z|Q} (δZ/Z)² ≤ 0,

where the sum is over the indicated active powers, all affine
linear. On the other hand (4) and (6) make the difference
Jδ(C)−Jδ(F_R) of rate at most −R+O(1). For all large R the
sum (7) for F_R includes the fixed strictly positive term of
Y_i, since δY_i = a_i ≠ 0. This forces Jδ(C) > 0, the final
contradiction.

## An unrestricted counting formulation

For every ε > 0 and positive integer r there is a constant B
such that for **every** unitary perfect n the number of deficient
integer indices between 1 and L is at most εm + O_{ε,r}(1).
Here deficient means the band with factor B has neither of the
two configurations. Indeed if L < εm there is nothing to show.
Otherwise m ≤ L/ε, while L ≤ m + O(log m) by the elementary
suffix iteration of [Mixed6](Mixed6.md). Taking η small enough
in the first result and enlarging the additive constant handles
all m. In particular with q the maximum number of disjoint bands
having one of the configurations, the greedy packing bound gives

    L ≤ εm + (1+floor(2 log B)) q + O_{ε,r}(1).

Thus sparse exponential growth requires many separate witnesses
even when arbitrarily long paths are allowed. The estimate
leaves families with L = o(m) and families with many split
targets or repeated forks open. It does not settle finiteness.

## Finite checks

An inline Python test enumerated rooted forests with vertices
in topological order through eight vertices, allowing each
vertex any earlier parent or none. It verified the bound on
vertices with two retained children in 362,879 forest and depth
cases, 10,595 having a nonzero count. Symbolic differentiation
in SymPy checked (7) and the negative second log derivative
for a general affine function. These tests cover the finite
counting and sign identities only.
