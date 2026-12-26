# A simultaneous multiplicity obstruction on the conic tower

**Conditional result.** Use the hypotheses, field W and geometric
arguments of [Residue9](Residue9.md). Suppose an infinite simple
backwards path of rank one over W is in the remaining two-pole
case. The one-pole alternative is treated separately below.
Its estimate (2) forces arbitrarily small affine parameters on
any stabilised tower. The common-denominator exclusion rules
this out when even one finite W point of a sufficiently long
prefix has denominator support covered, up to negligible
radical, by finitely many positive-rate primes.
The signs in what follows use the actual integer payment
quotients. A statement about abstract conics alone would lack
this input.

Take any sufficiently late prefix field M over W with its
conjugate poles. On its curve choose a parameter t over
J = W(√d), with d negative and in the small field k as in
[Residue9](Residue9.md#the-quadratic-splitting-field-in-a-persistent-two-pole-tower).
Thus bar(t)=c/t for some c in W*, where the bar denotes the
nontrivial involution. Expand each nonconstant prime coordinate
of this prefix as

    q = Σ_{j=−r_q}^{r_q} A_{q,j} t^j,         A_{q,j} ∈ J,
    N_{q,j} = A_{q,j} A_{q,−j} = A_{q,j} bar(A_{q,j}) c^j.

Only nonzero terms with j>0 are used in N. The numbers N_{q,j}
are in W and are independent of rescaling the parameter.
Interchanging the poles gives the same numbers. The opposite
terms are conjugate at actual specialisations. Each N is positive
and has denominator of log o(a) by the place estimates of
Residue9. Its log absolute value has rate at most 2b_q, since
the same derivative interpolation at infinity bounds the real
log rate of every term by b_q.

**Claim.** For every later prefix of degree m over M, there is
a set of rational primes of strictly positive log radical rate
on which the following conditions hold simultaneously.

1. The quadratic field at the actual index splits at each p.
2. There is a positive odd integer l, the same throughout the
   set, such that for every indicated q and j,

       ν_p(N_{q,j}) ≥ m j l,         ν_p(N_{q,j}) ≡ j (mod 2).       (1)

   The orders on the left can all be taken constant throughout
   that set.
3. At either place above p the orders of the two opposite
   monomials of q differ in absolute value by exactly m j l.

In particular, an unbounded tower requires **one fixed finite
list of coefficient norms to have common prime divisors of
arbitrarily large multiplicity on sets of positive log radical
rate**. One may prescribe any starting prefix, and then any
larger finite list of prefix primes before applying the claim.
The positive rate need not be uniform in the degree. A growing
tower is excluded as soon as a single one of the norms has
bounded multiplicity away from negligible radical. If the bound
is B for N_{q,j}, all subsequent degrees over that prefix are
at most B/j. This conclusion concerns actual prime orders, not
exponents in a chosen presentation over W.

## A sign-changing coefficient divisor

Extend the later prefix if needed so that its last prime has
rate below the terminal binary payment. First prove the claim
with the extended degree. The ratio of that degree to the
original m is odd by Residue9 and can be absorbed in l.

On the final curve choose a parameter T with bar(T)=C/T.
Orient it so that t = A T^m for A in J*. The two-pole maps
are monomials over J. Then C is positive at the actual indices.
Use one chart x of [Residue9, property 2](Residue9.md#finite-coordinate-descriptions)
for C, for the rational components of the coefficients of
all prime and quotient expansions in T, for their nonzero
norms and for the corresponding opposite-term products. Include
z+1 for the terminal z. Include also the fixed earlier products
N_{q,j} and the rational components and norms of the nonzero
coefficients A_{q,j} A^j in these expansions. We identify the
field of this chart with k(x). The coefficient field k'=k(√d)
is quadratic and x remains independent over k'.

Scale each x_i to x_i s^{β(x_i)} for 0<s≤1 at the actual
indices. Except at finitely many singular values all expressions
are defined, and a nonzero expression has only finitely many
zeros. Indeed a nonzero sum of distinct real powers has this
property by Rolle's theorem, and the original expressions
are nonzero at 1 on an ultrafilter-large set.

C must take negative values somewhere along this scaling.
Suppose it stayed nonnegative wherever defined. At each zero
or pole in (0,1) it then has even order. Continue the positive
square root from 1 as a real meromorphic square root on (0,1],
allowing sign changes at even-order zeros and poles. Set

    T(s) = T(1) sqrt(C(s)) / sqrt(C(1)).

Every term of each expansion now has squared modulus equal
to its opposite-term product evaluated at x(s). Here the
constant term uses its square. These products are Laurent
polynomials on the chart by their negligible log denominators.
Thus singularities of the meromorphic terms on the positive
axis are removable. Conjugacy gives real continuous values for
all listed functions, and all the polynomial payment identities
persist. The terms of z+1 tend to zero at s=0 because their
squared moduli have β at least twice the binary payment, by
the monomial estimates in Residue9. The payment argument of
that note gives a rate for the last prime at least the terminal
payment, a contradiction.

Consequently some irreducible nonmonomial Laurent factor g
of C over k occurs with **odd** order and changes sign along
the scaling. One can fix such a factor along the ultrafilter,
since the factorisation is finite. A Laurent unit has constant
sign on this path. Moreover g remains irreducible over k'.
If it split, the two distinct factors would be conjugate,
and g would be a Laurent unit times a norm. Such a norm is
a squared absolute value along the real scaling and cannot
change sign.

## Valuations above a transverse prime

Apply property 2 of the chart to g. At a positive rate of
primes p the order of every nonzero rational chart entry in
our finite list equals its formal order along g. We discard
the supports of the finitely many small coefficients and 2d.
For a coefficient B over k', at every place above these primes
one has

    ord(B) = ord_g(B).

Indeed write B = B₁+B₂√d with B₁,B₂ in k(x). The formal
order is the minimum order of the nonzero components, since g
remains irreducible over k'. More explicitly, cancellation at
that minimum in the residue field would put √d in the function
field of g. This would split g after the constant extension.
Thus both specialised conjugates have at least the formal
order, and their product has exactly twice that order, by
including B bar(B) in the rational list. This proves equality.

In particular ν_p(C) is odd. The quadratic places are unramified
after the exclusions. If p were inert then the two conjugate
values of T would have the same integral order, impossible
since their product is C. Thus p splits. Let the orders of
T at the two places be u,v. Their sum is odd, so |u−v| is a
positive odd integer. It may be fixed at one value l while
retaining positive log radical rate. In fact the sum over p
of (|u|+|v|) log p is O(a) by the height of T, so large values
can first be discarded. The fixed height bound here concerns
a single prefix.

The coefficient of T^{mj} in q is A_{q,j} A^j. It has equal
order at both places by the preceding calculation. The orders
of the monomial at the two places differ by mj(u−v), and the
opposite monomial is its conjugate. All these terms have
negligible log denominator, so after discarding weight o(a)
the two orders are nonnegative. Their sum is ν_p(N_{q,j}).
This proves all parts of the claim, including the parity since
m is odd. For example, an odd j forces the fixed numerator of
N_{q,j} to have arbitrarily large **odd** multiplicities if
the degrees grow.

## The fixed-field alternative on the conics

A useful consequence of bounded transition degree is an
approximation requirement on the common parameter. Write h*
for the ordinary absolute logarithmic height rate, allowing the
actual quadratic fields. For t as above set

    L(t) = inf h*(A t^n)/n,     A ∈ J*,  n ≥ 1.

The same definition works on a later curve. A change of parameter
by scaling or inversion does not change L. If t=A T^m then
L(t)=m L(T), since in the infimum for T one can restrict to
multiples of m by raising any candidate to the m-th power.
For an endpoint harmonic A_{q,r} t^r the finite denominators
are negligible and both complex absolute values have log rate
at most b_q. Thus L(t) ≤ b_q/r. In particular either L(t)=0,
or every later prime q_i of pole order r_i on its own prefix
requires degree at least L(t) r_i/b_i over this fixed field.
In the latter case the common unbounded-multiplicity conclusion
above necessarily applies.

For example, the bounded-multiplicity hypothesis applies whenever
one N_{q,j} belongs to K=k(U). Indeed use the Laurent polynomial
description of [PrefixTorus](PrefixTorus.md) for its negligible
denominator. Off the axes and coefficient primes each irreducible
factor is simple outside negligible radical, with negligible
overlap between distinct factors, by the marked torus argument.
Indeed, resolve the torus with all the reduced factor
divisors at once. Off the axes the singular and intersection
loci have codimension at least two, hence negligible radical
by the [blowup argument of Path4](Path4.md#detecting-every-divisor-on-the-torus). The count increment gives simplicity
on the remaining open. The maximum multiplicity in the fixed
Laurent polynomial now suffices.

## A different restriction in the one-pole case

Suppose a finite prefix over W has just one pole, with parameter
T at that pole. Let q=P(T) be any prime coordinate outside W,
of degree d and leading coefficient A. Define

    s = −[T^{d−1}]P/(d A),        b = lim log₂ q/a.

**Affine approximation.** There is an element B in W* such that

    h*( B (T−s) ) ≤ 4 b.                                            (2)

The constant is independent of the polynomial degree and the
heights of all coefficients. Consequently if the one-pole tower
stabilises, its common parameter T must satisfy

    inf { h*(B(T−s)) : B ∈ W*, s ∈ W } = 0.                         (3)

This follows by applying (2) to the later primes of rates tending
to zero. Every affine change of parameter over W gives the same
infimum. Relative algebraic closedness shows that no individual
pair attains zero.

### A derivative bound with a degree saving

Use [Audit9](Audit9.md) with the arbitrary-small-slack base W.
The calculation of the effective divisor and its denominator
uses only a polynomial prime with simple zero and a moving
valuation trivial on the base, both proved in Residue9. In
particular no real or binary rate assumption on W is needed.
On the resolved generically finite model over the base times
the q-line marked at 0 and ∞, let R be the log discrepancy for
the reduced inverse boundary. Write

    G = P'(T)^d / (A q^{d−1}),     R₀ = R − div₀(G)/d ≥ 0.

Write ε for the older slack. Since q itself costs b, the sum
of the height rate of R and the remaining slack is at most
b+ε. The height rate of div₀(G) equals h*(G) after resolving
its map. At q the order of G is −(d−1), by the simple zero
and triviality on W. Hence h*(G) ≥ (d−1)b.

For a nonzero polynomial f in T over W, expose its zeros and
poles on this same model, with the additional reduced components
E resolved in advance. Use as places S the old **base** boundary
contacts, fixed bad primes, infinity and 2. At the moving prime
q the base centre is generic, so q is absent from S. The sum
of local heights of E on S is bounded in rate by the remaining
slack, by the count increment. The ratio

    (f'/f) / (P'/q)

has poles bounded by R+E, by replacing dlog q by dlog f in
the wedge with the base frame. For f' nonzero, at a place v
the signed logarithm of |P'/q|_v / |A|_v^{1/d} equals

    (log |G|_v − log |q|_v)/d.

On S the second log is nonnegative. Combining the signed
identity with the local section estimate gives

    log⁺( |f'/f|_v / |A|_v^{1/d} )
       ≤ λ_{R₀,v} + λ_{E,v} + λ_{div∞(G),v}/d + O_v(1).

The notation O_v(1) allows summable constants on the fixed
model. The first two terms summed over S cost at most
b+ε−h*(G)/d in rate. For the last, the missing prime q already
costs (d−1)b in the total height h*(G). Thus the total derivative
loss on S is at most

    b+ε−h*(G)/d + (h*(G)−(d−1)b)/d = b/d + ε.                       (4)

One can expose the whole finite list of derivatives in advance.
The same estimates apply to each individually with the same
R and the same place set S.

### Extracting a small affine parameter

Apply (4) successively to P,P',…,P^{(d−2)}. Include the
coefficients of P and the inverse of A on the base boundary.
Outside S, T is integral by its equation and A is a unit.
Thus the local positive logarithms for the normalised final
derivative vanish there. Iterating and decreasing ε to zero
gives

    h*( A(T−s)^d ) / d ≤ b + (d−1)b/d ≤ 2b,

since P^{(d−1)}(T) = d! A (T−s). This includes d=1 without
any derivative steps. All fractional powers in the local
calculation denote real powers of absolute values.

Take the positive rational B with ν_p(B) the nearest integer
to ν_p(A)/d at every finite place, with either fixed convention
at ties. This sequence has height O(a), and belongs to W
since its support lies in the support of A. The order of
B(T−s) is a nearest integer to the order of A(T−s)^d divided
by d. Its positive and negative parts are each at most twice
the respective parts before rounding. Bounding the log numerator
and denominator separately gives (2).
This proves the affine approximation without using any algebraic
lifts of the rational sequence.

### A simultaneous near-specialisation

On the same prefix let f(T) be any nonzero polynomial taking
an integer value, of degree e. Write log den for the binary log
of the positive reduced denominator. Then

    lim log den(f(s))/a ≤ (2+1/d) e b,
    β(f(s)) ≥ β(f(T)) − (2+1/d) e b,                                (5)

with the conventions den(0)=1 and β(0)=+∞. To prove this,
use (4) for all successive derivatives up to order e−1.
Include all their coefficients and A and its inverse on the
older boundary. At each finite place let L_v be the sum of
the positive derivative losses in (4) for those derivatives
if v is in S, and zero otherwise. The positive logarithm of

    |f^{(j)}(T)|_v / |A|_v^{j/d}

is at most L_v at all finite places, by integrality outside S
and iteration inside S. At 2 the signed logarithm is at most
log |f(T)|₂ + L₂. The Taylor expansion about T expressing f(s)
adds at most e times the local positive logarithm of

    |A(T−s)^d|_v^{1/d}

and the bounded cost of factorials. The sums of these two
types of loss have rates at most e b/d and 2 e b respectively,
after decreasing ε to zero. This proves (5) with the same
specialisation s simultaneously for any finite list.

For instance if the tower stabilises, then on its fixed curve
the primes, z+1 and the integer cyclotomic payment quotients
of any fixed prefix admit W-specialisations with arbitrarily
small log denominator rates and with β(z(s)+1) at least half
the terminal payment. More generally the same holds whenever
the product of the later prime rate and the transition degree
from this fixed curve has lower limit zero, since all the
fixed polynomial degrees scale by that transition degree.

### Why exact control of denominators would suffice

Fix a one-pole prefix ending below the terminal payment rate.
There cannot be a finite point s over W at which the listed
prime and quotient values all have denominator of log radical
o(a) and β(z(s)+1)>0. Indeed take a chart of Residue9 for the
coefficients of their expansions in T−s, including z+1, and
scale x by the binary weights as above. The constant terms
are Laurent, hence continuous on the positive scaling axis,
and z(s)+1 tends to zero under this deformation.

Let the independent variable T−s vary continuously from its
actual value at scaling parameter 1. Near zero scale it by
a sufficiently large positive power of the scaling parameter
so that every nonconstant term tends to zero. Each coefficient
is a ratio of finite sums of real powers and grows at most as
a fixed power near zero, since like powers can first be collected.
At each positive singularity of any coefficient make T−s vanish
to order strictly greater than all the pole orders there. One
may multiply by a sufficiently high power of the product of
the corresponding linear factors, normalised at 1. There are
only finitely many singularities for each actual index. The
listed functions now continue through them with their polynomial
identities intact, and z tends to −1 at zero. The same real
payment argument as in Residue9 gives the contradiction.

Thus (5) approaches a forbidden specialisation in the stabilised
case. The estimates allow small positive denominator rates.
They do not give the requisite zero radical rate at any fixed
specialisation.

### A common-denominator exclusion

Here is a setting where the small loss in (5) suffices. Fix a
one-pole prefix ending below the terminal payment rate. In some
affine parameter over W write its primes, z+1 and the integer
quotients as polynomials with coefficients in W. Suppose that
the union of the finite denominator supports of these coefficients
lies, up to negligible log radical, in a fixed finite set of
positive-rate moving primes. Then the product of the later
transition degree and the later prime rate has **strictly positive
lower limit**. In particular the tower cannot stabilise.

It suffices that **one finite W point** has this property for
its listed values. Translate that point to zero and rescale
the parameter by the product of the reduced denominators of
all nonconstant coefficients. Those denominators are themselves
in W by the support closure, and after the rescaling all
nonconstant coefficients are integral.

Suppose the asserted lower limit were zero. Then (5) gives a
finite point s over W on this
fixed curve with β(z(s)+1)>0 and all the listed specialisation
denominator rates below the smallest positive rate in that
finite set. To see the point on the fixed curve, apply its
polynomial transition map to the point supplied by (5) upstairs.
If the exceptional finite set is empty no rate threshold is
needed. The old coefficient denominators and the specialised
value denominators thus intersect in negligible radical.

Take a single chart for all these coefficients, values and s,
omitting any zero entries. Let U(x) be the product of the
distinct nonunit denominator factors for the coefficients, and
V(x) the corresponding product for the specialised values,
without the denominator of s itself. No factor of U can divide
V by property 2 of Residue9 and the negligible intersection
just proved. Include in a third product R all denominator
factors of s which are not factors of U or V.
These three products are pairwise coprime in the Laurent
polynomial ring. The following path construction only requires
avoiding simultaneous zeros of two different products.

At each actual index start at x(1) and finish along the binary
scaling x(t) for sufficiently small t>0. All products are
nonzero at 1 and on a sufficiently small final interval, by
the finite sum of real powers argument. In between, use a
polygonal path in the same open orthant avoiding pairwise
intersections of the three zero loci. Coprimality persists at
the actual indices along the ultrafilter. For instance clear
coordinate powers without leaving a common coordinate factor,
and take the nonzero univariate resultants over the other
variables for each variable in which both degrees are positive.
The nonzero coefficients witnessing these resultants persist,
excluding any common factor. Thus each pairwise intersection
has codimension at least two over the complex numbers. One
intermediate point suffices. The union of the lines from either
endpoint through any such intersection is contained in a proper
algebraic subset by the dimension bound. Choose the intermediate
point in the orthant off these subsets and the three zero loci.
Each segment then meets the zero loci only finitely often.

Along this path choose T as an auxiliary real variable. Begin
at its actual value. Near any crossing of U=0 use T=s(x)
on the punctured interval. All evaluated functions then equal
their specialisations, regular there by avoidance of V=0.
The auxiliary T may diverge at the crossing, but all the
listed functions extend continuously by those specialisations.
Near crossings of V=0 or R=0 use T=0 instead, since the
original coefficients are regular there. On a sufficiently
small final interval use T=s(x) so z tends to −1 by the
binary minimum property applied to the numerator and denominator
of z(s)+1, or identically if that function vanishes. Interpolate
the auxiliary T continuously on the intervening intervals,
where all coefficients are regular. All polynomial payment
identities hold throughout by continuity of the listed
functions. The real payment argument gives the contradiction.

Consequently on a stabilised one-pole path, every finite W
point of each sufficiently long fixed prefix must have some
listed value whose denominator support cannot be covered by
finitely many positive-rate primes up to negligible radical.
The same holds for any prefix from which the degree times later prime rate has lower
limit zero.

The conic argument leaves unbounded multiplicities or vanishing
L(t). The one-pole argument leaves growing degree or arbitrarily
accurate affine approximation. Neither vanishing infimum implies
membership in W by its definition, since the translating
coefficients or powers can change with the accuracy.
