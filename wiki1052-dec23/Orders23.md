# The final cofactor must grow at least as a square root

For the unrestricted remaining case h=2 of [Orders22](Orders22.md)
we obtain the additional necessary bound on any sequence with
b₀ tending to infinity,

    log D ≥ (1/2−o(1)) log b₀.                                       (1)

Here b₀ is the numerator of u in lowest terms, including
b₀=4J at a seed. Use the same curve as in Orders22 with h=2.
The proof of (1) uses that D is nonconstant and that u tends to
infinity, already proved there by the bounded earlier cofactor
argument (or at a seed by u integral). We spell out the constant
L convention below. All geometric hypotheses are unchanged.

Let e=deg u, n=deg D and k count distinct geometric zeros of u.
Let q count the poles of u away from the s poles of D, and j the
number of distinct zeros of f=1+u² where L also vanishes.
The poles of D are poles of u by passage to the real limit
and conjugation. Mark these s poles and all zeros of u on
the curve. Then mark the s poles and the q other poles of u.
Using λ=(log b₀)/e and y=(log a₀)/λ, the radical saving of
Orders20 and the two curve inequalities give

    k ≤ e−y/2+2−s+o(1),       q ≤ y+2−s+o(1).

In the count for the quadratic differential Ω of Orders22,
the total possible contribution at zeros of f is at most
2e−j: a shared zero of multiplicity one in f cannot be a
zero of X, and a higher multiplicity already costs at least
one relative to the degree. Hence

    n ≥ 2e−2k+j+4−2s ≥ y+j−o(1).                                   (2)

For the other direction of comparison, choose z with the
D poles at zero and infinity if s=2, or with the sole D pole
at infinity if s=1. Put δ=z d/dz or d/dz respectively, with
dual differential θ=dz/z or dz. Write

    Ω = B₀ (u²/f) θ².

The function B₀ has no poles away from D poles. This follows
from the orders of Ω at zeros of u, and from f cancelling
the possible simple poles. At a D pole of order p, B₀ has
pole order at most p−2(2−s) by Orders22 (2), allowing signed
orders.

Consider

    E = B₀ u + 2(δD)(δu).

At a zero of f of multiplicity r the expression vanishes to
order at least r if L is a unit, and at least r−1 otherwise.
Indeed in the former case the only singular term in Ω is
−dD df/f up to regular terms, and df=2u du. In either
case δu vanishes to order r−1 and B₀ vanishes to at least
this order. These give at least 2e−j zeros with multiplicity.

At a D pole where u has pole order m, the two leading terms
of E have the same sign relative to the leading coefficient
of D u in the local parameter: their factors are p²/2+pl
and 2pm respectively, with l the pole order of L. For s=1
both terms additionally gain two orders at infinity. In
particular E is not zero. Its pole order at such a point is
at most p+m−2(2−s), and at the q other poles of u at most
one more than the pole order of u. There are no other poles.
Thus

    2e−j ≤ n+e+q−2(2−s),       n ≥ e−j−y−o(1).

Together with (2) this gives 2n≥e and hence (1), using the
height per degree for D.

If L is constant, X tends to the nonzero constant 1/L at the
D poles. The same calculation of Orders22 (2) applies with
m=0 there: the terms containing X or dX inside the bracket
have strictly higher order than −p−2, and the term dD ω has
no leading contribution. The pole and zero counts for (1) are
therefore unchanged with l=j=0.

## A logarithmic differential and cubic sparsity

In fact only **O(Z^(1/3)) triples** (t,D,u) can survive with
b₀≤Z, for the fixed preceding square step, whether or not u
is integral. This improves the O(Z) general bound in Orders20.
The key is to exclude degree-two preceding inputs on one-pole
curves. Two-pole curves are sparse separately.

Suppose first that there is a single pole, rational over ℚ,
and take it at infinity in a rational coordinate z. Thus D
and L are polynomials, with degrees n>0 and l≥0 respectively.
Write u=B/A in coprime rational polynomials, deg B=e>deg A
since u tends to infinity. Put F=A²+B², so t=LB²/F.
Use the smaller combination v of R±S of Orders20, switching
its overall sign as necessary. Then

    V=Fv

is a real polynomial. Indeed each F(R+ζS) and its conjugate
has polynomial square and no finite poles. At infinity
t has pole order l (or is a unit if l=0) and v has signed
pole order l−n/2. This follows by the same cancellation as
in Orders19 since 1+t² has signed pole order 2l and the
larger combination has pole order l+n/2. In particular n is
even. Thus deg V=2e+l−n/2. On the real line V has no zero,
since its product with the other, signed accordingly, is
F²+L²B⁴, strictly positive. Choose V positive there.

If l>0 consider the rational differential over ℂ

    η=i dv/(t v).

At any finite zero of t of order m, v is a nonzero constant
up to order 2m by the two square identities of Orders19.
Hence η is regular. At a pole of t, dv/v has at most a
simple pole and η is again regular. At infinity its order
is at least l−1. All remaining poles are at finite zeros
of v, where 1+t² vanishes and t=±i. They are simple and
their residues are plus or minus the positive multiplicity
of that zero. In particular every residue is integral.

On a rational curve this makes η=dH/H for a rational
function H: take the product of the linear factors with
the specified residue exponents. The sum of residues is
zero and the difference of the differentials is regular.
The function H is nonconstant because v is. Its degree
is half the sum of absolute residues, at most deg V/2
since every finite zero of v is a zero of V. At infinity
H is a unit and the vanishing order of η gives local
degree at least l. Thus

    l ≤ 2e−n/2,       deg V ≤ 4e−n.                                 (3)

