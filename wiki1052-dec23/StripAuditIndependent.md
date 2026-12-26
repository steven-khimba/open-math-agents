# Independent review of the digit strip argument

**Verdict.** I found no fatal gap in [DigitStripBound](DigitStripBound.md),
including the quotient dimension and the several-child extension.
The result is a written proof using classical Siegel. The argument
below also removes the reciprocal exception whenever at least
**three** distinct prime children of the same seed have positive
limiting rates. The case of two reciprocal shares remains subject
to further restrictions below. None of these arguments has been
formalised.

## 1. Strip dimension and divisibility

I used the notation of the original proof. In rank one average over
a shift c in [0,1/d] of **both** bounds. A strip representative has
log absolute value at most (D+c)a+o(a) and binary valuation at least
ca−o(a). Its reduced odd denominator costs o(a). Membership in
the two ideal powers guarantees odd valuations at least those
of the odd part of Z^k times q^l, apart from a single common
denominator of log o(a). Indeed all Laurent units use powers of
two or small rational factors and the evaluation of X+1 introduces
at worst V as denominator relative to Z. For many children one
uses coprimality of the distinct primes and of each with Z.
For the complementary variable R/V, the odd part of R replaces
the odd part of Z and fixed powers of V cost o(a). The binary
valuation of each of R,Z is at most log V. This proves exactly
the strict test D<kz+lΣτ_i with the appropriate individual
variables, and explains why c cancels.

For fixed real width D, taking N to infinity first or averaging
over c gives the normalised dimension

    S(D) = Σ_{j≥0} (D−jz)₊ = D²/(2z)+D/2+O_z(1).

In rank one this follows by integrating the lattice count for each
j, including for nonintegral dz. A Laurent relation P normalised by
minimum weight 0 has kernel in this strip precisely P times the
width D−D₀ strip with the same shift c. In higher rank the extra
coordinate intervals for the multiplier are shortened at both ends
according to the coordinate minima and maxima of P. All these
extremes add under multiplication by the domain property for
initial forms. Thus the image dimension is

    S(D)−S(D−D₀)=D D₀/z+O_{P,z}(1).

One must take this difference **after** averaging in rank one.
The draft does so. For the injection into jets modulo P, a class
mapping to zero has an ideal-power representative with the same
evaluation as its original strip representative. Real and binary
bounds use the latter and odd divisibility uses the former.
No bound on the support of a correcting multiple uniformly in
D or N is required. Each calculation takes the sequence limit
with those parameters fixed.

## 2. Jet ranks and the higher-rank box

A second way to see the box argument is to fix a primitive
direction e₀ of positive weight ρ. Label each coset by its unique
representative of weight in [0,ρ). In the original coordinates,
fixing the last r−1 exponents gives at most 1+ceil(dρ) choices
of the first exponent. So any bounded boundary layer in the
last r−1 coordinates costs O(N^(r−2)) labels. Translation by a
fixed coset adds a bounded vector then corrects by a bounded
multiple of e₀, proving the claimed boundary estimate for any
finite set of translations. Equidistribution in the second
coordinate gives ρdN^(r−1)+o(N^(r−1)) labels.

There is a basis detail worth stating explicitly. Complete e₀
to an integral basis and write U for its monomial. The projection
of each label to the complementary coordinates is well defined.
Its U coordinate **in that new basis can be unbounded**. Reduction
modulo powers of the degree-g binomial in U still affects only
the scalar coefficients of the jet basis, since that binomial
has coefficients in K and an invertible constant term. Thus
each complementary label occurs with at most g k(k+1)/2 scalar
slots for the k-jet, with no extra support in the complementary
coordinates. The change of basis is harmless.

Over the fraction field of the complementary Laurent ring, split
the binomial after scalar extension. At a root where P has
order u, multiplication by P in the k-jet has rank
(k−u)₊((k−u)₊+1)/2. This follows by the noncancellation of the
lowest homogeneous product. The quotient dimension is at most
ku at this root, and hence at most gkμ in total. Over K choose
independent multiplication columns over that fraction field
and translate them by interior labels. A dependence over K
would give a Laurent dependence of the columns, impossible.
Their images vanish in the quotient and their supports remain
inside the enlarged box. Subtracting them from ambient slots
gives the claimed normalised upper bound ρgkμ. The argument
counts actual independent vectors, so retains all torsion.
The same reasoning applies to each child ideal separately.

## 3. Equality and the fixed curve

The bound from the first jet and the weight range of P₀ force
equality at every component of X+1. In higher rank after removing
these factors the residual Laurent polynomial has weight range
zero, hence is a monomial. Its lowest weight must be zero and
injectivity of the weight map makes it a scalar. Inversion is
therefore legitimate. In each component of order u the coefficient
at complementary degree m−j contributes local order
ord(P_j)+m−u. Primitivity gives minimum m−u. The complementary
jet bound forces D₀=mz. For z=1 the single-child jet bound
instead suffices because the specialised polynomial cannot
vanish identically by primitivity. Every child specialisation
is now P_m(Z+1)^m.

