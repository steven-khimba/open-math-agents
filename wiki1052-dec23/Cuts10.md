# Many suppliers force large common support inside one class

**Conditional result.** Use the rational-point truncated Vojta input
for curves and products of two curves as in [Classes6](Classes6.md),
the pairwise gcd estimate in [Merge6](Merge6.md) and rational abc.
Use the visible full powers in [Moment9](Moment9.md), with base rates
b_u > 0, full rates H_u = e_u b_u, X_u = u^{e_u}, and total radical
rate at most C. No tightness or ancestry condition is needed for the
estimates. Logs are binary.

The [weighted gcd bound below](#a-weighted-bound-for-many-individual-suppliers)
charges actual pairwise overlap, even within a class of arbitrarily
high degree. In particular on either backwards walk almost every
visit in density has full height at most 1/L or at least L^{4/3−ε}
comparable rows sharing a substantial radical with its shift in
the ball through L.

Group the rows by algebraic dependence over ℚ. Classes may be infinite.
For **any fixed finite selection** of rows, put

    R = lim log rad(∏_u u(X_u+1))/a,
    D_A = (Σ_{u∈A} H_u⁴)^{1/4},

with classes restricted to the selection. Then

    Σ_A D_A² ≤ 261 R².                                                 (1)

This controls the radical of every selected union, including prime
support with vanishing individual rates. In particular Σ_A D_A²
over all visible rows is at most 261 C². A selection of one row
per class has a second moment, and in general Cauchy–Schwarz gives

    Σ_{A finite} Σ_{u∈A} H_u² / √|A| ≤ 261 C².

There is a stronger estimate for the small bases. Retain only rows
with b_u < H_u²/(5C), and recompute D_A on these rows. Then

    #{A : D_A ≥ x} ≤ 64 C/x,
    Σ_A D_A^p ≤ 2·8^p C^p/(1−2^{1−p})     for every p > 1.             (2)

The discarded rows have Σ H_u² ≤ 5C². Thus (2) combines a weak first-moment
bound across classes with the fourth powers inside each class. The proof uses no degree bound.

## A gcd estimate for two whole groups of suppliers

For a finite nonempty group A inside one class let S_A be the union
of the prime supports of u(X_u+1) for u∈A. Write μ for log weight
divided by a and passed to the ultralimit, and W_A = μ(S_A).
For two groups A,B in different classes,

    μ(S_A ∩ S_B) ≤ λ_A + λ_B,                                        (3)

where λ_A is the height per degree on the smooth projective curve
of ℚ(A). In particular λ_A ≤ min_{u∈A} b_u, and likewise for B.
The left side counts the radical of the gcd of the two products,
with no restriction on the number of suppliers or on the targets.

For clarity, the group curve is geometrically integral because the
only elements algebraic over ℚ in the rational sequence field are
rational. Its height rate per degree follows by the curve comparison
of [Merge6](Merge6.md#two-suppliers-sharing-targets). Start with the
reduced union of the poles of all u in the group. The truncated count
is negligible by integrality. The initial count minus log canonical
height has rate at most λ_A, since there is at least one pole and
the canonical degree is at least −2. Add the reduced zeros of every u
and its shift X_u+1. The count increment is at most the height
of the added points, so the resulting difference is at most λ_A.
The same reasoning applies on B.

The product sequence is generic since one coordinate from each group
is an algebraically independent pair. The two boundaries pull back
to a normal crossings divisor, and the log canonical heights add.
Outside a fixed finite set of bad primes, every prime in S_A ∩ S_B
meets both boundaries by reduction of the coordinate maps. The product
count loses one copy there. Nonnegative slack proves (3). This uses
the [class product argument](Classes6.md#the-cost-of-crossing-between-two-classes)
on finite selections, without requiring that a shared prime have
positive rate or be a member of either class.

Within one class the [fourth-moment proof](Moment9.md#proof) gives

    H_u ≤ W_A,                  D_A ≤ 8 W_A.                          (4)

Indeed the line estimate uses only the individual base and shift,
and all selected shift supports fit in S_A. The dyadic argument
there therefore applies with C replaced by W_A, giving fourth-power
constant 4000 < 8⁴. Empty groups can be omitted.

## Group packing

For a nonempty finite selection classify groups with W_A² ≤ 5R λ_A
as the first type. They satisfy

    Σ_{first type} Σ_{u∈A} H_u² ≤ 5R Σ_A |A| λ_A ≤ 5 R².             (5)

For the other groups fix a dyadic band w/2 < W_A ≤ w with
w = R/2^j. Within that band (3) gives for distinct groups

    μ(S_A ∩ S_B) ≤ (W_A² + W_B²)/(5R) ≤ W_A W_B/(2R).

Let B denote the sum of W_A in the band among these groups.
Cauchy–Schwarz on the sum of their support indicators gives

    B² ≤ R (B + B²/(2R)),         B ≤ 2R.

This can be applied before passing to the limit on the finite list.
Consequently Σ W_A² over the second type is at most 4R², by summing
2R w over j≥0. With (4) and (5) this gives 5+64·4 = 261 in (1).

For the small-base selection work throughout with C in place of R.
Every nonempty group is of the second type since

    λ_A ≤ b_u < H_u²/(5C) ≤ W_A²/(5C).

The band count is at most 4C/w, so the number with W_A ≥ y is at
most 8C/y. Also the sum of W_A^p in a band is at most 2C w^{p−1}.
These facts and (4) prove (2). All conclusions extend by finite
partial sums. For the weak bound at equality one may approximate
any finite list with D_A ≥ x from below at x−η, then let η decrease.

For distinct **infinite** classes the bound is stronger still.
In each such class the infimum of b_u is zero. Enlarge any finite
selection in each of finitely many infinite classes by one member
of arbitrarily small b_u. By (3) their original selected supports
have pairwise zero intersection in rate. Thus

    Σ_{A infinite} D_A ≤ 8C.                                          (6)

## A weighted bound for many individual suppliers

The following inequality needs only [Merge6 (2)](Merge6.md#two-suppliers-sharing-targets)
and rational abc. Take any finite set I of rows. Let R be as at
the start, or any larger cap, and let G_uv be the limiting log
**radical** of gcd(X_u+1,X_v+1) divided by a. For u≠v set

    r_uv = [G_uv − H_u H_v/(2R)]₊ / [54 H_u H_v (b_u+b_v)]^{1/3},
    J_u = 1 + Σ_{v≠u} r_uv (H_u/H_v)^{2/3}.

Then 0 ≤ r_uv ≤ 1 and

    Σ_{u∈I} H_u / J_u^{3/4} ≤ 16 R.                                (7)

This uses a separate J_u for each row and charges only the part
of its overlap above the indicated threshold. For example, on
comparable rows a group with at most K significant overlaps
per row has full weight O(R(1+K)^{3/4}) independently of its
cardinality. Taking G_uv with full gcd logs also works since this
only increases J_u. The cardinality bound O(R |I|^{3/4}) from
Moment9 alone has no saving when overlap is sparse.

Put z_u = J_u^{−3/4} and B=Σ z_u H_u. The radical of each shift
has rate at least H_u−b_u by abc and at most H_u by size.
Apply Cauchy–Schwarz to the sum of shift support indicators
weighted by z_u, using Σ b_u ≤ R. The diagonal costs at most B
and the subtracted threshold contributes at most B²/2 after
multiplication by R. Thus

    [B−R]₊² ≤ RB + B²/2 + 2·54^{1/3} R Z,
    Z = Σ_{u≠v} r_uv z_u z_v (H_u H_v b_u)^{1/3}.

Here the sum runs over ordered pairs. We used subadditivity
of the cube root and symmetry in the two base terms.

To control Z put

    p_uv = r_uv (H_u/H_v)^{2/3}/J_u.

Its row sums are at most one. For each ordered pair the exact
factorisation is

    r_uv z_u z_v (H_u H_v b_u)^{1/3}
      = (p_uv z_u H_u)^{5/21} (p_vu z_v H_v)^{9/21}
          (p_uv b_u)^{1/3}.

The powers of H_u/H_v arising from the p factors combine
to (H_u/H_v)^{2/21}, making the two full-height exponents
equal. Hölder gives Z ≤ B^{2/3} R^{1/3}. If B/R ≥ 16, division
by B² would give

    (15/16)² ≤ 1/16 + 1/2 + 2·54^{1/3}/16^{4/3},

which is false. This proves (7). For an infinite selection use
the full J_u on every finite subset, then take the supremum.
An infinite J_u contributes zero on the left.

## Many comparable suppliers on a walk

Consider any walk with expected total visits at u at most H_u/c
for fixed c>0. This includes the walks of [Backwards5](Backwards5.md)
under its assumptions. Fix ε in (0,4/3). Almost surely, apart
from o(L) of the first L visits, each visited u has either

* H_u ≤ 1/L, or
* a sum of r_uv of at least L^{4/3−ε} over distinct rows v in
  its own ℚ-class with H_u/2 ≤ H_v ≤ 2H_u and b_v < H_v²/(5C).

Use R=C for r_uv. In the second case there are at least that
many rows with G_uv > H_u H_v/(2C). For the backwards walks
these rows can all be required to lie in the original ball
through L. They need not be visited by the walk. The cutoff
1/L may be multiplied by any fixed positive constant.

Indeed the rows removed for (2) have finite second moment. By
occupation, the sum of H_u on visits to removed rows is almost
surely finite, so only o(L) such visits can exceed 1/L. Within
one dyadic height band of the remaining rows an independent pair
over ℚ has

    G_uv ≤ b_u+b_v ≤ H_u H_v/(2C),

by the marked product bound and H_u/H_v + H_v/H_u ≤ 5/2.
So r_uv is supported only on same-class pairs in that band.

Fix dyadic N, and a deterministic selection consisting of all
remaining rows with H_u > 1/(2N), optionally restricted to a
fixed ball. Use each dyadic height band separately. In that band
the rows with Σ_{v≠u} r_uv < (2N)^{4/3−ε} have
J_u ≤ 1 + 2^{2/3}(2N)^{4/3−ε}. Therefore by (7) their total
height is O_C(N^{1−3ε/4}). There are O_C(log(2N)) bands.
The expected total visits to these exceptional rows over all
time are O_{C,c}(N^{1−3ε/4} log(2N)). Markov's inequality and
Borel–Cantelli give o(N) such visits almost surely at dyadic N.

To pass to N ≤ L < 2N with the varying ball, fix η>0 and take
a deterministic mesh of integers from N to 2N with successive
gaps at most ηN+1 and O_η(1) points. Apply the same estimate
simultaneously to the balls through the mesh points. The
probability sum remains finite. Take the largest mesh point
M≤L. All visits through M are in the ball through M and its
peers remain available in the larger ball. Disregard the final
at most ηN+1 visits, then let η decrease through a countable
sequence. Without the ball restriction no mesh is needed.

## Arithmetic check

An inline Python check with exact rational arithmetic verified the
three exponents in the factorisation for Z. A numerical check
with seed 3521 tested Z ≤ B^{2/3}(Σ b_u)^{1/3} on 1,200 symmetric
nonnegative matrices of sizes 2 through 40 with zero diagonal and
random positive heights. All passed with tolerance 10^{−10}.
The checks concern the Hölder calculation only.

## Limitation

No estimate here rules out a large finite class with many rows
of small base rate. Within one such class (1) retains the fourth
power, and (7) allows a dense family of nearly extremal overlaps.
The argument gives no universal smaller moment exponent for all
individual rows.
