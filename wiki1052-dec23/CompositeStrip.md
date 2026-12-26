# A subtree bound for arbitrary binary exponents

**Proposed extension of [TreeStrip](TreeStrip.md).** Keep the seed
Z a prime power, as in the unitary perfect application. Then

    Σ log₂ Q_i ≤ (z(1−z)+o(1))a ≤ (1/4+o(1))a

for arbitrary a→∞. Compressed trees are allowed. The hypotheses on
the selected trees are unchanged. In particular this still requires
negligible total omitted inputs and outputs on those trees and a
bounded list of vertices carrying all but o(a) of their binary cost.
There is no bound on log n. The proof is a research draft.

## Reduction to one moving family

Suppose strict failure. Use the rational rates and least common
denominator d of TreeStrip. Write T=2^floor(a/d), u=2^(a mod d)
fixed by extraction. Use the unique irreducible factor f of
1+uT^d carrying the prime of Z. By [Genus3](Genus3.md), with
D=deg f, the product of the monic tree polynomials is a divisor

    Q | f(T)^j − w,     H=deg Q,     1≤H<D/2,                   (1)

for some fixed j≥1 and a moving rational w. In particular there
are infinitely many distinct rational values w with such a rational
divisor, giving a component of genus at most one by
[Faltings' theorem](https://ocw.mit.edu/courses/18-782-introduction-to-arithmetic-geometry-fall-2013/bb7d15e5b09a2af2f480847680378699_MIT18_782F13_lec1.pdf).
We use the full divisor condition including multiplicities
and the strict half-degree inequality proved in that note.

When f is a binomial with positive coefficients, the outer-circle
argument of TreeStrip works verbatim with f replacing 1+uT^d.
The other factors have the following form up to a scalar,

    f(T)=F(c T^l),     c>0 algebraic,     D=b l,   b=deg F.

The b−1 critical points of F are simple, with nonzero critical
values distinct even after raising to the j-th power. Also
F(0)≠0, F'(0)≠0 and F(0)^j differs from those powered values.
We now prove these assertions, which are key for composite d.

## All irreducible factors, including the split at two

Write M for the odd part of gcd(a,d), l₀=d/M and s=(a mod d)/M.
Put l₀=2^e L with L odd. Then gcd(s,L)=1. With x=2^s T^l₀,
factor 1+x^M into Φ_(2h)(x) for h dividing M. A root α of
the substituted factor satisfies α^l₀=−ζ/2^s with ζ a primitive
h-th root of unity. Thus E=ℚ(ζ)⊂ℚ(α) and E is unramified at 2.
The valuation of α forces L to divide its degree over E.

First exclude e≥2 with ν₂(s)=1, taking ν₂(0)=∞. Then α^L times
a suitable power of ζ is a root of X^(2^e)+2^(−s), irreducible
by the dyadic argument of [TwinStrip](TwinStrip.md#an-irreducible-binomial).
The splitting field is unramified outside 2 by the binomial
discriminant, and is disjoint from E by the coprime cyclotomic
conductors argument (equivalently their intersection is unramified
at every finite prime, hence trivial by Minkowski). Thus 2^e
also divides the degree over E. This proves irreducibility.
For h=1 we have the binomial case. Otherwise write h=r n with
n=rad(h). Then Φ_(2h)(x)=Φ_(2n)(x^r), so take F=Φ_(2n),
c=2^(sr), l=l₀r. Its roots are on the unit circle, b=φ(n)
is even and the coefficient of degree b−1 is ±1 by the sum of
primitive roots. By reciprocity its linear coefficient is nonzero.

Now suppose e≥2 with ν₂(s)=1. Put y=2^(s/4)T^(l₀/4).
Then Φ_(2h)(y⁴)=Φ_(8h)(y). With the same n and r, this is
Φ_(8n)(y^r). Partition the primitive 8n-th roots into two sets

    { ξ^i η : i=±1, η primitive of order n },
    { ξ^i η : i=±3, η primitive of order n },

with ξ=exp(πi/4). Use the two monic polynomials F on these root
sets and c=2^(sr/4), l=l₀r/4. The coefficients lie in ℚ(√2).
An automorphism changing the sign of √2 swaps the two root sets
and negates c, so the two substituted factors individually have
rational coefficients. Each has degree φ(h)l₀/2, and the valuation
−s/l₀ of α forces degree at least l₀/2 over E. This proves
irreducibility. Here b=2φ(n), and the coefficient of degree b−1
is ±√2 by summing the roots. Again reciprocity gives F'(0)≠0.

In both forms l divides d. In either case if b=2 we have D/d≤2/3. Indeed the ordinary
case requires n=3, and the split case has D/d≤1/2.

## A local proof that critical values stay distinct

In both cases F is monic with algebraic integer coefficients,
constant term a unit and simple roots of modulus one under every
complex embedding. Every conjugate of a critical point lies
strictly inside the unit disc by Gauss–Lucas (a boundary point
of the disc in the convex hull must be one of the simple roots).
It is nonzero. Its norm therefore excludes algebraic integrality,
so it has negative valuation at some finite place.

At any such place there is exactly one negative-valuation root
of F', counted with multiplicity. Indeed a place not over a prime
dividing b is impossible by the leading coefficient. When the
next coefficient of F is a unit the first two coefficients of F'
have valuations ν(b)>0 and zero, and all others are integral.
The Newton polygon gives one such root. In the split case above
two, with ν(2)=1, these valuations are ν(b) and 1/2. If b>2
then 4 divides b, so the first slope from the leading end is
at most −3/2 and all later slopes are at least −1/2. To exclude
a second negative slope, observe that the coefficient of degree
b−2 of F is 1 since F(X)F(−X)=Φ_(8n)(X) has no term of degree
2b−2. More generally, the coefficients of odd degree in F lie
in √2·ℤ by conjugation and integrality in ℤ[√2], and those of
even degree are integers. Hence every coefficient of F' other
than the leading one has valuation at least 1/2. For b=2 the
derivative is linear.

At that place F of the critical point also has negative valuation,
by dominance of the monic term. So F(0) cannot have the same
j-th power. A second critical point whose value has the same
j-th power would have to be nonintegral at that very place,
contrary to uniqueness. This proves all critical value assertions,
including simplicity of the critical points.

## Ramification of the divisor cover

Work over the complex numbers, absorbing c by a change of variable.
A sheet is an H-subset of the roots of F(T^l)^j=w. There are j
levels according to the value of F, each containing b groups of l
roots with common T^l. For a particular sheet let k_i be the number
of nonempty groups at level i and t_i the number partially selected
(at least one but fewer than l). Call the subset within a group its
pattern up to rotation. Each partial pattern has orbit size r≥2
under cyclic rotation.

On a component of degree M, the levels cycle, the b groups within
each level can be permuted arbitrarily, and each group can be rotated
independently. Indeed on the w^(1/j)-line the simple critical values
of F give transpositions acting in one level alone and generating
its symmetric group on groups by connectedness. The value F(0)
gives an l-cycle in a single group, with identity elsewhere, when
l>1. Conjugate to get all rotations. Lifts of permutations act by
rotations within groups since extraction of l-th roots commutes
with multiplication by roots of unity. Thus conditional on a level
configuration the choices of rotations are uniform and independent.
The different configurations of levels are cyclic translates.

Measure each branch contribution as j times its ramification divided
by M. At the b−1 powered critical values, a branch loop interchanges
two groups in a single level by an involution, matching their roots
by a rotation. For two patterns in that level let δ be the probability
that this interchange changes the sheet. It is one for different
patterns and 1−1/r for identical patterns of orbit size r, including
r=1 for empty or full groups. The combined contribution is

    Σ_i (1/(2b)) Σ_{ordered distinct groups in i} δ.

This follows by averaging over levels and ordered pairs, multiplying
the moved fraction by (b−1)/2. The branch at F(0)^j contributes

    Σ_i (1/b) Σ_{partial groups in i} (1−1/r),

since a rotation of that group has cycles of length r on the sheets.
For l=1 this contribution is zero. Denote the two contributions
together by C. In particular

    C ≥ Σ_i [ k_i(b−k_i) + t_i(2k_i−t_i+1)/4 ] / b.              (2)

Indeed every occupied pair involving a partial group has δ≥1/2.
The bound counts both orders and adds at least 1/2 per partial
group for the rotation branch. A partial-full pair actually has δ=1.

At infinity a single cycle of length jb l acts on roots. An orbit
of H-subsets has length at least jb l/H by counting the union of
its members. Thus j times the number of cycles divided by M is at
most H/(bl)<1/2. At zero the corresponding bound is 1+1/b
as in Genus3. For completeness, a level with a partial group has
at least b possible configurations if its group types are not
all identical, and at least 2^b otherwise. A nonempty level with
only full and empty groups has at least b configurations since
H<bl/2. If the level pattern has least period k and repeats
v=j/k times, the shift kh for 1≤h<v fixes fraction at most
b^(gcd(v,h)−v) of sheets, by considering one repeated nonempty
level. Sum these terms to get at most 1/b, using
(v−1)b^(−ceil(v/2))≤1/b for v≥2 and b≥4. For b=2 use 4 instead of b in this estimate since every occupied group must be partial and each occupied level has at least four configurations. The inertia at zero has
order j on roots, and averaging fixed fractions gives the claim.
With one occupied level the bound is exactly 1. With two occupied
levels it is exactly 1 unless their types agree and they are
opposite, when the extra term is at most the reciprocal of the
number of configurations of one occupied level.

Riemann–Hurwitz now gives genus greater than one whenever C
exceeds the sum of those two cycle bounds.

## Eliminating the configurations

One occupied group in total forces every root to have the same
modulus. By the equality case of the tree root comparison each
tree is then a binomial with just one positive vertex rate. All
have the same positive root, so coprimality leaves just one tree.
Its degree is the gcd of its positive exponents and divides l
because the rotations all preserve T^l. Minimality of d gives
degree one, excluded by the linear case of Genus3.

For b≥6, a level with k≥2 occupied groups contributes at least
3/2 except possibly b=6,k=2. Indeed for 2≤k≤b/2 use k(b−k)/b.
For k≥b/2 use t≥k−b/2+1 in (2), valid since H<bl/2.
The resulting quadratic is concave in k. The endpoint bounds are at
least 3/2. With two or more occupied levels the total is at
least 2(b−1)/b, enough even for the larger zero bound. With
only one level, b=6,k=2 gives C≥4/3 and H/(bl)≤1/3.
Equality requires two full groups. At infinity some sheets then
have orbit longer than 3j, by taking two adjacent groups in the
six-cycle induced after j steps. This gives strictness.

For b=4 a single occupied group in a level contributes at least
3/4, or 7/8 if partial. A level with k≥2 contributes at least
11/8 by (2) and the refinements below. Thus two levels suffice
unless each has one occupied group. At least one is then partial.
If only one is partial the level types differ and zero costs 1.
If both are partial C≥7/4 suffices.

With only one level for b=4 we need C≥3/2 or a sharper infinity
estimate. For k=2 at least one group is partial. A partial and
a full group give at least 1+1/4+1/8 by the exact formula, and
H/(bl)<1/2. More precisely the partial group of orbit r gives
C=1+1/4+(1−1/r)/4. At infinity the cycle on four groups needs
four steps after returning to the level to preserve the unique
full group. Thus infinity costs at most 1/4. Two partial groups
of different type give at least 1+1/4+1/4. If identical they
give C=1+3(1−1/r)/4, at least 3/2 for r≥3. For r=2 the two groups are half full, so infinity costs at most 1/4, also sufficient.
For k=3 at least two groups are partial. Three partial groups
give 3/2 by (2), and with two partial groups use δ=1 for both
mixed pairs to get at least 3/2. For k=4 at least three groups
are partial. Exactly three give at least 3/2 by the same mixed
pair refinement. With four partial groups of different types at
least three pairs have δ=1, giving at least 3/2. If all agree
then r≥3 by the size cap and C= (5/2)(1−1/r)≥5/3.

## The quadratic case

For b=2 every occupied group is partial by H<l. One such group
alone in a level contributes 1/2+(1−1/r)/2≥3/4. Two in a level
contribute at least one, since if identical then r≥3 and the
contribution is (3/2)(1−1/r). Thus three occupied levels suffice.
For two levels of different types the zero cost is 1, so two
contributions of at least 3/4 suffice. For identical types with
two groups each the sum is at least 2. With one group each r≥3
and the sum is at least 5/3, while zero costs at most 1+1/(2r)
and infinity strictly less than 1/2.

There remain two groups in one level. Let their rotation periods
be r and s. Put L=lcm(r,s), e=l/L. Both patterns are preserved by rotations
of order e, so Q is a polynomial in T'=T^e since its constant
term is nonzero. We may restart the strip argument in T' with
denominator d'=d/e, taking the single product Q as divisor.
Its value divides Z+1 up to small denominators, its leading
and constant coefficients are nonzero and it has a positive
root. No further tree argument is needed. The factor f in T'
remains irreducible since its composition in T is irreducible.
Use H'=H/e and D'=2L. The new j,m may differ from the original
ones. All the necessary conditions of Genus3 still hold.

For different patterns the exact contribution is
3/2−1/(2r)−1/(2s). Infinity costs at most 1/(2L), since a
return must preserve each group and each pattern. Thus only
1/r+1/s+1/L≥1 remains. With r≤s and H<l this leaves (2,3)
and (2,4). Indeed (3,3) would require both patterns to select
one residue out of three, hence be identical. In both remaining
cases the two patterns select one residue each.

For identical patterns the contribution is (3/2)(1−1/r).
Infinity costs at most 1/r by squaring a returning shift to
preserve each group. This suffices for r≥5, strictly also at
five since some rotations do not return after 5j steps. Indeed
such a shift swaps the groups and the independent choices of
phase need not match. For r=3,4 the size cap forces one residue
each. We now have the finite list

    (L,H') = (3,2), (4,2), (4,3), (6,5).

Since D'/d'≤2/3 and z=D'j/(d'm), the required inequalities are

    H' m(m−1) ≤ D' j(m−j) − m + 1,
    H' m² > D' j(m−2j/3).

They imply D'j²/3 < H'm, and j>H'm/D', hence m<3D'/H'.
Direct enumeration leaves only (4,3) and (6,5), both with
m=2 and j=1. These require the two different patterns.

Write x=T'. In either case Q=(x^k−A)(x−B) for L=4,k=2,
or Q=(x³−A)(x²−B) for L=6. Here A,B are nonzero, over an
algebraic closure. In the restarted strip, the constant term
of P is a scalar times f. Its value at every root of Q is one.
Thus f minus the common value is proportional to

    (x^L−A²)(x^L−B^(L/deg₂)),

where deg₂ is the degree of the second factor of Q. The two
levels A² and B^(L/deg₂) are distinct. Expanding P at Z=−1
gives P=(Z+1)²+QR(Z+1)+Q²S, where deg R≤D'/2−H'=1
by the triangle and the double-point conditions. Therefore

    (x^L−A²)(x^L−B^(L/deg₂))/Q

must reduce to a linear polynomial modulo Q. For L=6 its
remainder modulo x³−A is 2A(Ax+B x²+B²), impossible.
For L=4 the remainder modulo x²−A is 2A(A+B²)(x+B).
At x=B this gives 4AB(A+B²), whereas the quotient there is
4B³(A+B²). Since A²≠B⁴, they cannot coincide. This finishes
the quadratic case.

This proves the proposed bound subject to the cited strip and
genus arguments. [Exact tests](check_composite_strip.py) and
[output](composite_strip.log) enumerate small covers by actual
permutations, the numerical exceptions and the final remainders.
They do not certify the general proof.

## Blocks and simultaneous local estimates

The [block version](Compression3.md) now holds for arbitrary a
when Z is a prime power. Indeed first use its positive reciprocal
expansion to descend to T, replacing the binomial in the constant
coefficient by an unspecified product of its factors. Only its
dependence on T matters at this stage. The positive real root
and same-circle equality argument there applies both to binomial
f and to the one-occupied-group case. All other steps above
use only the root products, including the weighted jet argument
for repeated factors from Genus3. Thus there is no restriction
on transfers, cycles or numbers of individual rows inside a
block. The cut hypotheses of Compression3 remain.

For example, consider one such block whose only substantial
external odd input is Q from this seed, with other input I and
odd output O of log size o(a). Write S for its binary return.
If S/a has limit strictly greater than z(1−z), the binary ones
of the positive number

    2^S O − I Q

cannot be covered by any fixed number of intervals of length
o(a), even on a subsequence. Equivalently for every fixed k
there is δ_k>0 such that eventually there are k one-bits whose
positions are pairwise at least δ_k a apart. Otherwise pass to
a subsequence of separations tending to zero in units of a and
take a maximal separated set, giving a forbidden cover.

One can also localise without a size cap. At each seed p take
a bounded number of such blocks satisfying the cut assumptions
on the scale L_p=log₂ p^ν_p(2^a+1) rather than a. Require the
number of digit intervals bounded uniformly and the sum over p
of extra seed input logs, log(I_v O_v) and interval widths
to be o(a). If using the minimum-height criterion instead,
charge the positive part of log Q_v−h_v and log₂(2+a) for
each such block. Let S_p be the total binary cost in the blocks
selected at that seed. Then simultaneously

    Σ_p [ S_p − L_p + L_p²/d_p ]₊ = o(a),   d_p=ord_p(2)/2.

Use the extraction proof of [LocalScale2](LocalScale2.md).
For clarity the number of seeds is o(a) by their distinctness
and product bound, so one may charge a unit per seed. The cut
identities give S_p≤L_p+O(total local charge) by summing
over blocks and bounding their individual abundances by two.
The total lifting correction is at most log₂ a. As in LocalScale2
the positive excess of L_p²/d_p above L_p sums to o(a).
Discard seeds with charge above η L_p for slowly vanishing η.
A remaining violation of fixed relative size forces L_p/d_p
bounded away from zero. Apply the block bound with exponent d_p
to such an offending sequence, using the lifting correction for
the extra input. This contradicts the violation. This argument
does not assert that every seed admits a partition into such
blocks or that the quadratic term is always comparable to a.

[Factor and critical-value checks](check_critical_factors.py)
with [output](critical_factors.log) supplement the cover enumeration.
