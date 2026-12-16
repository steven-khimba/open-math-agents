# A power-sized exclusion zone around a fixed pair of powerful numbers

**Conditional written result.** Fix an integer h>0. Suppose A and A+h
are powerful and put M=2A+h. For some δ=δ(h)>0 and all sufficiently
large A, every other positive powerful integer Q satisfies

    |M−2Q| ≥ M^(1/4+δ).

The bound applies on both sides. For h=2 and A=x²−2 it rules out every
extra powerful number within x^(1/2+δ) of x², after increasing the
threshold. This is still shorter than the interval needed in #938.

We assume the [sharp higher abc inequality](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Unbounded/SharpHigherAbc.lean)
and the homogeneous binary-form radical estimate used in [torus.md](torus.md).
The [field terms](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Unbounded/FieldTerms.lean)
matter here because we allow a varying quadratic field. This note does
not certify those inputs in Lean.

## A fixed exceptional equation

Put R=M−2Q. Restrict to |R|≤M^(2/5). Let S=√(M²−h²), V=(M+S)/2,
V'=(M−S)/2, so VV'=h²/4. The field E=ℚ(S) is quadratic for large M
by the gap between consecutive squares. Its discriminant is M^o(1).
Indeed the fixed-gap abc inequality applied to A and A+h yields
rad(A(A+h))≥M^(1−o(1)), and the squarefree kernel of a powerful number
B is at most B/rad(B)² by prime exponents. Thus the product of the
two kernels is M^o(1), and S²=4A(A+h).

For R≠0 apply sharp higher abc with base ℚ, ratio degree bound 2 and
four coordinates

    V, V', −2Q, −R.

Their sum is zero. The normalised logarithmic height is at least
log M−O_h(1) from both real places, with the finite contribution bounded
below using VV'=h²/4. Outside primes over 2h both V,V' are units, so
the radical is at most log rad(Q)+log |R|+O_h(1). The relative charge
is o(log M). In the quadratic extension each ramified prime p contributes
(log p)/2 to the charge and divides the field discriminant. The base cost is constant.

For powerful Q the radical bound is at most (9/10) log M+O_h(1).
Choosing a fixed small ε therefore forces one fixed homogeneous relation
in V,V',−2Q. After division by V' the two variable ratios are constant
multiples of V² and QV. They are algebraically independent as functions
of the indeterminates V,Q. Thus the pullback is nonzero. Taking its norm
under V↔V' and clearing denominators yields a nonzero polynomial in M,Q.
Include the equation M−2Q=0 separately.

## Analysing the exceptional curves

We give details since M need not be a square plus a fixed shift.
Pass to an irreducible geometric component containing infinitely many
of our integer pairs. Its distinct conjugates could meet it in only
finitely many points, so it is defined over ℚ. Ignore singular points.
By Siegel's theorem on integral points the smooth projective model has
genus zero and at most two geometric points at infinity. A rational point
identifies it with the projective line over ℚ. M is nonconstant.

Write M=P/H in coprime homogeneous integral binary forms of degree N,
and let l=1 or 2 be the number of distinct poles of M. Evaluate at
primitive integer arguments of height T. Since M is integral, H divides
P in value and hence divides a fixed nonzero resultant. Thus |H| is
bounded and M is comparable to T^N by coprimality on the unit sphere.

All poles of Q are poles of M. To see this, its own reduced denominator
also has bounded value by the same reasoning. If their union had more
than two points this would contradict Siegel. If M has one pole and
Q has a different one, both are rational (the pole of M is rational
and the union is Galois stable). Two independent linear forms with
bounded integer values would bound T, impossible.

Let J be the product of distinct primitive factors of P²−h²H², of
degree j. Riemann–Hurwitz for M gives l+j≥N+2. Indeed the three fibres
over infinity and ±h consume 3N−l−j of the total ramification 2N−2.
Conversely apply the homogeneous radical estimate to J times the
squarefree part of H. This gives

    T^(l+j−2−o(1)) ≤ rad(J) · O(1) ≤ T^N · O(1),