For rational rates fix the residue of a modulo d. Work in the
complex sequence field for the roots of unity and the positive
real scalings w_i. There are finitely many possible monic
polynomials f since the multiplicities at the fixed roots of
−1 are nonnegative and sum to dD₀. If some h_i does not divide
d, invariance under a primitive h_i-th root would carry a root
of T^d+1 outside that root set. Thus this w_i, and then all
w_j by common value, lie in fixed finite sets. A subsequence
fixes them and the v_i. Conversely if any rate is irrational,
Y_i=1 has components on which the first coordinate is nonconstant,
so P₀ cannot be constant there. This uses all jets jointly only
to obtain algebraicity, then one jet at a time.

The [Siegel statement in §1.2](https://d-nb.info/1270973843/34#page=3)
and [Corvaja and Zannier's account](https://annals.math.princeton.edu/2004/160-2/p09)
support the fixed-curve step. One discards finitely many singular
points and counts missing places on the smooth completion. The
zeros and poles of T are disjoint, nonempty and missing because
both T and 1/T are affine coordinates. Uniqueness of each makes
both rational. In a rational parameter the divisor of T then
gives the stated monomial, and Z has no poles outside the two
places. A negative Laurent exponent would force a negative binary
valuation at large powers of two. Clearing the fixed denominators
in the two polynomial divisions preserves divisibility of the
integer remainders by the evaluated divisors. The first remainder
is multiplied by V of log o(a), harmless against the fixed degree
gap. The final positive-root contradiction follows.

For the application I checked [CubicDivisionBound](CubicDivisionBound.md)
through the 3/10 bound only. A positive limiting contributor has
odd exponent, so b is odd and divides its odd successor part.
The product VH has log o(a) by the displayed abundance estimate
there and the factorial bound on the seed count. This excludes
a contributor paid solely by nonseeds. The 3/10 estimate excludes
a reciprocal strictly above 1/4. The tail induction then uses
R_{k−1}≤2R_k+o(a) from [ReturnTail](ReturnTail.md), starting
at R₃≥a/4−o(a).

I ran `python3 check_digit_strip_bound.py` with assertions enabled.
The four counts were 660, 139, 119 and 819. These controls are
finite examples and do not test the higher-rank proof.

## 4. A further restriction on the reciprocal exception

Suppose Στ_i>z(1−z) for the children of one seed in the draft.
All rates must be reciprocal, so put n_i=d/h_i. With the above
monic f whose roots are d-th roots of −1, we have

    f(w_i)=f(w_j),        w_i^d = 2^(a−n_i t_i)/b_i^n_i.

At any odd prime, in an extension of its valuation to the
algebraic numbers, every root of f is a unit. The valuation
of w_i is nonpositive. If it is negative the valuation of f(w_i)
is exactly deg(f) times that of w_i. Otherwise f(w_i) is integral
at this place. Equality therefore forces equality of all odd
valuations of the w_i. This is a pointwise calculation on the
chosen subsequence, using the fixed polynomial and positive real
algebraic w_i at each index. In particular

    b_i^n_i = b_j^n_j,           w_i/w_j ∈ 2^((1/d)ℤ).

Two w_i cannot be equal eventually. Equality would give
(q_i+1)^n_i=(q_j+1)^n_j. After dividing the exponents by their
gcd, the bases are powers of the same positive integer B tending
to infinity. Any power with exponent greater than one makes
the corresponding q composite by B−1 divisibility. Equal powers
would give identical primes.

No distinct pair can have ratio staying in a compact subinterval
of the positive reals. Otherwise extract a fixed ratio c≠1
from the displayed discrete set. The nonzero polynomial
f(cx)−f(x) fixes the possible w_j to a finite set and by the
common value fixes all others. This is the fixed-curve
contradiction of the draft.

Order three such numbers w₁<w₂<w₃ along a subsequence. Both
successive ratios tend to zero. But the largest is bounded
above, since equality of f(w₂) and f(w₃) is impossible for
w₃ tending to infinity with w₂=o(w₃) by the leading term.
Thus w₁,w₂ both tend to zero. The first nonconstant term of
f at zero makes f(w₁)−f(w₂) nonzero eventually, another
contradiction. Consequently **for any fixed list of at least
three distinct positive-rate children of one seed,**

    Σ τ_i ≤ z(1−z) ≤ 1/4.

For an exceptional pair, f must also be invariant under each
group of h_i-th roots of unity, since any failure fixes w_i
by the same polynomial test. Thus f(x)=g(x^L) for
L=lcm(h₁,h₂), and g has all roots among the G-th roots of −1
with G=d/L=gcd(n₁,n₂). The polynomial f has real coefficients
by conjugation of the rational P₀ after positive rescaling.
If G=1 or 2, g is therefore a positive power of x+1 or x²+1,
respectively, injective on the positive reals. Hence an exceptional
pair needs G≥3, the common odd power identity above and a ratio
of w's escaping every compact positive interval. These tests
alone leave that case open.
