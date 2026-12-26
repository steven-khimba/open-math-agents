# Conjugate heights on finite covers of a terminal surface

**Conditional result and limitation.** Use the proposed surface
calculation of [Residue7](Residue7.md), including its geometric
inputs. The example below is elementary apart from invoking
Residue7 for the downstairs height bound. It is not a unitary
perfect number or a path of primes.

Let B = k(x,w) be one of the rational surface fields in Residue7
with a positive lower bound S for the square of the height class
on every surface obtained by point blowups. Write b,h for the
rates of x,w and put

    γ = S/(2(b+h)) > 0.

As before k is the small field in the rational sequence field,
a tends to infinity, and all rates are ultralimits after division
by a. Write h* for the height rate and ρ for the rate of the real
log absolute value on nonzero elements. Logs are binary.

**Result.** In an algebraic extension of bounded degree over B,
any sequence of positive-rate integers whose rates tend to zero
must have unboundedly large conjugates. More precisely, the maximum
conjugate height rate tends to infinity. This holds even when
the extensions vary with the integers. In a fixed finite cover it
also forces unbounded growth of the bidegrees of the equations
over the original surface. A quadratic example shows that a
height gap for all rational functions downstairs does not imply
a height gap for the chosen rational lift upstairs.

## Counting the possible rates on covers

If f ∈ B is nonzero, write f = P(x,w)/Q(x,w) in coprime
polynomials over k, with

    d_x = max(deg_x P, deg_x Q),      d_w = max(deg_w P, deg_w Q).

The final intersection estimate in Residue7 gives

    h*(f) ≥ γ(d_x+d_w).                                              (1)

Indeed the general member of the pencil on the product has
bidegree (d_x,d_w). Homogenise both polynomials to the indicated
bidegree. They have no common coordinate divisor at infinity,
by the maxima, and no common affine component by coprimality.
Thus the intersection of the resolved general fibre with the
pullback of the sum of the rulings is exactly d_x+d_w.

Let y be a nonzero element of the rational sequence field algebraic
over B, with monic minimal polynomial

    Y^e + A₁Y^{e−1} + ⋯ + A_e.

Write M(y) for the normalised projective height of [1:A₁:…:A_e].
Then for any fixed d ≥ 1 and H ≥ 0,

    #{ρ(y) : e ≤ d, M(y) ≤ H} ≤ d ((L+1)(L+2)/2)²,
    L = floor(H/γ).                                                  (2)

To prove this, each nonzero coefficient has height rate ≤ H.
By (1) its numerator and denominator belong to the space V_L
of polynomials of total degree at most L over k. This space has
dimension N = (L+1)(L+2)/2 by independence of x,w.

At first sight one gets N² rates of coefficients and then N⁴
rates of differences. Instead use the **joint** height bound
to bound the height of every quotient of two nonzero coefficients,
including the leading coefficient. By (1) each such quotient has
numerator and denominator in V_L. A finite-dimensional vector
space over k has at most its dimension many real rates on nonzero
elements. Indeed vectors of distinct rates are linearly independent
since every nonzero scalar in k has rate zero and the unique
highest rate cannot cancel. Thus the quotients have at most N²
possible rates. In a vanishing sum of the monomials of the minimal
polynomial the highest rate must be attained twice. Consequently
ρ(y) is one of these quotient rates divided by an integer between
1 and d, giving (2).

If b/h is irrational the stronger upper bound d(2L+1)² holds,
since distinct monomials have distinct rates ib+jh. Each
quotient rate is then a difference of two such rates.

### What these heights measure

For each index of the rational sequence, specialise the monic
polynomial at the actual rational coefficient values and list
its e roots in the algebraic numbers with multiplicity. One of
these is the actual y, on an ultrafilter-large set. Let C(y)
be the ultralimit of the largest of the e absolute logarithmic
Weil heights divided by a. Specialisation is not assumed to
preserve irreducibility. The roots are the specialisations of
the algebraic branches, and need not be number-field conjugates
of the rational value y.

    M(y) ≤ e C(y).                                                    (3)

Indeed at a finite place the coefficient sup norm is at most
the product of max(1,|root|) over the roots, and at an infinite
place a factor 2^e suffices by elementary symmetric functions.
Sum over the places of a splitting field with the usual weights.
The additive e disappears after normalisation. Conversely each
root has height at most the coefficient projective height plus
one bit by the local root bound, so C(y) is finite for fixed y.

