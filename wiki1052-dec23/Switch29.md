# A restart at three after a split binary seed

Assume the seed actually splits in [Switch28](Switch28.md).
Let A be the monic persistent half of degree D, a power of
two at least four. Suppose it gives the visible prime

    p=A(2^m)/C,       C a positive integer,       p≠2,3,

where m is odd and C has negligible log height compared with m,
as do the coefficients. In applications to a limiting family
the degrees are fixed. Write P(X)=X²−X+1.

**Even restart.** For any fixed power of two H≥2, consider

    B(X)=A(X)^H+C^H.

Every rational irreducible factor has degree at least HD/2.
There is one such factor persistent on **all subdivisions
supported on two and three**. Its rate before subdivision is
at least H/2 times that of p. Thus the loss from the first split
does not repeat as an arbitrary further loss of degree here.

The same persistence holds on all allowed subdivisions if
the selected factor has a positive power of two as its number
of dyadic unit roots, or if the odd part of its constant term
is not a perfect l-th power for any prime l≥5. More generally
there is a joint test below. These extra conditions are not
known to hold automatically.

**Mixed restart.** For the numerator

    B₊(X)=A(X)²−CA(X)+C²

at least one factor has degree ≥D, and all have degree divisible
by D/2. If C is odd, every factor persists for all odd
subdivision indices under the offset condition of Runs27.
If also D≥8 and A(0),C are not both −1 modulo four,
at least one factor of degree ≥D/2 persists on **all** allowed
subdivisions. The last two assertions need not select the
factor of degree ≥D.

## A rescaled reduction common to both restarts

All roots α of A are algebraic integers by the monic inverse
equations of Switch28. Put λ=√−3. At three,

    Z_α=(2α−1)/λ,          Z_α²=1−4J U,

where U is the uniformiser just before the seed inversion,
and J is the seed cofactor. Thus Z_α reduces to 1 or −1.
Each occurs D/2 times. Indeed the multiset of roots is
stable under local inertia, which contains an automorphism
negating λ and acting trivially on residues, since the
quadratic extension by λ is totally ramified. Consequently

    (2/λ)^D A((1+λ Z)/2) ≡ (Z²−1)^(D/2)

over the residue field. At X=2^m the corresponding Z reduces
to zero since m is odd. Hence ν₃(C)=D/2. The prime p divides
the original mixed mark P(q) at a prime q≡1 modulo three
after ignoring the cleared denominators. More explicitly
the cleared numerator there equals A(X)A(1−X), and its
denominators have negligible log height while p is visible.
Thus p≡1 modulo three by order six. Dividing by the actual
constant at Z=0 in the residue field now gives

    A((1+λ Z)/2)/C ≡ (1−Z²)^(D/2).                                (1)

These reductions are coefficientwise. The leading coefficient
is a unit, so equations with a root of unity on the right
have integral Z at every place above three.

## A pure endpoint

For a root β of B take Z=(2β−1)/λ. Its value A(β)/C is a
primitive 2H-th root. By (1) the residue

    θ = 1−Z² = 1+(2β−1)²/3    in the residue field

has order HD. In particular Z is a unit. The order of three
modulo HD is HD/4, using ν₂(3^f−1)=2+ν₂(f) for even f and
HD≥8. Thus the residue degree of the completion of ℚ(β)
is a multiple of HD/4. The element 2β−1 has absolute 3-order
1/2, so the index is even. Each local degree is therefore
a multiple of HD/2. Adding over places shows the global degree
is HD/2 or HD. Both the ramification index and residue degree
are powers of two at every place over three.

In both restart problems Z is a unit, so β+1 has order 1/2.
For any offset b the quotient β/2^b differs from one of the
signs by an element of order 1/2, since 2^b≡±1 modulo three.
A cube in a field of ramification index prime to three cannot
have this property by the binomial calculation of Switch28.

For the dyadic test note ν₂(A(0))=ν₂(C), since p is odd and
m>ν₂(C). Here A(0)≠0 by irreducibility. Hence

    ν₂(B(0))=H ν₂(C)+1.

Choose a monic irreducible factor F with ν₂(F(0)) odd.
For a root β of F the rational norm of β/2^b has odd dyadic
valuation for any integer b, as deg F is even. This excludes
squares and negative four times fourth powers. The cube obstruction above proves
the even restart on the indicated subdivisions.

## The additional odd-prime test

Write u(F) for the number of roots of F which are units at
two, counted in a fixed algebraic closure of ℚ₂. It is the
degree minus the multiplicity of zero in the reduction modulo
two. If l≥5 is a subdivision prime then l∤b by the offset
hypothesis. Were β/2^b an l-th power, each dyadic place where
β is a unit would have index divisible by l. Consequently

    l | u(F),        l | ν_s(F(0)) for every odd prime s,
    l | ν₂(F(0))−b deg F.                                         (2)

The last two conditions use the rational norm. Thus excluding
simultaneous divisibility gives the stated sufficient tests by
the binomial criterion. One can also test the local sums of
valuations separately on each dyadic irreducible factor. If
u(F)=0 the first condition by itself gives no restriction.

## A mixed endpoint

Now A(β)/C=ζ is a primitive sixth root, reducing to −1 at
three. The residue θ defined above has order D. For D≥8 the
local degree is a multiple of D/2 by the same calculation as
for B. More precisely over ℚ₃(ζ) the roots of θ^(D/2)=−1
have two Frobenius orbits of size D/4. The product of 1−θ
over all these roots is two, a nonsquare in 𝔽₃. Hence on
one orbit 1−θ is nonsquare in the field of θ. Such roots
occur by simple lifting in (1). For these roots Z enlarges
the residue degree by another factor two, giving local degree
at least D over ℚ₃. In this calculation λ is already in
ℚ₃(β) since ζ=A(β)/C. The reduction in (1) minus the
target has only simple roots, as neither Z nor 1−Z² vanishes.
Thus all these local extensions over ℚ₃(ζ) are unramified
and the cube test applies to every root. For D=4 the order
of three modulo four is two, so all local degrees are already
at least four and divisible by four, again with index two.

If C is odd then B₊ has odd constant term. All roots are
dyadic units. Every factor degree is a multiple of D/2
at most 2D and thus has no prime divisor ≥5. Apply (2)
and the cube test for odd subdivision indices.

Finally suppose D≥8 and work over K=ℚ(ζ). Each factor of
A(X)−Cζ over K has even degree since the corresponding
rational degree is divisible by D/2 and each root recovers ζ.
The product of the relative norms up to sign is A(0)−Cζ.
At two this is a unit with residue ζ² when C is odd.
A square unit with that residue must agree with ζ² modulo
four, since its square root reduces to ζ and the extension
is unramified. As ζ²=ζ−1 this requires A(0) and C both
−1 modulo four. If this fails, one factor has nonsquare
relative norm. Division by 2^b does not affect that square
test since the relative degree is even. A negative four
times a fourth power also has square relative norm in even
degree. This proves the final persistence claim.

The rescaled reduction does not prove that the original seed
split is impossible. The odd-prime condition (2) for the
pure restart, the unrestricted mixed restart, and general
iteration through subsequent factors remain open.
