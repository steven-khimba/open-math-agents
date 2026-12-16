# Allowing both Pell coordinates

Let t+s√23 = u = (5+√23)(24+5√23)^k, and let x=P₂₃(t).
Here t²−23s²=2. Consider a fixed rational function of t,s with rational
coefficients taking the value of an intervening powerful integer infinitely
often. This is a wider class than rational functions of t alone.

## Reduction to Laurent polynomials

Put K=ℚ(√23), and let σ be its nontrivial automorphism. Substitution of
t=(u+2/u)/2, s=(u−2/u)/(2√23) gives a rational function R(u) over K with
R^σ(2/u)=R(u). It must be Laurent. To see this, write R=N/D with coprime
integral polynomials (after clearing denominators) over K. On the given
subsequence D(u) divides N(u), and thus a fixed nonzero resultant or Bézout
constant. Remove all factors u from D. The remaining polynomial V has nonzero
constant term. Since u has norm 2, the absolute norm of V(u) is bounded.
But the conjugate of V(u) tends to the nonzero conjugate constant term while
u tends to infinity. Hence V is constant.

Now x=(u²³+(2/u)²³)/4096. Since |R−x²|<4x on the subsequence, exponents
greater than 23 in R agree with those of x², and σ gives the corresponding
lower exponents. Thus

    W(Z)=4096² Z^46 R(Z)=Z^92 + terms of degrees 23 to 69 + 2^46.

Its multiset of nonzero roots is invariant under r ↦ 2/σ(r) for any
extension of σ. In particular at the ramified prime over 23, σ admits a
lift fixing the residue field in an algebraic closure.

## Simple roots and the abc input

