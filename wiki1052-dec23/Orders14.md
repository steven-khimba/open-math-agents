# A pure step after a mixed prime factor

Use F=F_i of [Tower12](Tower12.md), including either starting
polynomial, at any fixed depth with all preceding pure steps of
exponents at least four. Let d=deg F. Suppose a mixed child of
q_i=F(2^w) has already been obtained,

    q = Φ_{2hp}(q_i)/J,        log J=o(a),

where p is an odd prime, h a power of two and J a positive odd
integer. Examples arise from [Orders13](Orders13.md). Let H≥2
be the exact 2-part of the exponent of q and write

    S=2^ν₂(p−1),       S'=2^ν₂(p+1).

Assume 2H>max(S,S'). Under the conditional tight hypotheses of
Tower12 there is a prime dividing q^H+1 of rate at least

    H h S b_i.                                                       (1)

For p−1 a power of two, this is the full rate H b_q. More
generally the prime in (1) takes at least S/(p−1) of that rate.
There is no abc exception in this new algebraic step. Reduction
at p forces two different dyadic valuations in a single factor.
Their difference excludes every odd power substitution, even if
the binary exponent has many fixed prime divisors.

## A distinguished factor

Let ζ be primitive of order 2H, K=ℚ(ζ), and write

    P(T)=Φ_{2p}(T),         Φ_{2hp}(X)=P(X^h).

For the application ν_p(J)≤1. Indeed a p-divisor of P(q_i^h)
requires q_i^h≡−1 modulo p, and P(−1+X) has constant term p,
all other coefficients below degree p−1 divisible by p and
leading coefficient one. This gives exact order one.

Every irreducible factor of P(T)−Jζ over K has degree divisible
by S. Localise at a prime over p. The residue degree is
f=ord_{2H}(p), a power of two greater than one. The valuation
of p^f−1 at two is exactly log₂(2H), by successive squaring
starting with ν₂(p²−1)=ν₂(p−1)+ν₂(p+1) and the threshold
on 2H. The reduction of ζ retains its order, so Jζ is a
nonsquare in the residue field when p does not divide J:
the 2-part of any scalar from the prime field has order at
most S<2H. Modulo p the equation is

    (T+1)^(p−1) = Jζ.

Each residue root requires an extension of degree divisible
by S, by comparing the 2-part of its multiplicative order
with that of p^f−1 and using successive squaring. Thus the
local factors, hence the global ones, have degrees divisible
by S. If p divides J, shift T by −1. The constant p−Jζ has
order one since the reduction of ζ is not in the prime field.
The shifted polynomial is Eisenstein, giving the same claim.

At two precisely g=S−1 roots counted with multiplicity reduce
to 1. Indeed

    P(T)−1 = T(T^(p−1)−1)/(T+1)

and Jζ reduces to 1. All other residue classes of roots have
multiplicity S, except zero which is simple. At 1 the constant
P(1)−Jζ has valuation 1/H, with ν₂(2)=1, and all coefficients
of positive degrees below g in the shifted polynomial have
valuation at least one. Thus each root T in this cluster has

    ν₂(T−1)=1/(Hg).

Moreover its local degree over K at two is exactly g by
ramification and the cluster size. Here and below the cluster
degree bound follows by Hensel factorisation over an unramified
extension splitting the residue roots. For this cluster no such
extension is needed.

Choose an irreducible factor over K containing one of these
roots and let n be its degree. Then n≥S>g, so a conjugate T'
necessarily reduces to something other than 1. Its local
ramification index at two is a power of two. At zero this
follows by simplicity. At any other such residue root lift the
residue to a root of unity ρ of odd order dividing p−1. Then
P(ρ)=1. The constant again has valuation 1/H and the lower
positive degrees below S have valuation at least one since
ρ belongs to an unramified field. Thus the local extension
over the unramified enlargement of K has degree S by the
same valuation and cluster argument.

In fact the chosen factor must include the root reducing to
zero. Over the unramified enlargement each of the clusters of
size S is irreducible by the preceding calculation. Thus the
degree of the factor is g plus a multiple of S and possibly
one for the zero root. Since S divides n, that last root is
required.

## Inverting the tower

Take F(α)^h=T in the cluster at 1. The first inverse gives
ν₂(F(α)−1)=1/(Hgh) by the binomial expansion (or directly
when h=1). Each preceding pure inverse with exponent M
changes a positive order t<1 to (1+t)/M. The final linear
inverse preserves t, and the split inverse changes it to
(t−1)/2. Consequently for an integer u fixed by the tower,

    ν₂(α) = (u+1/(Hgh))/d.                                          (2)

The fraction has reduced denominator Hghd since d is a power
of two. The local ramification over K(T) thus forces degree
at least hd, the entire degree available. In particular
[ℚ(α):ℚ]=H n h d since α recovers T and ζ, and at this
place the absolute ramification index is exactly Hghd.

Now take a conjugate α' over T'. The order of F(α')−1 is zero
since T' does not reduce to 1. The same inverse computation
starts at zero instead, giving

    ν₂(α') = u/d.                                                    (3)

Here the first preceding pure inverse uses ν₂(W^M−1)=1
and the split formula also works at t=0. The ramification
index at this second place remains a power of two: all the
remaining inversions can be performed by a sequence of
quadratic adjunctions, starting with the local field of T'.

For every integer b, α/2^b cannot be a square by the odd
integral valuation at (2). The field contains a square root
of −1, removing the negative-four exception as well. If it
were an l-th power for an odd prime l, (3) would give
l | u−bd, whereas (2) gives l | Hgh(u−bd)+1. This is
impossible. The binomial criterion now gives irreducibility
after every subdivision: for the minimal polynomial R of α,
R(2^b X^N) is irreducible for all N≥1. Indeed a root recovers
α and has degree N over its field.

## Passage to the graph

The rational polynomial

    (P(F(X)^h)/J)^H+1

has the factor R of degree Hnhd. Its coefficients, after
making R monic, have log heights o(a) by the fixed degree
factor bound (clear denominators and bound the roots by the
coefficient height). Along the ultrafilter the degree can
be fixed and arbitrary choices of this factor made pointwise.
Its constant is nonzero by positivity on the nonnegative axis.
The marked binary line and tightness in Tower12 now give a
visible prime dividing the value of R at 2^w, after clearing
small denominators. That prime divides q^H+1, and belongs to
the initial field by [Mixed9](Mixed9.md). As in Tower12 the
prime and the residual cofactor split R on a common subdivision
if both have positive rate, contradicting the preceding
irreducibility by rational specialisation. Thus its rate is
Hnhd lim(w/a), proving (1).

This is a continuation through one mixed step. It does not
show persistent growth through an arbitrary sequence of mixed
and pure steps, or rule out small H.

## Restarting a pure chain after p=3,5 or any Fermat prime

In fact for p−1 a power of two one can continue through
**arbitrarily many subsequent pure steps** until the same
kind of bounded stopping test as in Tower12. Start at the
mixed child above with polynomial

    G₀(X) = P(F(X)^h)/J.

For subsequent primes write H_j for their exact exponent
2-parts starting with H₀ at the mixed child. Stop if

* H_j < max(4,p−1), or
* the current reduced constant A/B=G_j(0) passes the finite
  exceptional test of Tower12, namely 1<A<B and
  A^H_j+B^H_j=2Z^l for some odd prime l.

Otherwise the full rate H_j times the current base rate is
forced onto a single prime, with next polynomial

    G_{j+1}(X)=(G_j(X)^H_j+1)/(2D_{j+1})

for a positive odd integer D_{j+1} of negligible log size.
The first mixed-to-pure step never needs the second test,
by (1). All constants are positive odd ratios at most one
since P(x)=(x^p+1)/(x+1)≤1 for 0<x≤1. Thus the new chain
must stop after finitely many steps by the radical cap.
For p=3 or 5 the threshold test is just H_j≤2. In particular
a large prime with 2-part at most two and a mixed factor
need not be the last such prime on the path when its child
has large 2-part.

### Global degree at the mixed inversion

Test G_j(X)^H_j+1 before a subdivision. Put H=H_j, ζ and K
as above. Write G_j=U∘G₀ with U the composition of the j
new pure maps and L=deg U. For a root W of U(W)=ζ we have

    [K(W):K]=L,     ν₂(W−1)=r/(HL),    r odd,   0<r<HL.

Indeed successive pure inversions starting at 1/H give this
by the same valuation calculation as Tower12. In particular
E=K(W) is totally ramified at two over K. We claim

    P(T)−JW is irreducible over E.                                  (4)

Every D_k used in U is a p-unit: each pure exponent is a
multiple of p−1, so a pure output is 1 or 2 modulo p before
removing the factor two. Thus U has coefficients integral
at p and leading coefficient a p-unit. The element W is
integral at p. The reduction of W cannot be in the prime
field at any prime over p because ζ=U(W) is not in it.

If p|J, choose an unramified prime of E over p for the
Eisenstein argument. In fact all these primes are unramified.
The derivative of U modulo p is a unit at each root of
U(X)−ζ: any vanishing factor of the derivative would put
one intermediate value at zero and the remaining composition
would carry it into the prime field. Thus the defining
polynomial is separable on reduction and the claim follows
by unramified lifting. As before p−JW has valuation one,
so (4) follows by shifting T by −1.

If p does not divide J, it suffices to find a prime of E
where JW has nonsquare residue. Indeed the reduced equation
(T+1)^(p−1)=JW is then irreducible: the residue field contains
μ₄ and p−1 is a power of two. It suffices in turn that the
norm of JW to K be nonsquare modulo one prime of K over p,
by the finite field norm formula at the unramified primes.
This norm is a rational p-unit times C−ζ, with C=U(0)
integral at p, by the defining polynomial. The rational
multiplier is a square in the residue field, of even degree
f over the prime field.

For p≥5 we have f=2H/(p−1). As the prime of K varies, the
reduction of ζ ranges up to Frobenius over all primitive
2H-th roots. The norm of C−ζ down to the prime field is
C^f−ζ^f: the conjugates of ζ form its full coset by μ_f,
by their number and their common f-th power. Now ζ^f runs
through the generators of the prime field's multiplicative
group, precisely its nonsquares. For x among these nonsquares,
C^f−x must be nonsquare for some x. Otherwise, when C≠0
modulo p, the nonzero square C^f cannot be one of the x, and
the translates C^f−x exhaust the nonzero squares. Summing
is impossible as both squares and nonsquares sum to zero.
When C vanishes use that −1 is a square. This proves (4)
since a finite field element is nonsquare exactly when its
norm to the prime field is nonsquare.

For p=3 first norm to the field of nine elements. The result
is C^(f/2)−z where z ranges through the primitive eighth
roots, by the same coset argument. These have norm −1 and
traces ±1 to the prime field (both signs occur by negation).
For c=C^(f/2) the final norm c²−c Tr(z)−1 can always be made
−1, by choosing the sign when c=±1. Again this proves (4).

### Returning through the earlier tower

At two precisely g=S−1 roots of (4) reduce to 1, and each
satisfies ν₂(T−1)=r/(HLg), since ν₂(1−JW)=r/(HL)<1.
Although the numerator may now share odd factors with g,
at least one such root has odd local degree over E because
the cluster has odd size. Choose that root. Its local
ramification index therefore has 2-part exactly HL in
absolute terms. Inverting F(α)^h=T now gives

    ν₂(α) = (u+r/(HLgh))/d

with u as in (2). The reduced denominator has 2-part HLhd.
Thus the local extension over E(T) requires degree at least hd
and has degree exactly hd. This proves full global degree,
since α recovers T,W and ζ. Its integral valuation after
division by 2^b remains odd at this place, excluding squares.

For odd subdivision powers apply the norm of α/2^b to K.
Full degree makes it a nonzero rational multiple of A−Bζ
by G_j(X)−ζ. The argument of
[Tower12](Tower12.md#taking-a-norm-before-testing-for-powers)
now applies without change: A=B=1 and A=1<B are impossible
for a power, and 1<A<B gives the finite exceptional test.
This proves irreducibility on all subdivisions while the
tests fail. The same marked-line argument as for (1) gives
the stated prime and polynomial at the next step.

This extension still does not handle arbitrary successive
mixed factors or force a contradiction when the stopping
exponent has tiny odd part.

## Finite controls

All 120 rational polynomials in the following sample were
irreducible by exact SymPy factor tests. Use (p,H) among
(3,4),(5,4),(7,8),(11,4),(13,4), h=1 or 2, J=1 or p,
F among X+1, (X+1)/3, (2X²−2X+1)/3, ((X+1)⁴+1)/2.
Substitute 2^b X^N for X in P(F^h)^H+J^H with (N,b) among
(1,0),(2,1),(3,2), keeping degree at most 96.

For the resumed tower the eight polynomials
(P(X+1)^4+J^4)^4+(2D₁J^4)^4 with p=3 or 5, J=1 or p,
D₁=1 or 7 were irreducible as well. The nonsquare norm
choices worked for all 1,410 tests using p=3,5,17,257,
H=max(4,p−1) times each of 1,2,4,8,16 and every C modulo p.
These checks do not verify the geometric inputs.
