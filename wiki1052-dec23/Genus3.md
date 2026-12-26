# A genus test for arbitrary binary exponents

**Draft result.** In [TreeStrip](TreeStrip.md) let Z be a prime power,
as in its application to seed rows. Allow arbitrary a. If all the
selected limiting rates are integer multiples of 1/p for a fixed
prime p, the selected total rate cannot exceed z(1−z)≤1/4. The trees
may be compressed as in that note. In particular this covers the
reducible case p divides a. More generally we give a genus test
for an irreducible factor of any degree. The other denominator
patterns remain open.

## A test on the cyclotomic factor

Use the notation of TreeStrip after strict failure. The positive
rates are rational. Let d be their least common denominator,
T=2^floor(a/d), and 2^a=uT^d after fixing a modulo d. Let s be
the sum of the degrees of the selected tree polynomials, so their
total rate is s/d. Take the irreducible factor f of 1+uT^d
carrying the base prime of Z and put D=deg f, making f monic.
A fixed base prime is impossible by lifting and log Z/a→z>0.
Thus the prime lies in only one factor by pairwise resultants.
As in [FactorStrip](FactorStrip.md), the first jet and inversion
arguments may use f, since z≤D/d and strict failure persists
when z(1−z) is replaced by z(1−dz/D).

The minimal relation P(T,Z) is monic of degree m in Z with

    P(T,0)=c f(T)^j,       n=dmz=Dj,        1≤j≤m.

Write Q for the monic product of the selected tree polynomials.
If c is fixed, each monic tree polynomial is fixed, because its
roots lie among the finitely many roots of c f^j−1. The fixed-curve
argument of TreeStrip then applies. Normalising a polynomial by
a small scalar costs o(a) bits in the divisibility test. More
explicitly, use the fixed monic polynomials in the initial jets
over the rationals, and in the final remainder comparison clear
the small numerator and denominator of each scalar.

Otherwise c is transcendental over the rational constants in the
small sequence field. In this case

    Q divides f^j−1/c,      deg Q=s.

Indeed every irreducible factor has this divisibility by TreeStrip.
There are no shared factors between trees by coprimality of the
values up to small denominators. For possible repetitions within a
tree use the ideal (L^e,Z+1) for a factor occurring e times. At
a root λ of L the weight of T−λ is one and that of Z+1 is e.
Membership in the l-th power of the ideal means weight at least
el. Orders add, so multiplication by P of weighted order ν
on jets of weight below el−ν is injective into jets below el.
Subtracting the two dimensions gives at most νl+O(1) quotient
conditions per root. The divisibility gain is e deg(L) l/d in
normalised units, so the quotient comparison of TreeStrip gives
ν≥em, and monicity gives equality. In particular L^e divides
P(T,0)−1 by expansion at Z=−1. Since f^j−1/c is squarefree,
all repetitions are impossible.

At each of the s distinct roots P has order m at Z=−1. At
each of the D roots of f it has order j at Z=0. The discriminant
argument of [ReciprocalStripCase](ReciprocalStripCase.md) gives

    2g−2 ≤ mn − Dj² − s m² + (s−1)m − 1,

where g is the genus of the minimal curve. Indeed the finite
ramification is at most n(m−1)−Dj(j−1)−sm(m−1). At infinity
the ramification is at most m−1 since at least one branch lies
above infinity. The case m=1
is impossible by the positive real root of a tree and the sign
of −c f^j on the positive axis. Thus

    s m(m−1) ≤ Dj(m−j) − m + 1,         s < D/2.                 (1)

