# A second supplier at a Gaussian collision

Under the conditional hypotheses of [Matching15](Matching15.md)
I obtain

    R ≥ 148/27.

If the two largest first-even marks are not both split and disjoint,
the bound is 50/9. I use the geometry and tightness hypotheses as
in [Audit15](Audit15.md). This is a written deduction, without a
verification of the underlying external height inputs.

## Counting plan

Write w=2/3 and w_j=w/3^j. Use X=2^(a/3), Y=2^(a/9), X=Y³.
The targets are 6w at start zero, 5w₁ at start one and 4w_j for
each j≥2. The sum is 50/9. We allow at most one loss of at most
w₂=2/27 in the disjoint split case.

Keep all the odd-chain marks and all nonsplit first-even shifts,
and the entire first-even shift P₀. As in Audit15, add the child
shift at h=2 after zero or one odd steps whenever needed. The
child polynomial v is a positive small scalar times W²+B²,
where W is the final quadratic and B its denominator. Its shift
v^H+1 contributes 2H w_j for H the exponent 2-part of v.
The simultaneous disjointness is in [Audit14](Audit14.md#simultaneous-second-shifts).
For j≥2 add child shifts only after zero odd steps. For j=1 add
them after zero or one odd steps. Then every nonsplit j=1 gives
at least 5w₁, and every nonsplit j≥2 gives at least 4w_j.

Use the Gaussian selection of Matching15 with these adjustments.
If P₁ splits after at least three odd steps, one pair suffices.
If it splits after exactly two odd steps and is disjoint from P₀,
take both pairs. This also suffices unless P₀ and P₁ are both
split, when the set of transported Gaussian pairs going into j=2
can have size two. In that case, as long as neither current pair
is occupied choose a noncube, and when exactly one is occupied
take the other. In the latter case the two pairs now present
from this split have at most one preimage between them, so the
total transported size never exceeds two. When both are occupied
take neither. This costs just w_j against the target, since three
odd-chain marks have already been counted. The transported size
now drops to at most one forever. Hence at most w₂ is lost.

The remaining case is a split P₁ after exactly two odd steps
overlapping P₀. Here both P₀ and P₁ split. One pair of P₁
is available, after which the Matching15 invariant holds at
every subsequent index. We have 4w₁ and need w₁ more. We shall
use a second supplier in addition to the one already needed in
some cases at start zero.

## A descent of the supplier condition

In the overlap case let q₁=(Y²−Y+C)/B be the first even vertex
of start one and Q=Y²−Y+C. Then C is positive even and C≤B.
Choose an extra odd supplier u₁ of q₁, distinct from its parent.
It has rate at least w₁ by [Supplier14](Supplier14.md). It
cannot be in its own first-even shift, or an earlier odd-chain
prime at that start, by Supplier14 and [Five14](Five14.md).
The following argument excludes every prime already counted at
start zero in this overlap case.

Suppose it divides an earlier counted polynomial. Take the
irreducible rational factor F(Y) it divides, monic of degree at
most six, on the Y variable. All coefficients are small. The
factorisations below are explicit and a fixed choice can be made
along the ultrafilter. On a subdivision Y=cT^N with
c=2^((a/9) mod N), the prime is a polynomial f(T) with small
coefficients dividing F(cT^N) by the tight one-variable
factorisation. It has degree at least 2N. Its polynomial
congruence from Supplier14 is

    f(T) ≡ −1 modulo Q(cT^N),

since C is even. This congruence holds even if one must first use
a further common refinement. Work throughout on a sufficiently
fine fixed subdivision and specialise to the rationals. For the factors below, we show that either f is
proportional to F(cT^N), or N is even and f(T)=g(T^(N/2))
with g(S)g(−S) proportional to F(cS²). In the second case the
congruence for f gives g(S)≡−1 modulo Q(cS²), so the product
is also constant modulo that polynomial. Thus in both cases
F has constant remainder modulo Q, which the following checks
exclude. A separate direct test handles roots reducing to zero.

**Correction to the earlier draft.** The norm exponent d would
satisfy d deg F=deg f, which only gives d≤N. The earlier
assertion d≤3 was incorrect. The binomial argument below replaces
that norm comparison, including the case of even d.

* An earlier odd-chain mark is F=Y⁶−Y³+C₀ and stays irreducible
  on every subdivision by OddChain13 and Thirds13. Therefore
  f takes the full factor. Its value at a root β of Q is
  nonreal, since the coefficient of β
  after reduction is (1−C)(−3C)≠0.
* A Gaussian conjugate pair of the earlier split gives factors
  from Y³−z and its conjugate, with z a nonreal Gaussian integer.
  If z reduces to zero at two, every root of F has the same
  strictly positive dyadic order v. All roots of f then have
  order (v−ν₂(c))/N. The two roots of Q have orders 0 and
  ν₂(C)>0. Evaluate f at a lift of each. At the unit branch
  every linear factor has order −ν₂(c)/N, and at the other
  branch every order is strictly greater. This contradicts
  both values being −1.
* For a unit z which is not a Gaussian cube, F is
  Y⁶−2 Re(z)Y³+|z|², irreducible by the cubic binomial test.
  Its remainder has nonzero linear coefficient
  (1−C)(1−3C−2 Re(z)), by parity.
* If the unit z is a cube, write z=γ³ with γ=x+iy. In the
  actual overlap case γ or its conjugate is a root of the
  later split quartic. Indeed at most one earlier conjugate
  pair is a cube, and the Gaussian cube root is unique.
  The two irreducible rational factors are the conjugate pair
  for γ and the quartic for γω with ω primitive of order three.
  The latter root recovers z by cubing, hence i and then ω.
  The quadratic's linear coefficient after reduction is 1−2x.
  For the quartic take t=2x, D=x²+y². It is
  Y⁴+tY³+(t²−D)Y²+tDY+D². Since C=y²−x²+x, its linear
  coefficient after reduction is 4x³+3x²−3y²+1. Vanishing
  would imply 3C=4x³+3x+1, so x≥1 (x=0 fails integrality).
  But B=|y(2x−1)| and substitution gives

      9(C²−B²)=2[2x⁴(2x−3)²+16x³−6x²+9x−1]>0,

  contradicting C≤B.

It remains to check the asserted forms for the unit cases.
For the quadratic this is immediate by deg f≥2N. For the
sextic or quartic let ρ be a root of F and put L=ℚ(ρ).
At two, L has ramification index two because the cubic
roots of dyadic units are obtained in unramified extensions
of ℚ₂(i) by simple reduction. No odd prime p|N can make
ρ/c a p-th power in L. Indeed the unit place would force
p|b, hence p=3 eventually. But ρ is not a cube in L.
In the sextic case its norm to ℚ(i) is z or its conjugate,
a noncube. In the quartic case the norm is γ² up to
conjugation. This would make γ a cube in ℚ(i), forcing
ω to be a cube in the quartic field, impossible since the
ninth cyclotomic field has degree six.

The binomial criterion now gives irreducibility unless N is even
and ρ/c is a square in L, since i belongs to L. In that case
write ρ/c=η². Its two square roots have odd integral dyadic order
−b, since b is odd. Neither is a square, and neither is any
relevant odd prime power by squaring. Thus T^(N/2)±η are
irreducible over L. Each root recovers ρ, and η generates L,
so over the rationals the two factors are g(T^(N/2)) and
g(−T^(N/2)) up to scalars, with g the minimal polynomial of η.
They are distinct because an automorphism sending η to −η
would fix ρ. The same specialisation argument as Audit15 applies
to f, proving the claimed alternatives.

## Paying both supplier charges

Use the largest-start adjustments from Audit15. If its direct
count is short of 6w, it gives 5w and needs an extra supplier u₀
of rate at least w outside its own marks, as there. A second
charge u₁ is needed only in the actual Gaussian collision above,
and is outside all counted marks of both starts zero and one.
If the two suppliers coincide then the largest start also splits.
Both quadratic constants are even. For a common supplier in the
initial field the multivariate reduction modulo either quadratic
in Supplier14 gives the constant −1, so both primes divide u₀+1.
This uses only the reduction modulo Q, valid before any degree
bound. The two rates therefore add to at most the supplier rate.
For a common supplier transcendental over the initial field, take
the marked product of the Y-line containing both target quadratics
and the supplier line. The marks on the former are distinct
irreducibles of different degrees, and the supplier axis pays at
most the supplier rate. The two overlaps lose w+w₁, proving the
same bound. A zero-rate supplier is excluded by Supplier14.

When u₀ meets a counted shift at start one the extra unit in
that start's target needs checking. For its first-even shift
h₁=4 is excluded by Audit15, h₁=2 is too small, and h₁≥8
suffices since 1+h₁≥5+3. In the child shift of rate 2H w₁
one needs l₁+3+2H≥5+3 when 2H≥3. Only l₁=0,H=2 needs
attention. The entire shift then gives one prime by the
all-even theorem of [Graph15](Graph15.md). Up to scaling and
an additive constant its numerator is

    ((Y²−Y+1)²+E²)²,

where E is the initial denominator. Modulo Y⁶−Y³+C₀ its
coefficients of Y⁵ and Y⁴ are −15 and 15+2E². This gives
the same contradiction as the two-residue test of Audit15.

At j≥2 neither supplier fits in an odd-chain mark or a split
quartic by size. A first-even shift serving just one supplier
has h_j≥3^j or h_j≥3^(j−1), respectively. The argument of
Audit15 excluding h=4 at the very next index works with
all indices shifted by one, since a/3 retains the roughness
and unbounded 3-order. Thus its excess over 4w_j pays the
charge. For a child shift needed at j≥2 the count in units
w_j is 3+2H. The excess 2H−1 suffices whenever 2H is at least
the required odd integer. Finally if both charges are in one
mark its rate must be at least 4·3^(j−1) in these units by
the joint bound above, or by distinctness. A power of two this
large is divisible by eight and hence exceeds the required
quantity by at least four. Thus either kind of shift pays both.

All charges outside the marks add their actual rates independently.
These are finite comparisons before passing to suprema. This
proves the two bounds claimed above.

## Review and controls

Matching15's transported-pair invariant is sound, including
when a nonsplit start intervenes. In [Trace15](Trace15.md) the
unit-place argument requires unramifiedness at two for K≡3
modulo four. Removing the odd square factor of K leaves that
congruence unchanged. At a split, the claimed odd 3-order of K
follows since 3|z and ν₃(4C−1)=1. The square of 2α−1 has
order one because B√−K has order at least 3/2. When z is even
the selected trace excludes cubes as stated. For odd z the
even-trace continuation remains a genuine caveat. I did not
find a flaw in the two conditional arguments.

I checked the Gaussian quartic reduction, the positive difference
identity and the second-child remainder by exact symbolic expansion.
The counts concern a bounded tight radical limit, and none of these
arguments proves tightness or finiteness.
