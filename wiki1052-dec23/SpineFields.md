# Differential estimates for descending paths

This note supplies the field arguments for [the matching proof](SpineMatching.md).
Use [PrefixTorus](PrefixTorus.md) throughout, including its **external
truncated Vojta and finite-cover inputs**. These are written arguments.
Use one nonprincipal ultrafilter with scale H→∞. Denote the field
of rational sequences of height O(H) by L, the subfield of height
o(H) by k, and the multiplicative group of nonzero elements with
o(H) logarithmic radical (both numerator and denominator) by U.
Put K=k(U), write h* for lim h/H and ρ for lim log₂|·|/H.
K is relatively algebraically closed in L. Indeed the finite-cover
argument of PrefixTorus §2, up to and including the torus coordinates
t but before excluding poles, writes any such algebraic element
as a rational function of members of U.

## Three differential estimates

In the applications take a finite independent list z over K in
L, extend the logarithmic coordinate derivations uniquely to the
relative algebraic closure of K(z) in L and put E=2∑ h*(z_j).
For any computation only finitely many K-coefficients occur.
As in PrefixTorus take a transcendence basis u over k from the
finitely many U entries needed, and a basis s for the small
coefficient field over Q. Use the wedge ω of dlog of s,u,z.
Resolve all maps and divisors beforehand. The old boundary D
consists of the reduced zeros and poles of the coordinates s,u,z.
Its count divided by H is at most E+o(1), so the zero divisor
Z of ω as a section of K_model+D has height at most (E+o(1))H.

* For any nonzero algebraic f over K(z), the logarithmic partial
  derivative ∂log f/∂log z_j has h* at most E+2h*(f). Add the
  zeros and poles of f, and compare ω with the wedge obtained by
  replacing dlog z_j by dlog f. Their ratio is the asserted partial
  derivative by algebraicity of all coefficient extensions.
* Its **real rate** is at most E, independently of f. In fact for
  the new boundary components G the count increment is at most
  h(G)−λ_{G,∞}+O(1). The height inequality thus gives
  h(Z)+λ_{G,∞}≤(E+o(1))H. The old section has zero divisor Z+G
  in the new bundle, so the local bound for the ratio gives the
  result. In particular any fixed coordinate derivative D₀, ordinary
  or logarithmic, satisfies ρ(D₀ f)≤ρ(f)+M with M independent of f.
  For an ordinary derivative include the fixed rate of 1/z_j.
* If f is transcendental over K(z) and 0≠g is algebraic over K(z),
  then −ρ(f/g−1)≤E+2h*(f). Append dlog f to ω and apply the
  two-section argument of PrefixTorus §1. The old count is increased
  by at most 2h(f) and ω∧dlog g vanishes.

In all three statements one uses a fixed model at a time, then takes
limits. The displayed constants are independent of its dimension.

## Detection at a large prime

Let p have lim log₂ p/H=γ>0. Its orders define an integer valuation
ν on L by ultralimits since each order is bounded. Suppose E<γ.
For D₀=∂/∂log z_j and nonzero f,g algebraic over K(z),

    ν(D₀ f/f)<0,   ν(f)>0,   D₀ g=0    imply    ν(g)=0.              (1)

Suppose otherwise. Resolve also f,g and add their remaining zero
and pole components G to D. At p the old boundary cannot be met,
since its entire count is less than log₂ p. The point must meet G.
Write Δ for the count increment. As above

    h(Z)+h(G)−Δ ≤ (E+o(1))H.

At good primes each contact with G costs its full intersection
multiplicity times log prime in h(G), against at most one copy
in Δ. Thus at p the contact is simple on exactly one component
and Z is avoided. All fixed bad primes are irrelevant since p→∞.
Both f and g have nonzero orders m,n there because the maps were
resolved. Locally dlog f−(m/n)dlog g is regular, since after
taking the corresponding integer powers the quotient is a unit.
This uses a smooth local branch, or étale coordinates. Replacing
dlog z_j in ω by that difference gives a form regular at the
reduction point and leaves the ratio D₀ f/f unchanged. The old
section is a unit there, so the ratio is p-integral, a contradiction.
All assertions about forms spread out over the fixed model outside
finitely many primes.

If (1) shows triviality on a field, it holds on its relative
algebraic closure too, by applying the valuation to a minimal
polynomial with nonzero constant term.

## Elements approximable by multiplicative factors

Call b∈L* approximable here if for every ε>0 it has b=g y,
g∈K*, h*(y)<ε. These elements form a group. For an independent
list of them over K, one may replace each with its y coordinate
in a basis without changing logarithmic derivatives over K.
Consequently such a list costs zero in the first two differential
estimates by letting ε decrease **after** each fixed estimate.
The same applies to a differentiated target if one takes its
logarithmic derivative and first divides it by a member of K*.

Any finite list of approximable elements multiplicatively
independent modulo K* is algebraically independent over K.
Otherwise, on a minimal dependent sublist the logarithmic partials
of the last element have h*=0, so lie in k. Taking the norm and
orders at zero in each variable as in PrefixTorus §3 makes these
partials rational. Clearing denominators gives a nontrivial
monomial algebraic over K, thus in K by relative closure.

