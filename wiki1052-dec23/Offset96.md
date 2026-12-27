# The lower path offset cuts the short input down to 1/16

Under entropy equality, if x=1/8 then w≤1/16. The case
w=1/16 is not excluded by this argument.

Use units of 1/16 and assume x=2, w>1. By Eighth94 and
Cubic95 we have 1<w<4/3 and the quarter drop f≥4 is long.
Put a=w−1, so 0<a<1/3. Here a is a height, not a product.
Keep the notation of Eighth94, in particular

    δ A=Λ C+γ I,       I C=−n+A V,

with positive small δ,γ,n. The heights of A,I are 1+a,
those of C,V are 1−a and that of Λ=r²/D is 2a.
The long multiplier product A is the reverse prefix before
f. It divides Z up to small factors, and C=N₄/I has small
denominator. All congruences below allow multiples of the
modulus with small denominator.

## A bound on the short prefix

As in Cubic95, the positive rational

    W=Y C V−k₀ U L

has small denominator. Its height is 4−3w=1−3a by
Λ W=δ n Y+θ L in Eighth94. Both U and V are multiples
of Z/A with small denominators by the two lower path
expressions in Cubic95. Since Y C has small denominator,
W/(Z/A) has small denominator. Thus ht(Z/A)≤1−3a and
the departure G below 4 has height at least 2w.

This departure is outside the long leg by Eighth94.
It cannot be common because d≤2<2w. Let g≥2w denote
the short multiplier jump containing G and j the preceding
reverse mass. The long output already uses at least 4+w.
Consequently

    j ≤ 4−3w = 1−3a.                                      (1)

## The path below two

Use the simultaneous cut below 2. Each of A and I has
mass strictly between one and two. Each therefore contains
a physical payment ≥1 by the cut below one. These groups
cross below two up to negligible factors. No disjoint
payment of size ≥1 on the respective side can coexist with
either group. Hence the departure X belongs to A and the
return R₂ belongs to I. Write

    A=H X,       I=J R₂,       N₂=ν J C,

where N₂ is the complementary input and ν is positive
small. Indeed the crossing inputs labelled by I and by
the remaining part C of N₄ have total two, all with
individual heights below two. They exhaust the lower cut.
The vanishing input estimates are those of Distance66.

Let ht X=1+u and ht R₂=1+v. Thus 0≤u,v≤a. Write the
local path equations of Layers64 as

    m R₂=i X+B,         T₁ X=m T₀+B ν J C,

where ht m=u, ht i=v and ht B=u+v. Both defects are
positive small. Substituting into the first equation of
this note, with L₀=δ m H−γ J i, gives

    L₀ X=Λ m C+γ J B,
    L₀ m T₀−γ J B T₁ = C (Λ m T₁−L₀ B ν J).

The left side has upper height a+u≤2a<1−a. The bracket
has small denominator. Thus both sides vanish exactly,
and elimination yields

    Λ m² T₀ = γ ν J² B².                                  (2)

The gcd of m with J is small since J divides N₂ up to
small factors and the path defect is m times the complementary
output minus i N₂. Also gcd(m,B) is small by m R₂=i X+B:
the factors of m on bases in i or X are internal payments
and divide the small defect. Equation (2) forces m small.
The product J divides I, supported on bases distinct from
the merge prime. Since Λ is a pure power of that prime,
(2) now forces J small as well. In particular

    u=0,    v=a,    ht B=a,

and the part of B away from the merge prime is small.
The whole short input I is concentrated on the row receiving
R₂, up to negligible factors.

## A second reduction of the offset

Write S/m_short for the full short sum and S₀/m₀ for
its reverse prefix before g. Thus ht m₀=j. The prefix
contains the single substantial input row, since g lies on
the descent and the row is on the ascent. By composition

    S₀=I H₀+β m₀,

where H₀ has small denominator and upper height j, and β
is positive small. Indeed all terms strictly before the
input row in forward order contain the full I up to small
factors. From the input row onwards the preceding multiplier
product is m₀ up to small factors and the following extras
are negligible. Each group uses a common small denominator.

Let β₀=ε/T' as in Cubic95. The expression

    η=m₀ A C Y−β₀ C S₀

has small denominator and upper height j. To see the size
bound, use the comparison there before specialising to
equality. The error in Y−β₀ S₀/(m₀ A) has upper height
at most −2. The long tail contributes 2−f≤−2, the short
tail contributes −j−g≤−2w, the common tail is bounded by
max(−4,w−4)<−2 and the original error by w−6.
Multiplication by m₀ A C adds j+2.

Reduce η modulo X. The first term disappears because X
divides A and C Y has small denominator. Using I C≡−n,

    η ≡ β₀ n H₀−β₀ β C m₀    modulo X.

The local departure equation now gives

    B ν J (η−β₀ n H₀) ≡ β₀ β m₀ m T₀    modulo X.          (3)

The absolute upper heights of both sides are at most
a+j≤1−2a<1 by (1), whereas X has height one. Thus (3)
holds exactly. All factors on the right except m₀ are
nonzero small, while J and the bracket on the left have
small denominators. Consequently B divides m₀ up to small
factors. This is impossible: B has positive height a on
the merge prime, whereas the merge-prime part of the short
multiplier product is negligible by internality in Top64.

This contradiction proves the claim. At w=1 in these
units, the strict bound a+j<1 and the positive merge-prime
height of B are both lost. The argument leaves that endpoint,
smaller short inputs and general finiteness open.