Assume the homogeneous separable binary-form radical estimate from abc ([Theorem 0.4](https://www.math.tau.ac.il/~rudnick/courses/open%20problems%202018/abc.pdf#page=5)):
at coprime integer arguments of height H a squarefree form of degree n has
radical ≫ H^(n−2−ε) when nonzero. Pass to an infinite subsequence with
k=2l+j, j fixed in {0,1}. Write v=a+b√23=(24+5√23)^l and v'=a−b√23.
Then vv'=1, a,b are coprime and u=c v/v' with c=(5+√23)(24+5√23)^j.
The form

    L(a,b)=(vv')^46 R(c v/v')

has rational coefficients by conjugation and is homogeneous of degree 92.
Neither v nor v' is a factor, and the substitution preserves multiplicities
of the roots of W by an invertible linear fractional change. If a simple
irreducible factor J of degree h exists, clear fixed denominators. All primes
outside a fixed finite set dividing J(a,b) must divide it to exponent at
least two, since coprime homogeneous factors at primitive inputs share only
primes dividing a fixed resultant. Thus rad(J(a,b)) ≪ H^(h/2).
Apply the binary estimate to J(a,b)(a²−23b²), whose radical at these
arguments is just rad(J(a,b)). This gives ≫ H^(h−ε), impossible.
This reduction assumes the stated abc consequence.

Consequently W=F²D³ over K with monic F,D and D squarefree, obtained by
using the odd exponent roots in D. Write d=deg D and f=46−3d/2.
If d=0 the Laurent square root is F(u)/(4096u²³). Under conjugation it
is fixed or negated. In the fixed case a rational square which is integral
is an integer square. In the negated case this argument alone would not
suffice, but the gap forces F(Z)=Z^46+cZ²³±2²³ by expansion at both ends.
The negative sign gives a square root of the form
(u²³−(2/u)²³)/4096 + c/4096. For such an intruder the constant c is
anti-invariant, and its rational multiple of √23 must be compatible with
integrality. This case is treated separately below.

## Valuations at 23 for d positive

Let r run over the roots of F,D counted with respective weights 2,3.
Then f+d≤45. The two gaps give Σ w r^j = 0 for 1≤|j|≤22 by Newton's
identities at both ends. Hence any Laurent polynomial U supported on
[−22,22] satisfies Σ w U(r)=92 [Z⁰]U.

All roots are units at 23. Otherwise the involution gives equal counts of
roots outside and inside the unit circle, so there are at most 22 outside,
counted in F D. If fewer than 23 remain, apply the moment identity to
Z^(−s) times the monic product over all f+d roots, where s is the number
remaining. The exponent range is allowed and the constant coefficient is
nonzero because the product of all outside roots strictly dominates all
other terms in that symmetric sum. This is impossible.

If s≥23, write I for the monic product over these s remaining roots and O
for that over outside roots. Choose B of degree <deg O such that I B ≡ Z²²
mod O. Its coefficients all have absolute value <1. Indeed, in the quotient
by O, multiplication by Z⁻¹ in the basis of powers starting at 1 has integral
matrix and is nilpotent modulo the maximal ideal: all nonconstant coefficients
of O/O(0) lie in that ideal. Moreover Z⁻¹ itself has all coefficients in
the maximal ideal, directly from O/O(0). Thus Z²²/I, written as
(Z⁻¹)^(s−22) times the product of (1−r/Z)⁻¹ for the remaining roots,
has all coefficients in the maximal ideal. Now Z^(−22) I B selects exactly
the outside roots. Their weight, an integer between 1 and 46, must have
valuation strictly greater than v₂₃(92)=1. This is impossible.

For integral unit roots, select any residue group by CRT modulo the monic
products of its and the other roots in FD. Use the remainder of Z²² on
the selected group and 0 elsewhere. Dividing by Z²² gives an integral Laurent
selector in the allowed range. Thus each group weighs a multiple of 23.

## Residue enumeration

Normalise the residue variable by dividing by 5. Conjugation then acts on
centres by inversion, and Frobenius also preserves the multiplicities.
The product of all normalised roots with weights is 1. Thus the fixed
centres ±1 have even weight. Nonfixed pairs have weight 23 or 46 at each
member. There can be at most two pairs. If two pairs are exchanged by
Frobenius their combined factor has the form
Z⁴+iZ³+(j+2)Z²+iZ+1, with X²+iX+j irreducible modulo 23.

For a group of multiplicities f₀,d₀ put m=max(f₀,d₀,2min(f₀,d₀)).
After lifting its centre to an unramified extension of K at 23, the two
centred factors have nonleading coefficients divisible by π=√23. This
uses Hensel factorisation by residue group. For either factor of degree n
the centred power sums of orders >n are divisible by π². For orders 1 to
min(f₀,d₀) cancellation of weighted sums modulo π² need not hold separately.
For higher orders the following sharper fact applies. Every weighted
centred power sum of order >m is divisible by π³ for the test below provided
the first-order perturbations cancel within each group.

To check cancellation, take the weighted evaluation of Laurent polynomials
supported in [−22,22] modulo π². It vanishes identically since 23 divides
92. The constant term of each group's Taylor expansion contributes a multiple
of 23. Only derivatives through order max(f₀,d₀) remain at first order in π.
Ordinary interpolation can separate these derivatives if the sum of
1+max(f₀,d₀) over groups is at most 45. For larger sums use the weaker
bound 2max(f₀,d₀) instead. When interpolation applies, the first-order
coefficients beyond the smaller degree vanish in the larger factor by
Newton identities for orders not divisible by 23. In the tests that can
exclude a case every group has maximum degree below 23. Then at second
order the log derivative of each centred reverse factor has contributions
from its own second-order coefficients through its degree, and products
of first-order coefficients through twice the smaller degree. This gives
the stated m. For a larger maximum degree, the test below is automatically
satisfied when a factor contains (Z−α)²³ and the overall degree is ≤44,
since the middle coefficients of (Z²³−α²³) times a polynomial of degree ≤21 vanish.

Let L be the product of the linear factors raised to m+1 at each centre.
For deg L≤44, the weighted evaluation of Z^(−j)L vanishes modulo π³
for deg L−22≤j≤22 by the preceding Taylor argument, including for negative
powers as roots are units. Therefore L_j=0 modulo 23 in that range.
When deg L>44 no condition is imposed. The enumeration in torus.py only
needs the sharper estimate when deg L≤44 and all group degrees are below 23,
where interpolation indeed applies. This is a necessary test only.

## Eliminating d=0 and d=2

For d=0 with negative sign, put y=(u²³−(2/u)²³)/4096. Then
y²=x²−2 and y is a rational multiple of √23, hence an integral multiple
since 23 is squarefree. The shifted root y+c/4096 must likewise be an
integral multiple of √23 if its square is integral. But the interval of
allowed positive square roots is (x−2,y), of length <2<√23. This is
impossible.

For d=2 write D(Z)=Z²+bZ+c, c≠0. Change variables to Z=√c Y over ℂ and
divide by the leading coefficient to obtain
W₁=A(Y)²(Y²+hY+1)³ with A monic of degree 43 and h=b/√c. Let
g_j=[T^j](1+hT+T²)^(−3/2). At infinity the 22 vanishing coefficients
give A_(43−j)=g_j for j=0,...,22, and at zero they give A_j=A_0 g_j
in the same range. The overlap gives g₂₁=A_0 g₂₂ and g₂₂=A_0 g₂₁.
Consecutive coefficients cannot both vanish, by differentiating the
generating function to get

    (j+1)g_(j+1) + (j+3/2)h g_j + (j+2)g_(j−1) = 0

for j≥1, with g₀=1. Thus A_0=±1 and A is reciprocal up to that sign.
From W₁(0)=1 we get c^46=2^46 and c=±2 in the real field K.
For c=−2, h is purely imaginary, so odd g_j are imaginary and even g_j
real. This contradicts g₂₁=±g₂₂≠0. For c=2 the reciprocity of W₁ gives
R(Z)=R(2/Z), hence R is a polynomial in (Z+2/Z)/2 with rational coefficients
by the original conjugation symmetry. This is exactly the case excluded
in [rigidity.md](rigidity.md).

## Remaining cases

The [computed list](torus.log) records each group as (weight per centre,
number of centres, multiplicity in D, exponent used in L), followed by
the count of choices. The two-centre and one-centre weights refer to
the reductions of roots, not to different Pell families. In particular
the residue test still admits every even d from 4 through 30 for a single
centre of weight 92. Proving impossibility for this ansatz would still
leave varying intruders uncontrolled.

The [continuation](torus-finish.md) analyses all the surviving residue patterns.