The last inequality holds also for l=0 by (1) of Orders22,
which gives n≤2e−2 for a single pole.

### Excluding e=2

Orders20 gives e≥2 and at least two distinct zeros of u.
If e=2 then n=2 by the evenness and n≤2e−2, and deg V≤6.
At both zeros of B the two square roots R+ζS and R+bar(ζ)S
are each signs up to order at least four. Thus v is a
constant up to order at least four there, and its residue
is ±1 or one of a pair of opposite purely imaginary values,
as seen by solving the two linear equations for R and S.

If both zeros are real the constants are both 1 by the
choice of sign. If the zeros are conjugate and the constants
real, they again coincide. Either would force V to be a
constant multiple of F, since the difference vanishes to
order at least four at both points and has degree at most
six. This contradicts nonconstant v.

In the last case use a real affine change sending the two
points to i and −i, and write

    F=(a z+b)²+c(z²+1)²,      a,b real, c>0.

Here deg A≤1 was sufficient. Put w=z²+1. The polynomial

    T=z(1+w/2+3w²/8+5w³/16)

satisfies T²≡−1 modulo w⁴ and takes the values ±i at
the respective zeros. Hence V must be a nonzero constant
multiple of the remainder of TF modulo w⁴. But that
remainder has coefficient

    (a²+5b²+8c)/16

at degree seven, by multiplication and z²=w−1. It cannot
have degree at most six. This excludes e=2.

### Counting the parameters

On each one-pole curve the rational parameter has ordinary
height O(Z^(1/e)) since u has degree e. Its denominator is
bounded by the fixed polynomial D taking integer values.
Thus e≥3 gives the claimed count.

On a two-pole curve a rational parameter is represented by
a coprime pair of integers of size O(Z^(1/e)). The evaluated
homogeneous denominator of D is bounded in absolute value
by the fixed resultant of its coprime homogenised numerator
and denominator since D is integral. This denominator is a
constant times a power of an irreducible binary quadratic
form, so the pair represents one of finitely many nonzero
integers under that form. A definite form gives only finitely
many pairs. In the indefinite case write each equation after
completing the square as x²−d y²=m with d positive nonsquare
and m fixed nonzero. There are O(log(2Z)) such pairs: up to
a fixed finite number of choices per dyadic interval for
|x+y√d|, the possible sizes lie between constant multiples
of Z^(−1/e) and Z^(1/e). To see the bounded count, fix
the sign and order the values in one interval. The ratio
of two distinct ones is greater than one and at most two,
has norm one, and has coefficients in (1/m)ℤ in the basis
1,√d. Its conjugate is between one half and one, so only
finitely many such ratios occur.

Summing over the finite curve list and the bounded exceptional
points proves the cubic sparsity bound. This is a count of
candidate rational tests, not a proof that actual prime
sequences avoid those candidates.

## Refinement to O(Z^(1/4))

In fact e=3 is impossible in the one-pole case as well,
so the same count above gives O(Z^(1/4)). First l=0
is impossible. The differential η then still has integral
residues at finite points by the same calculation, whereas
its residue at infinity is i n/(2L), nonzero and purely
imaginary, contradicting the residue sum.

Suppose e=3. Here n is 2 or 4 by (1) of Orders22. All
three roots of B must be distinct. Otherwise all are real,
and V−F vanishes to order at least four times the multiplicity
at each, impossible by (3) and nonconstant v.

Put h′=deg H. Since conjugation negates η, it exchanges
the zero and pole divisors of H. Thus after scaling H
we can write

    H=(W+iT)/(W−iT),     V=M(W²+T²),

where W,T are coprime real polynomials and M is a real
polynomial. Indeed the zeros and poles of H occur with
multiplicities bounded by those of V. Take the numerator
monic and its conjugate as denominator. Then deg W=h′,
and deg T≤h′−l by the local degree at infinity. If M is
constant then j=0. At any common root of L and F the
two polynomial squares F²+L²B⁴(1−2Dζ) and its conjugate
both vanish, so V vanishes. Even if η has a pole there,
its absolute residue equals the zero order of v, strictly
less than that of V.

At each root of B, η vanishes since the contact order
of v is at least twice the zero order of t. Thus W′T−WT′
vanishes at all three points and is nonzero as a polynomial.
Consequently

    3 ≤ 2h′−l−1 ≤ deg V−l−1 = 5−n/2.

Hence deg M≤1 and is even, so M is constant. We have
j=0 and therefore n≥5−q from the zero count for E. As q≤2,
this excludes n=2 and gives q≥1 in the remaining case.

Now n=4, so 2h′=4+l and l is either 2 or 4 by (3).
In particular deg T≤1. At all three roots of B,

    V′/V = F′/F = 2A′/A,     W′T−WT′=0.

Since M is constant, these imply A′T−AT′=0 there, also
when T vanishes since then T′ vanishes as well. This
polynomial has degree at most two, so A is proportional
to T. Since q≥1, A is linear, l=2 and h′=3.

Translate the root of A to x=0. Absorbing the positive
constant M by scaling W and T, put g=W/A and w=B/A.
Then for a positive constant c and a nonzero real κ,

    v=(g²+c)/(1+w²),      g′=κ w/x.

The second identity follows since W′A−WA′ has degree
three and vanishes at the three roots of B. Write
w=px²+bx+d+r/x, with p and r nonzero. Since g′ has no
simple pole at zero, d=0. Differentiating gives

    (1+w²) x v′/(2w) = κ g − v x w′.

At each root of B the left side vanishes to order at
least two. Differentiating there and using g′=v′=0 and
v nonzero gives (x w′)′=0. Yet x(x w′)′=w+3px² is
nonzero at every such point. This excludes e=3.