since P±hH evaluate to H times 2A or 2(A+h), powerful outside fixed
primes. Therefore l+j=N+2. Every factor of P±hH has multiplicity one
or two. In fact a degree-b factor with multiplicity e≥2 costs at most
T^b in the radical, strictly below its allocation T^(eb/2) for e>2.
For a simple factor the cost is at most O(T^(b/2)) by powerfulness and
the bounded common divisors of distinct factors at primitive inputs.
All these allocations must be attained up to T^o(1), so each double
factor has radical T^(b−o(1)). The number of simple geometric roots
in the two fibres is 2j−2N=4−2l.

A simple zero of Q can occur only at one of these simple fibre roots.
Indeed a new irreducible factor of degree b occurring simply in Q would
increase the degree of the radical test form by b, while contributing
only O(T^(b/2)) to its radical. This contradicts the preceding equality.
A factor already double in the fibres would lose half its radical
allocation by the same reasoning. All such comparisons ignore only
fixed primes from contents, denominators and pairwise resultants.

## Passing to a Laurent parameter

Over ℂ adjoin S=√(M²−h²) on this projective line. If l=1 there are
exactly two simple branch points, so the double cover has genus zero
and two points over the pole. If l=2 there are no branch points and
the rational function is already a square over ℂ. The cover splits,
and we work on one component, a copy of the original line. In either case there are exactly two poles
of M. The functions V,V' have constant nonzero product and sum M,
so V has one zero and one pole. Their orders agree, and each is the
pole order of M at that point. The degree of M upstairs is 2N when
l=1 and N when l=2, so those orders are N/l. In a coordinate v we have

    V=c v^n,   V'=c' v^(−n),   cc'=h²/4,   n=N/l.

Q is Laurent since it has poles only there. It has no simple zeros
in the punctured line, since any possible simple zero downstairs is
ramified on the double cover. The involution exchanging the two poles
need not preserve Q.

At each pole the order of growth of R is at most 2n/5. For l=1 both
points lie above the same rational pole and the bound follows from
|R|≤M^(2/5) along the sequence. For l=2 the two poles are conjugate
over ℚ, since two rational poles would bound T as before. Hence the
orders of R there agree, and approaching either pole gives the bound
at both. Write r for this common pole order, or zero for constant R.

## An identity controlling root multiplicities

Write D=v d/dv and Z=2Q=M−R. The polynomial v^n Z has degree 2n and
nonzero constant. Let s count its distinct roots and d its roots of
odd multiplicity. Since each multiplicity is at least two, 2s+d≤2n.

If d=0 the polynomial is a square over ℂ. Its square root has degree n,
and the gaps at both ends force all its coefficients at indices
1 through n−r−1 and r+1 through n−1 to vanish, by successive comparison
starting at each end. As r≤2n/5 these ranges cover the interior.
Squaring the resulting binomial gives R=±h, precisely the excluded
endpoints. Thus d>0.

Now M²−(DM/n)²=h². Consequently

    R²−(DR/n)²−h² = (DZ/n)(DM/n+DR/n) − Z(M+R).

The left side is nonzero. For nonconstant R its extreme coefficient
at exponent 2r is (1−r²/n²) times the square of the leading coefficient.
For constant R only the excluded endpoints make it zero. At each root
of Z of multiplicity e the right side vanishes to order at least e−1.
Multiplying by v^(2r) produces a polynomial of degree at most 4r, so

    4r ≥ 2n−s ≥ n+d/2 > n.

On this branch |R| is comparable to M^(r/n). There are finitely many
components and each exponent exceeds 1/4. Taking δ strictly smaller
than every positive excess and than 2/5−1/4 proves the uniform claim.
If there are no infinite components only the latter restriction is needed.

[GapIdentity.lean](GapIdentity.lean) checks the two identities and
numerical implications in the degree counts. The geometric, radical
and height arguments above are written proofs. Run
`bash check.sh GapIdentity` for the [Lean log](GapIdentity.log).

