# A lattice count for the two adjacent square gaps

[The quadratic integer refinement](quadratic-tail.md) improves the range below
to α<2/7 unconditionally and α<1/3 under the stated abc assumptions.

The asymptotic in [the Shiu adaptation](shiu.md) holds throughout
**0 < α < 1/4**. This replaces only the moving-tail estimate. The
fixed-coordinate argument there works throughout 0 < α < 1 by choosing
its ε sufficiently small. No abc hypothesis is used here.

Fix squarefree D≥2. Write λ_j=j^(−3/2), H=X^α and let M>D be fixed.
The claim we need is that among integers X≤x<2X satisfying

    0 < {xλ_D} < λ_D/H,

at most O_D(X/(H√M))+o(X/H) have {xλ_b}<2λ_b for some squarefree b>M.
All constants below can depend on D. Choose η>0 so small that
4α+30η<1, and write E=X^η. The crude count in shiu.md handles
b>H²E at cost O(X/(H√E)). Split the rest into dyadic blocks B≤b<2B
with B≤H²E, starting at M. Always exclude b=D.

## Box and ranks

For a b with at least one such hit, the integer vector (x,u,a) with
u=⌊xλ_D⌋, a=⌊xλ_b⌋ belongs to the symmetric box

    |x|≤2X,   |u−xλ_D|≤1/H,   |a−xλ_b|≤2/B^(3/2).

Let K count all integer vectors in this box. The span has rank 1, 2 or 3.
We may charge each hit to K. In rank 3 we have K ≪ X/(HB^(3/2)),
so summing contributes O(X/(H√M)) over all blocks.

Here and below use the following elementary volume argument. Let T be
the linear map dividing each displayed form by its bound, so the box
becomes the unit cube in the supremum norm. For rank j independent
lattice vectors in this cube, their half-open parallelepiped lies in
the j-fold dilate. Translating it by the points of any one coset of
their span over ℤ gives disjoint interiors inside the (j+1)-fold dilate
in the real span. Summing over the cosets of this sublattice in the
section lattice shows K is at most a dimension constant divided by the
section covolume. For rank 3 this is |det T|=HB^(3/2)/(4X).

For the remaining ranks write L_b=X/(HK). If L_b>BE then summing K
over that block costs O(X/(HE)). Otherwise split further into dyadic
classes L≤L_b<2L, so L≤BE. In these classes K≥X/(H³E²) tends
to infinity, so bounded K has already been discarded. There are O(log² X) classes since K is
polynomially bounded. In each class it suffices to show that the
number of possible b divided by L is O(X^(−c)) for some c>0.

We use the spacing ||jλ_D|| ≫ 1/|j| for nonzero integers j. This
follows by taking the norm after clearing the fixed denominator. Hence
among 1≤|j|≤J, at most O(Jρ) have ||jλ_D||≤ρ, with no additive constant:
include the zero phase in the spacing bound and then exclude it from
the count.

## Rank one

Choose the primitive generator (x₀,u₀,a₀) with x₀ positive. The original
hit has a>0, so a₀>0. The largest positive multiple in the box is
(K−1)/2, comparable to K. Dividing by this multiple gives

    1≤x₀ ≪ HL,   ||x₀λ_D|| ≪ L/X,
    |x₀−a₀ b^(3/2)| ≪ HL/X,   1≤a₀ ≪ HL/B^(3/2).

Here HL/X≤H³E²/X=o(1). Spacing gives O(HL²/X) possibilities for x₀.
Indeed existence of x₀ already forces HL² ≫ X.
For given x₀,a₀ at most one b works, since consecutive b^(3/2) are
more than one apart. The number of b divided by L is therefore

    ≪ H² L²/(XB^(3/2)) ≤ H² √B E²/X ≤ H³ E³/X.

## Rank two

Let (p,h,k) be a primitive integer normal to the plane. The section
covolume after applying T is |det T| times the Euclidean length of
T^(−transpose)(p,h,k). Indeed a basis of the integer plane extends to
a unimodular basis by adjoining a vector with dot product one with the
primitive normal. The cross product of its first two vectors is therefore
the normal up to sign, and transforms by the stated cofactor formula.
The volume bound now gives

    |h| ≪ HL/B^(3/2),   |k| ≪ L,
    |p+hλ_D+kλ_b| ≪ L/(XB^(3/2)).                         (1)

Here h and k are both nonzero for large X. If k=0 and h≠0 the quadratic
spacing bound forces X B³ ≪ HL², impossible for L≤BE. If h=0 and
k≠0, put t=p. Squaring (1) gives |b³t²−k²| ≪ L²/X=o(1), impossible
since this is a nonzero integer. If both vanish, (1) contradicts |p|≥1.

In general put t=p+hλ_D. Then

    |t| ≪ L/B^(3/2),       |b³t²−k²| ≪ L²/X.

The latter quantity is nonzero since √b is not in ℚ(√D). Multiplying
b³t²−k² by D⁴ gives an algebraic integer in this quadratic field. Its
other conjugate is O(H²L²), by the bounds on h and t. The norm gives

    X ≪ H²L⁴,    hence B ≫ X^(1/4)/(√H E).

In particular L/B^(3/2)≤E/√B=o(1), so p is determined by h. Applying
quadratic spacing to h gives at most O(HL²/B³) possible h, and if
there is one then B ≪ HE².

For fixed h and hence fixed t, the rationals k²/b³ lie within
O(L²/(XB³)) of t². Distinct b give different rationals, since their
squarefree parts as rational square classes determine b. Their denominators
are at most (2B)³, so they are separated by at least (2B)^(−6).
Thus the number of b per h is O(1+L²B³/X). Dividing the combined
count by L gives

    ≪ HL/B³ + HL³/X
    ≪ HE/B² + HB³E³/X
    ≪ H²E³/√X + H⁴E⁹/X.

Both terms save a fixed power of X by the choice of η. This finishes
the sum over ranks and proves the tail claim.

## What it gives for #938

For every fixed 0<α<1/4 there are asymptotically

    X^(1−α) λ_D ∏_{squarefree b≥2, b≠D} (1−2λ_b)

integers x in [X,2X) satisfying the target and both-slot exclusions.
Each supplies a consecutive powerful triple with gap difference
O(X^(1−α)). Equivalently, relative to the size N of the first term,
the absolute defect is O_ε(N^(3/8+ε)) along infinitely many triples
for every ε>0. This does not imply equality of the gaps. A fixed
absolute defect would already require a target at the much smaller
scale 1/X in the square-root coordinate.

## Verification

The estimates received a separate mathematical review. [LatticeTail.lean](LatticeTail.lean)
checks the integer numerator separation and the cleared norm identity.
It reuses the [squarefree uniqueness proof from A119242](https://wiki.lefttosolve.com/api/decl/566878).
The asymptotic is a written argument. Run `bash check.sh LatticeTail`
for the [Lean audit](LatticeTail.log). For finite samples with α=1/5,
`python3 lattice_check.py` compares a sweep over all interfering multiples
with the separate integer square-root test on each target. See the
[sample log](lattice_check.log). These checks do not certify a limiting
exponent or extrapolate an exact progression.