For integers of positive rate ρ(y) = h*(y). In a list of such
integers with ρ(y) → 0 and degrees ≤ d, (2) forces M(y) → ∞,
since each fixed H allows only finitely many strictly positive
rates. Hence C(y) → ∞ by (3). In particular one of the branches
other than the chosen one must become large. The same proof
using (1) and the vector space argument directly shows that the
maximum bidegree among the coefficients must tend to infinity.

For the first m distinct positive rates in any such list,
max M(y) is at least γ((m/d)^{1/4}−2), by (2). All these statements
are about a list of elements of the sequence field. The initial
ultralimit is taken separately for each element before varying m.

## An explicit quadratic cover with no height gap

Take a → ∞ through positive integers. Let M be the largest odd
integer ≤ a/2. Set

    β = (√2−1)/2,     N = floor(βa),     U = 2^M,     V = 2^N,
    x = 2^a−1,        w = U+V+1.

The rate of x is b = 1 and that of ν₂(x+1) is c = 1. The rate
of w is h = 1/2 and the contact with its rational residue 1 at
2 has rate β. Thus the lower bound h(c−h)−β b in
[Residue7, equation (7)](Residue7.md#crossings-at-finite-places)
is 1/4−β > 0. The calculation of that inequality requires only
independence and the integer, height and local conditions on x,w.
It does not use primality or the occurrence of a path.

Distinct monomials in U,V have distinct rates by irrationality of
β. Hence U,V are independent over k. Since x+1 is a member of
k* times U², we have

    B = k(U²,U+V),       E = k(U,V),       [E:B] = 2.

Indeed U satisfies a quadratic equation and the nontrivial
automorphism fixes U+V while sending U to −U and V to V+2U.
This also verifies independence of x,w.

For j ≥ 0 define positive integers A_j,B_j by

    A_j + B_j√2 = (3+2√2)^{j+1},      m_j = A_j−B_j,    n_j = B_j.

Here A_j is odd, B_j even and gcd(m_j,n_j) = 1 by the Pell
identity. Let

    f_j = (U^{m_j} / V^{n_j})^{2^j},         y_j = 1+f_j.

The exponent of 2 in f_j is 2^j(m_j M−n_j N). For each fixed j
the parenthesis is eventually positive and odd. Therefore f_j
is an integer of rate

    ρ(f_j) = 2^{j−1}(3−2√2)^{j+1} → 0.

The y_j are positive odd integers with the same rates. They are
pairwise coprime in the sequence sense. A common odd prime divisor
of two values 1+2^k would require the 2-adic order of the
multiplicative order of 2 at that prime to equal ν₂(k)+1 in
both cases, whereas here ν₂(k) = j. Each fixed finite set works
simultaneously for all sufficiently large a.

Even the Laurent polynomials 1+(U^{m_j}V^{−n_j})^{2^j}
are irreducible over k in the Laurent ring of U,V. The primitive
exponent vector (m_j,−n_j) extends to an integral lattice basis.
In the new coordinate this is the cyclotomic polynomial
1+T^{2^j}, irreducible over the rationals and still irreducible
over k since every element of k algebraic over the rationals
is rational. This assertion concerns the chosen Laurent ring,
not the actual prime factorisation of the integers.

For the nontrivial automorphism σ of E/B,

    σ(f_j) = (−1)^{2^j m_j} f_j / (1+2U/V)^{2^j n_j}.

The displayed denominator is odd and coprime to f_j, and it
remains the full denominator after adding 1. Thus

    h*(σ(y_j)) ≥ 2^j n_j (1/2−β) → ∞.

This exhibits the exact asymmetry behind (3), within a single
fixed finite extension embedded in the rational sequence field.

The construction still works with x any positive integer sequence
such that x+1 = A 2^a with A odd of log o(a). This includes any
sequence of primes of that form **if supplied**. No assertion
of existence of infinitely many such primes is needed or made.
The y_j in the construction are not asserted to be primes or
to satisfy the directed path conditions. Thus this example
rules out an unrestricted ascent of the height gap by itself.
It leaves the extra arithmetic of the original path available.
