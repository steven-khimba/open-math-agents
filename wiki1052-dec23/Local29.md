# A strictly increasing dyadic quantity after arbitrary factorisations

Consider one binary start of [Runs27](Runs27.md), with
X=2^m, m=a/3^(j+1). Work under bounded limiting radical and
the polynomial visibility and subdivision hypotheses of
[Thirds13](Thirds13.md). Use a visible prime q represented by
a polynomial f(Z) of fixed degree d>0 with rational coefficients
of negligible log height on a fixed subdivision

    X=2^b Z^N.

The representation is an equality at the actual sequence,
including any normalising cofactor in f. As usual the statements
about a fixed path or finite family hold on the ultrafilter.
The conclusions below concern genuine polynomial factors and do
not assume that the full new numerator is irreducible.

**One can choose a path with no repeated prime through arbitrary
factorisations, using q+1 at odd exponents and q^h+1 at even
exponents, h the full two-part.** Here one stops at a missing
factor or whenever the polynomial visibility hypothesis ceases
to supply a continuation. Under tightness, if all steps supply
continuations, such a path requires unbounded subdivisions.
In particular confinement to one fixed subdivision, even after
the first few genuine splits, is impossible.

## Mean order at two

Define the quantity

    B(f)= b + N (ord₂ f(0) − ord₂ lc(f))/d.

This is the mean of b+N ord₂(α) over roots α of f with
multiplicity. We use only polynomials without real roots.
This holds for the seed. It persists on substitution, on
passing to factors and on taking the two shifts above, since
each prime polynomial has positive leading coefficient and is
therefore positive everywhere on the real axis. Positivity of
the leading coefficient follows from the actual positive
value, exponential size of the variable and negligible height
of all fixed-degree coefficients.

The quantity B is unchanged by scalar factors and by further
subdivision Z=2^c W^M with the new parameters b+Nc,NM.
It is additive by degree-weighted mean over the factors of a
polynomial. Two representations of the same visible prime have
the same B by passing to a common subdivision. Their polynomial
identity follows from the negligible coefficient heights and
positive log rate of the variable. In particular no root or
coefficient valuation needs to stabilise as an ordinary integer.

The actual odd prime f(Z) implies ord₂ f(0)=0. Indeed every
positive-degree term at this argument has order growing at
least linearly in a, since Z is a power of two of positive
rate. Thus for h=1 or for any power of two h≥2,

    B(f^h+1) = B(f) + N ord₂(f(0)^h+1)/(hd)
             ≥ B(f) + N/(hd).                                     (1)

For even h the displayed order is exactly one. For odd
exponents h=1 the order is finite by positivity at zero.
Choose an irreducible factor g of at least the mean B on
the current line. **Every irreducible factor of g on every
further subdivision has precisely B(g).** Indeed the map
W↦2^c W^M sends its roots onto the roots of g, with equal
multiplicity over each root by Galois transitivity. On root
orders the transformation is exactly the affine change in
the definition of B. This argument is pointwise over ℚ and
applies along the ultrafilter for each fixed subdivision.

Thus any visible prime represented by a polynomial through
this selected factor has strictly larger B, without needing
a finite simultaneous realisation of all children. To see it
suffices to have a polynomial representation, pass to a
common refinement. The prime polynomial and the selected
factor there have a common irreducible divisor by the
resultant bound, since the visible prime has positive rate
and the coefficients negligible height. The prime polynomial
is itself irreducible up to scalar. Otherwise its two
positive-degree factors may be taken of negligible height
by the usual fixed-degree factor bound. Clearing denominators
and evaluating gives a product equal to the prime times a
negligible-height integer, impossible since both factors
have positive rate. A Laurent representation on this line also
suffices. Writing it as Z^k times a polynomial with nonzero
constant term, the latter has order o(a) at the argument,
so the actual prime being odd forces k=0.

If the rates of distinct visible primes are summable, the
path rates must tend to zero and their sum is bounded by the
radical rate R. The rate at a vertex is d/(3^(j+1)N), with
d≥2 because the polynomial has no real roots. Consequently
along an infinite such path

    Σ 1/N ≤ 3^(j+1) R/2.

Here one may take the least available subdivision denominator
at each vertex. Also rational abc on q^e+1 gives the uniform
bound e times the prime rate ≤ 2(R+prime rate) as in Runs27.
Thus the jumps in (1) are bounded below by a positive constant
depending only on R and the fixed start.

## A separate invariant for the Q and T choices at three

On the original unrefined line, use q^h+1 at even exponents
and P(q)=q²−q+1 at odd multiples of three, with the actual
residue rule of Runs27. For every polynomial prime factor
selected at any step, even after genuine splits, all roots
satisfy

    1/2 ≤ ord₃(α+1) < 1.                                           (2)

This improves the upper endpoint of [Audit28](Audit28.md)
in this setting. For the seed it follows from the quadratic
equation. Suppose it holds for f representing the current
prime. The variable X is −1 modulo three, and f(X) is a
three-adic unit since the visible prime is different from three.
Factoring over the algebraic closure, (2) gives f(−1) a unit
and

    f(−1+3Z) / f(−1) = ∏ (1−3Z/(α+1)) ≡ 1 mod 3

coefficientwise. Indeed all nonconstant coefficients have
positive order and are rational. Thus on the full closed
disc of order at least one, f agrees to order at least one
with a rational unit. No such value is a primitive sixth
root (distance order 1/2 from −1) or a primitive root of
order 2h for even h (residue outside the prime field).
Outside the disc of order at least 1/2 every factor of
f(x)/f(−1) has negative order, so f(x) cannot be a root of
unity there either. This proves (2) for the next numerator
and each of its factors. In particular marks from distinct
binary starts on these lines cannot overlap by the cubing
argument of Audit28.

One part of this statement persists after **arbitrary**
subdivisions. In the actual coordinate Z, let z₀ denote
its actual integer argument. At every vertex one has

    f(z₀+3W) ≡ f(z₀) ≠ 0 mod 3

coefficientwise. This holds under substitution by a power
times a dyadic unit. Given this property, each power or
P numerator has no root in the closed disc z₀+3W with W
integral over the local valuation ring, by the same root of
unity argument. Every factor normalised to a unit at z₀
therefore has the property by its product expansion. Also
all roots remain three-adically integral. This is true
initially and under substitution. For a polynomial with
integral roots and unit value at z₀ the leading coefficient
has nonpositive order, so outside the integral disc its
value cannot be a root of unity.

It follows that the nonnegative integer −ord₃ lc(f) counts
the sum of orders of root distances from z₀, with each order
in [0,1). It does not change under subdivision. Over a full
factorisation into factors normalised to have unit value at
z₀, these sums add to h times the old sum for an even step,
or twice the old sum plus one for T₋ and twice the old sum
for T₊. This follows by taking the order of the numerator
at z₀ minus that of its leading coefficient. In particular
the use of T₊ provides no strict increase of this mean.
After a subdivision the lower endpoint in (2) need not
follow from the actual-disc argument alone.

The strict path and the three-adic assertions concern
different choices at odd exponents. The unrestricted shrinking
of rates on finer subdivisions remains an obstruction to
turning nonrepetition into a contradiction.