## A radical bound even when the third integer is unrestricted

With the same assumptions and fixed powerful pair, every positive Q other
than the endpoints satisfies, for each ε>0,

    Q/rad(Q) ≪_{h,ε} M^ε max(1,|M−2Q|)².

For |R|≥√M this is immediate from 2Q=M−R. Otherwise suppose infinitely
many violate the bound with implied constant 1. Then
rad(Q) max(1,|R|) ≪ M^(1−ε), giving the same exceptional curves by
higher abc (add R=0 as before). The analysis through l+j=N+2 applies
unchanged, with no restriction on the zero multiplicities of Q. This
time r≤n/2. Since R≠±h, the differential identity still gives
4r≥2n−s without assuming that Q is powerful.

For clarity, count the distinct zeros of Q downstairs. Let a be the
number outside the two finite fibres, b the number over double roots
of P²−h²H², and c the number over simple roots. These count geometric
points, so they also give the total degrees of the corresponding binary
factors. The radical of the factors contributing to b and c is at least
T^(b+c/2−o(1)) by saturation of the individual allocations above.
Adjoining the factors for a to the original homogeneous test increases
the required exponent by a, forcing their radical to be at least
T^(a−o(1)). The indicated factors are pairwise coprime outside fixed
primes, and each divides Q in value outside fixed primes. Therefore

    rad(Q) ≥ T^(a+b+c/2−o(1)) = M^(s/(2n)−o(1)).

Indeed for l=1 the double cover gives s=2a+2b+c and n=N. For l=2,
c=0, s=a+b and n=N/2. We conclude

    Q/rad(Q) ≤ M^((2n−s)/(2n)+o(1))
             ≤ M^(2r/n+o(1)) ≪ max(1,|R|)² M^o(1),

contradicting the violations. Constants and exceptional curves in this
variant may depend on ε. For Q powerful with squarefree kernel B, this
also gives |R|⁴ ≫_{h,ε} M^(1−ε) B when Q is comparable to M and M is
large, by rad(Q)≤√(Q/B) and the preceding exclusion of R=0.

## Exactly which two-square candidates this reaches

In a consecutive powerful progression two adjacent squares must be
consecutive squares. Three squares are impossible because successive
square gaps increase. If just the endpoints are squares, they must be
consecutive squares too, but have opposite parity, so their average is
not an integer. If the last two are (x+1)²,(x+2)² with x≥1, the first
term must be x²−2 and x² intervenes. The only possible orientation is

    (x−2)², (x−1)², x²−2.

Thus h=2 applies to every two-square candidate, with no restriction on
the squarefree kernel of x²−2. In particular for all sufficiently large
such candidates it suffices to check for other powerful terms strictly
between (x−2)² and x²−x^(1/2+δ), excluding the middle square. The
endpoint of this shorter test is covered by the exclusion estimate
since M=2x²−2 and M^(1/4+δ) grows faster than 2x^(1/2+δ). The shortened
interval still has length asymptotic to 4x. Zero- and one-square cases
are not classified by this reduction.

## Dependence on the exceptional polynomial

One may take δ=1/(16D), with D the larger of 1 and the total degree
of the homogeneous exceptional polynomial for n=3 in sharp higher abc,
ε=1/20 and ratio degree bound 2. Indeed the product of the polynomial
evaluated at (V,V′,−2Q) with the expression interchanging V,V′ is
symmetric. Writing it in V+V′ and VV′ and substituting the constant
VV′ gives degree at most 2D in Q. The extra linear component R=0 can
be treated separately. On each component dominating M the degree N of
the map M equals the function-field degree over ℂ(M), at most 2D.
Thus n=N/l≤2D in the Laurent calculation. The positive integer 4r−n
is at least one, so r/n≥1/4+1/(8D). This proves the claimed choice
after absorbing branch constants. The degree bound is independent of h
because the exceptional polynomial is uniform in the field and the
tuple. The starting threshold may depend on h. No numerical value of D
or effective threshold is asserted.
