# Shrinking the target in Shiu's square-gap argument

**Update.** The [quadratic refinement](quadratic-tail.md) of the [lattice estimate](lattice-tail.md) extends the range
below to every 0<α<2/7 unconditionally. It uses this same fixed-core
argument and replaces the moving-tail calculation.

This written argument adapts the [A119242 proof indexed by LTS Wiki](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/proofs/oeis-a119242.lean#L753-L821).
It needs no abc hypothesis. It counts near-progressions, with no
conclusion that any of them have exactly equal gaps.

Fix a squarefree integer D≥2, for instance 23. Put s_b=b√b, λ_b=1/s_b.
For a fixed 0<α<1/14, let δ=X^(−α). Among integers X≤x<2X count those
satisfying

    0 < {x λ_D} < δ λ_D,
    {x λ_b} ≥ 2λ_b   for every other squarefree b≥2.

As X tends to infinity this count is asymptotic to

    X δ λ_D · ∏_{b≥2 squarefree, b≠D} (1−2λ_b).

The product is positive since the factors are positive and Σλ_b converges.
For every such x, put a=⌊xλ_D⌋ and Q=a²D³. Then

    (x−2)², (x−1)², Q

are consecutive powerful numbers for large X. Indeed Q has square root
in (x−δ,x), and two distinct multiples of s_D cannot lie in (x−2,x).
Every powerful non-square is u²b³ with squarefree b≥2. The condition on
its square root lying in (x−2,x) is exactly {xλ_b}<2λ_b for a positive
multiple, since x>2. Only (x−1)² is an interior square. The difference
between the second and first gaps is 2−(x²−Q), of magnitude at most
2+4Xδ. In particular the ratio of the two gaps is 1+O(X^(−α)).

## Fixed set of other cores

Here is a proof of the required conditional equidistribution. For a finite
list of distinct other squarefree b, the numbers 1, λ_D and the λ_b are
linearly independent over ℚ by independent sign characters of the
multiquadratic field (also used in [A119242](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/proofs/oeis-a119242.lean#L95-L116)).
Write β for any fixed integral combination of the other frequencies.
For every ε>0 and nonzero integer h,

    ||hλ_D+β|| ≫_{β,D,ε} (1+|h|)^(−1−ε),

where ||·|| denotes distance to the nearest integer. For β=0 use
quadratic irrationality. Otherwise apply the [Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/Subspace.pdf)
to the independent forms h, k, hλ_D+βk−m on integer triples (h,k,m),
with k=1 and m nearest. A violation for arbitrarily large |h| would put
infinitely many such triples in a single proper rational subspace. Divide
its equation by h and take the limit m/h→λ_D. Irrationality forces both
the h and m coefficients to vanish, which is impossible since k=1.
Use exponent ε/2 in the theorem to absorb fixed height constants.
Independence excludes any exact zero apart from the trivial frequency.

For a fixed smooth compactly supported function f on ℝ periodise
f(t/ρ) with ρ=δλ_D. Its Fourier coefficients are ρ times the Fourier
transform of f at ρh, hence O_A(ρ(1+ρ|h|)^(−A)) for any A. Weight
integers x in the stated interval by this periodic function at xλ_D
and multiply by exp(2πiβx). The term h=0,β=0 gives
(X+O(1))ρ∫f. The remaining terms contribute O_ε(ρ^(−ε)) for 0<ε<1:
on a block H≤|h|<2H the frequencies hλ_D+β are separated modulo 1
by ≫1/H, by quadratic irrationality. Summing reciprocal distances to
zero gives O(H^(1+ε)+H log(2H)) by bounding the closest point separately.
Use the geometric progression estimate and sum the dyadic blocks with
the displayed Fourier decay. The h=0,β≠0 term is O_β(ρ).

This error is o(Xρ). Sandwich the target interval by smooth minorants
and majorants of the unit interval after scaling. For nonnegative smooth
weights the Fourier calculation and the Weyl criterion give the volume
of any fixed box of the other coordinates, since the boundary has
measure zero. Let the integrals of the two approximations tend to one.
This proves the claimed formula for every fixed finite list.

## The moving tail

Choose γ>2α with (11/2)γ+3α<1 and put B=X^γ. Fix M>D. For b>B a
hit means some positive integer a satisfies x−2<a s_b<x. Each a
permits at most two x. Thus the total contribution of these b is

    O(Σ_{b>B} X/s_b) = O(X/√B) = o(Xδ).

For M<b≤B squarefree, count by the potentially interfering multiple
y=a s_b with 1≤a≤2X/s_b. Write u={y}, v={yλ_D}. Since
x=⌊y⌋+j for j=1 or 2, the thin target requires

    {v + (j−u)λ_D} ∈ (0,δλ_D).

On the unit square these strips can be covered by O_D(δ^(−1)) squares
of side δ. Subdivide the u-axis into pieces of length δ; over each piece
the v range has length at most 2δ before splitting at the seam.

For a square of side δ use the product of two translated Fejér kernels
of order H=⌊1/(2δ)⌋, multiplied by C/H². In one dimension the kernel
is (1/H)|Σ_{j=0}^{H−1} exp(2πijt)|², at least 4H/π² for |t|≤1/(2H)
by the sine formula. The product thus majorises the box for fixed large
C. All coefficients are O(δ²) with both frequency indices of size <H.

The frequencies s_b(p+qλ_D) for |p|,|q|<H, including zero, are separated
modulo 1 by ≫_D b^(−9/2) H^(−3). Indeed for any nonzero difference
(p,q) choose the nearest integer m. Multiplying
s_b(p+qλ_D)−m by D² gives an algebraic integer in ℚ(√b,√D). It is
nonzero by linear independence of 1,√b,√(bD), since b and D are distinct
squarefree integers greater than one. Its other three conjugates have
absolute value O_D(b^(3/2) H). Take the norm to obtain the spacing.

By summing reciprocal distances to zero in increasing order and using
the geometric progression bound as above, the number of a in each box is

    O_D(δ² (X/s_b + b^(9/2) H³ log(2H))).

Multiply by the number of boxes and sum over M<b≤B. This costs at most

    O_D(Xδ/√M + B^(11/2) δ^(−2) log X) = O_D(Xδ/√M) + o(Xδ).

First let X tend to infinity and then M tend to infinity. The finite
box counts and the union bound give the asserted asymptotic.

## The missing scale

For an exact progression the target must satisfy x²−Q=2, equivalently

    {xλ_D} = 2 λ_D / (x+√(x²−2)).

This lies at scale 1/X, whereas the argument only shrinks to X^(−α)
with α<1/14. For instance the degree-7 and degree-15 examples show why
one cannot simply apply the tail bound to the exact Pell solutions.
The proof counts over all integers x. It does not presume uniform
distribution along an exponentially sparse sequence.