## Finite trees and the support of a fixed rational function

A finite tree here has positive integer values X_v with ρ(X_v)>0,
related by X_v=D_v∏ X_w−1 over children w, where D_v∈U are positive
integers. For any collection of roots of such trees which are
powers of distinct primes p_i of positive rate, **any fixed f∈K***
has nonzero valuation at only finitely many of the p_i.

Work with any fixed finite sublist. Take a multiplicative basis
modulo k* for all units used in the trees and a fixed expression
of f as a ratio of sums of U-elements. By PrefixTorus §3 these
basis elements are algebraically independent over k. Work in the
Laurent polynomial ring over k on this basis. For every fixed
irreducible nonmonomial factor g of a tree root, some positive
normalised log radical must occur in the numerator of its value.
Otherwise 1/g is a finite sum of U-elements by PrefixTorus §2.
After a further common lattice enlargement the polynomial g
would be a unit, impossible since the distinct monomials remain
distinct and units of a Laurent polynomial ring are monomials
times scalars.

All finite prime supports of the basis and of the finitely many
coefficients together cost o(H) in log radical. Outside them a
factor of the ith tree can only have numerator support at p_i
and has no denominator support. Consequently it vanishes modulo
p_i. Two different irreducible factors cannot both vanish there.
Indeed take the torus model with the small coefficient base as
in PrefixTorus §3. The old zeros and poles of the coordinates
cost o(H). The reduction at p_i is in the open torus and generic
over the small parameters, since all nonzero elements of k have
valuation zero there. Two relatively prime Laurent polynomials
would put the point in codimension at least two off the old
boundary. Blowing up its reduction locus costs at least log₂ p_i
in discrepancy, impossible by (1) of PrefixTorus with the reduced
inverse old boundary. See [the blowup calculation](VojtaTwoSteps.md#two-consequences-of-saturation-on-a-product-of-projective-lines).

Thus there is just one distinct nonmonomial factor per root.
Different p_i give different factors, and if ν_{p_i}(f)≠0 the
factor divides the fixed numerator or denominator polynomial
of f in the current lattice.

Now scale each unit u by t^ρ(u) for real t>0, evaluating along
the sequence. This respects products and the finite Laurent
identities since the small coefficients have rate zero. Every
finite tree root has a positive zero in (0,1). At a leaf the
positive rate of D forces a zero. At a child zero the parent
is −1, and its value at 1 is positive. Each indicated irreducible
factor must therefore have a positive zero. All these assertions
hold simultaneously on an ultrafilter-large set for the finite
list. No specialisation is identically zero by evaluating at 1.

Coincident zeros contribute with multiplicity. A nonzero sum of
d real powers of t with real coefficients has at most d−1 positive
zeros with multiplicity, by dividing out the lowest power and
applying Rolle's theorem inductively. The original number of
terms for f is fixed even when the lattice is enlarged. This
gives the claimed uniform bound over all finite sublists.

## An infinite descending path cannot start in K

Let X_0,X_1,… be positive integers of rates x_i>0 tending weakly
down to zero. Suppose

    X_i = A_i X_{i+1} − 1,

where A_i is a positive integer in U times a finite product of
finite tree roots as above. Write P_i=∏_{l<i} A_l, P_0=1.
Then ρ(P_i)=x_0−x_i. If X_0∈K then every X_i∈K and each is
a finite Laurent sum by PrefixTorus §2. Moreover every collected
term has rate ≥0. Indeed the local estimate in PrefixTorus §4
bounds its total log denominator by that of X_i plus o(H),
which is o(H) by integrality. The largest term rate is x_i by
rate separation. All terms of that highest rate have **positive
sum** along the ultrafilter since X_i>0 and the lower rates
are strictly separated.

Use the same real scaling on any fixed finite portion, including
the terms representing X_0 and X_i. We have identically

    X_i(t) = X_0(t)/P_i(t) + ∑_{l<i} 1/(A_l(t)…A_{i−1}(t)).         (2)

The reciprocal of each A_l(t) has a convergent expansion at
positive infinity with positive coefficients and highest power
−ρ(A_l). For a finite tree this follows inductively by writing
1/X = z/(1−z), z=D^(−1)∏ (1/X_child). The leading power of z is
strictly negative and one expands geometrically. All such series
have only finitely many powers above any fixed threshold, since
there are finitely many strictly negative generating increments
in a fixed tree.

Choose i large with x_i>x_{i+1}, and with x_0−x_i larger than
every nonleading power in the fixed X_0(t). There are infinitely
many strict drops. In (2) only the positive leading coefficient
of X_0(t) can affect powers ≥0 in the first term. All other
summands have nonnegative coefficients at those powers. The
left side has only nonnegative powers. Comparing these finitely
many powers at infinity shows X_i(t)>0 for every t>0.

But A_i has positive rate. If it contains a finite tree root it
has a positive zero, where X_i(t)=−1. Otherwise it is a single
positive multiple of t^(x_i−x_{i+1}), and X_{i+1}(t) is bounded
at zero, again contradicting positivity. This proves X_0∉K.
Only a fixed finite set of identities is evaluated once i is chosen.