Here j(m−j)≤m²/4 and m≥2. This necessary condition uses no
restriction on d or a. There is a second test. The fixed algebraic
curve parametrising monic degree-s divisors of f(T)^j−w over
the w-line must have a geometric component of genus at most one.
Indeed w=1/c gives infinitely many distinct rational points from
the sequence, away from branch values. Pass to a component over
a number field and apply [Faltings' theorem](https://irma.math.unistra.fr/~liu/Thesis.pdf#page=10)
to its smooth completion.

## A monodromy criterion ruling out the second test

Suppose D≥6 and f has D−1 simple critical points whose critical
values are nonzero and have pairwise distinct j-th powers.
Then **no s with 2≤s<D/2 passes both tests**.

Over a generic w there are j blocks of D roots corresponding to
the j choices of w^(1/j). The geometric monodromy contains
independent full symmetric groups in the blocks and cycles the
blocks. To see the independence, pass first to the w^(1/j)-line.
Each block has simple finite branch points disjoint from all other
blocks. Their inertia transpositions act only on that block and
generate its symmetric group, since the polynomial cover is
connected and finite branch loops generate the fundamental group
of the punctured affine line. Descent cycles the blocks.

On a component of the divisor cover a sheet is an s-subset of
the roots with block counts s_i fixed up to cyclic shift. Conditional
on a count vector all within-block choices are independent uniform
subsets. Write M for the degree of the component over w. At each
of the D−1 nonzero finite critical values of f^j a transposition
in one block moves fraction

    2 Σ_i s_i(D−s_i) / (jD(D−1))

of the sheets. Their combined ramification divided by M is thus
Σ_i s_i(D−s_i)/(jD).

At infinity inertia is a full jD-cycle on the roots since
f^j is a polynomial of degree jD. Every orbit on s-subsets
has length at least jD/s, because its union covers all jD
roots. Thus the number of cycles divided by M is at most
s/(jD). This is strict if any two distinct subsets in one
orbit overlap.

At zero the inertia generator rotates the blocks by one step.
The number of cycles divided by M is at most (1+1/D)/j.
Indeed, average the fixed fractions of powers of this generator
over its order j. A shift can fix sheets only if it preserves
the count vector. Let k be its least positive period and b=j/k.
For shift kh with 1≤h<b take any one nonempty repeated block
position. Its b copies have at least D choices each by s<D/2.
Only gcd(h,b) choices of subsets among these copies are free,
so the fixed fraction is at most D^(gcd(h,b)−b). Summed over h
this is at most 1/D. For b=2 this is immediate and for b≥3 use
(b−1)D^(−ceil(b/2))≤1/D. If b=1 the cycle count is exactly M/j.

By [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B),
writing G for the genus of this component,

    (2G−2)/M ≥ [Σ_i s_i(D−s_i) − D − 1 − s]/(jD).

For D≥8 and 2≤s<D/2, the sum is at least s(D−s)>D+1+s,
since s(D−1−s) is at least 2(D−3)>D+1. For D=6,7 the only
possibilities are s=2 and, when D=7, s=3. The latter already
gives 12>11. Two chosen roots in different blocks give
2(D−1)>D+3. If both lie in one block then b=1, so it suffices
to have 2(D−2)>D+2, which holds for D=7. At D=6 there is
equality but the infinity estimate is strict. The component
contains any pair in that block. Taking consecutive elements
in the D-cycle given by the j-th power of inertia gives a pair
overlapping its distinct translate. Thus G>1 in all cases.

## Prime denominator

Suppose s/d>z(1−z). When s=1 the tree polynomial is linear
with a positive root in the small field. The order-m condition
at that root and Z=−1 gives exactly the single-child argument of
[ReciprocalStripCase](ReciprocalStripCase.md#one-child-with-h1),
using the original binomial of degree d. Thus s≥2.

Let d=p be prime. For p=2, (1) is impossible. For odd p not
dividing a the binomial 1+uT^p is irreducible by the denominator
of its root valuation at two, so the root comparison of TreeStrip
applies. If p divides a
its factors are T+1 and f=(T^p+1)/(T+1). The linear factor
fails (1). For the second, D=p−1. By (1) and s≥2 we have D≥6.

At any critical point ξ of f the critical value is p ξ^(p−1).
The reciprocals x=1/ξ are the roots of

    (x^p−p x−(p−1))/(x+1)²

as follows by differentiation. This polynomial is irreducible
by Eisenstein at p after translating x by −1. Its roots are
simple and nonzero. There is a unique root of maximum modulus.
Indeed the unique positive root R>1 satisfies R^p=pR+p−1.
Every root has |x|^p≤p|x|+p−1, with equality only on the
positive axis. Hence no ratio of two distinct roots is a root
of unity. Otherwise an automorphism carrying the first root
to R would give a second root of modulus R. The critical
values therefore have distinct j-th powers for every j.
The criterion excludes this factor as well.

If all rates are multiples of 1/p, the only other possibility
for the least denominator is d=1, already excluded by (1).
The proof uses the earlier strip arguments and standard theorems
on curves. The new ingredient is the genus of the curve of
divisors as the constant term varies. It does not settle general
composite denominators, where critical values can coincide.
