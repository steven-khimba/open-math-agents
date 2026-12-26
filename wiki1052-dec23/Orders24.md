# A contact identity excludes all one-pole curves

Under the conditional hypotheses of [Orders20](Orders20.md),
for two consecutive pure squares the number of exceptional
triples with b₀≤Z is **O(log(2Z))**. In fact all remaining
unbounded families must have two conjugate poles. On these
curves u has exactly those two poles, its zeros are simple,
and no zero of 1+u² is a zero of L. The count follows from
the two-pole argument of [Orders23](Orders23.md). This still
allows an exceptional family.

## Two complementary factors

Work on a surviving rational curve over ℂ. Write s for the
number of poles of D and e,n,l for the degrees of u,D,L.
At each pole of D let p be its pole order and m the pole
order of L, taken as zero if constant. The poles coincide
for nonconstant L by Orders20. We only need that u is
neither zero nor a root of 1+u² at these points, as follows
from the real limit and conjugation in [Orders22](Orders22.md).
Write t=L u²/(1+u²). Thus t has pole order m or is a unit
if m=0. In the latter case its limiting values are positive
at the approached pole and real nonzero at its conjugate.

Let v,w be the smaller and larger combinations R±S,
respectively, so vw=1+t². At these poles their signed pole
orders are m−p/2 and m+p/2, in particular p is even. This
uses the leading cancellation in Orders22, also valid for
constant L since 1+t² is then a unit there.

As in Orders23 use

    η=i dv/(tv).

Away from the D poles its only poles are zeros of v at
t=±i, with residues ±ord(v), respectively. Indeed at any
zero of t of order r both v,w are nonzero constants modulo
order 2r. At any other pole of t they both have the full
pole order by their product and the square identities. If
L is constant the D poles have residues i p/(2t) evaluated
there. These cannot sum to zero. At both poles
the value of u belongs to the real projective line since
the conjugate pair contains a real point. It is nonzero,
so t is positive at both. Thus l>0.

Write u=B/A in coprime binary forms of degree e and L=N/K
in coprime forms of degree l. Put F=A²+B² and divide FK
and NB² by their greatest common divisor M of degree g
to get F₀,G₀. Thus t=G₀/F₀ and the common degree is
d=2e+l−g. At each D pole F₀ has order m. The forms

    V=F₀v,    U=F₀w,    VU=(F₀+iG₀)(F₀−iG₀)

are interpreted as rational sections of degree d. At the D
poles V has order p/2 and U has order −p/2. Let Z be the
form vanishing to order p/2 at those poles and nowhere else.
Then V/Z and ZU are ordinary forms, nonvanishing at those
poles. Split the two coprime factors on the right as

    F₀+iG₀=CE,      F₀−iG₀=IJ,      CI=V/Z,     EJ=ZU,

where the four factors are homogeneous.
This splitting follows by assigning multiplicities. At D
poles η has order at least m−1. By residues elsewhere,

    η=dC/C−dI/I,     i dw/(tw)=dE/E−dJ/J.

Indeed the sums of residues give deg C=deg I and deg E=deg J,
and regular differentials on the rational curve vanish.
The second identity follows also by adding and using vw.
Thus C,I have degree (d−n/2)/2, and E,J degree (d+n/2)/2.

## The Wronskian

Use the four forms X=(ZC,ZI,E,J) of common degree
a=(d+n/2)/2. They have no common zero. They satisfy

    ⟨X,dX⟩=0,    ⟨x,y⟩=x₁y₃−x₃y₁+x₂y₄−x₄y₂.

Indeed with x=ZC,y=ZI one has xy=ZF₀v, xE=ZF₀(1+it)
and yJ=ZF₀(1−it). Hence

    E dx+J dy=ZF₀[d log(xy)+it η]=d(ZF₀),

which proves the identity. The four forms are independent.
Otherwise the image lies in a three-dimensional vector
subspace. The restricted alternating form has rank two,
so the two coordinates on its quotient by the kernel have
constant ratio by the identity. This forces the span to
have dimension at most two. But ZC,ZI are independent by
nonconstant v (Orders20), and vanish together at a D pole
where E does not vanish.

The Wronskian has total zero order 4a−12, since its four
rows of derivatives of orders 0 to 3 transform with the
fourth power of the local trivialisation and sixth power
of the differential. Locally its order equals the sum of
the four distinct vanishing orders in an adapted basis
minus six, by the Vandermonde determinant.

At a zero of u of order b, t vanishes to order r≥2b.
The ratios C/I and E/J are constant modulo order r by
their logarithmic derivatives. Also ZC/E=V/(F₀+iG₀)
times C/I, so all projective ratios are constant modulo
order r. More explicitly V/(F₀+iG₀)=ZI/E. In a local
symplectic basis with first coordinate a unit normalise
the vector to (1,f,h,k) with the other entries vanishing.
Take the two transverse coordinates f,k to have distinct
orders at least r,r+1 by a constant determinant-one change.
Then h′=kf′−fk′ has order at least 2r. This gives
Wronskian order at least

    r+(r+1)+(2r+1)−6 = 4r−4 ≥ 4b,

strict if b>1 or L vanishes there.

At a D pole the pairs ZC,ZI and E,J each have quotient
constant modulo order m by the logarithmic derivatives.
Their four entries therefore admit independent combinations
of orders at least p/2,p/2+m,0,m respectively. The local
Wronskian order is at least p+2m−6. Summing gives

    4e+2l−2g+n−12 = 4a−12 ≥ 4e+n+2l−6s.

Hence s=2, g=0 and all estimates are equalities. Every zero
of u is simple and disjoint from the zeros of L. At the two
D poles m cannot equal p/2, since coincident orders would
increase the Wronskian bound. Finally the radical estimate
of Orders23 with k=e and s=2 forces y=o(1), hence q=0.
Thus u has just the two conjugate poles, as asserted.


## The mixed preceding step

The same result holds for the other preceding step of
Orders20 with t=L u²/(1−u+u²), L=3J₀. Replace F throughout
by A²−AB+B². This form is positive on the real projective
line in the same sense as A²+B², and at B=0 it equals A².
Neither the contact identity nor the degree count changes.
The radical argument at the end uses only the one-step
saving for u in Orders20, which also holds in this case.
