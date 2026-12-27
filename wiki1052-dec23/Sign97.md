# A strict short input bound at the eighth

Under entropy equality, if x=1/8 then w<1/16. This draft
addresses only the equality left by [Offset96](Offset96.md).

Use units of 1/16 and suppose x=2, w=1. Use the notation of
[Eighth94](Eighth94.md). Here Λ=r²/D is positive small since
both powers have the same prime base and the same height.
Small rationals have negligible numerator and denominator
heights. All coefficients below can vary along the sequence.

## The two lower cuts

The quarter drop f≥4 is long. The product of long multipliers
outside f has height exactly one by the bounds w and h−w
in Eighth94. Its entire mass precedes f in reverse order.
Write A for that prefix product. It divides Z up to small
factors. The short mass is at least f−2 by Floor75, so
f≤9/2 and d≤1. The departure G below four cannot be long
by Eighth94 or common by d≤1. Its short row has size exactly
two, since a larger jump would require preceding mass ≥1
by TwoSided76 and exceed the remaining budget of three.

Thus m₄,i₄,B₄ are small and Z has height two. The local
equations of Eighth94 give, for positive small c,n,s,t,

    I C+n=t Z=A V,        P=c+s A V.

Indeed n=T₄'/i₄, t=m₄/i₄, c=(P/R)i₄ T₄/T₄'
and s=(P/R)B₄/(t T₄'). Here R is the return below four.

Below two the input groups I,C each have height one and
exhaust the cut. Their individual payments cross it since
they have height at most one, up to negligible factors as
in Offset96. On the output side A and Z/A do the same.
To see the latter, take the physical subproduct of Z
belonging to A, which differs from A by small factors.
The remaining subproduct has height one as well.

The return and departure below two therefore each have
height one and exhaust one group on their respective sides.
Write N for the complementary input there. With positive
small m,i,B,T₀,T₁, the departure X, complementary output
Z₂ and return R₂ satisfy

    T₁ X=m T₀+B N,    m Z₂=T₁+i N,    m R₂=i X+B.

Thus all three are affine in N with positive small slopes
and intercepts. In using these formulas, a group exhausted
by one payment is a positive small multiple of that payment.

If R₂ belongs to I, then I is concentrated on a single
short ascent row. The selected payment entering this row
has height eight and the same base as R₂. As in the long
ninth power of Eighth94, composing from that row gives
r=α' I⁹+β' with positive small coefficients. Now C is
proportional to N, hence affine in I with nonzero slope.
Thus P=c+s(IC+n) is quadratic in I, and

    (α' I⁹+β')²=Λ(α P⁹+β)

is a polynomial identity by dominance of the highest nonzero
term at height one. This is impossible. The left has nine
distinct double roots over the complex numbers. At each,
P is nonzero, so the derivative on the right would force
the linear polynomial P' to vanish at all nine.

## The sign of the second correction

Hence R₂ belongs to C and N is proportional to I. Both
A and V are proportional to lower outputs in some order.
By the affine formulas and coefficient comparison in AV=IC+n,

    A=a₁(I+a),    V=v₁(I+b),    C=u(I+a+b),    u=a₁v₁,

with a,b,a₁,v₁ positive small. Let Y be the common prefix
before the first extra of size ≥4 as in Eighth94. Its
denominator product divides C up to small factors. Since
C is concentrated on R₂, either the prefix contains that
payment or all its extras are negligible. Its multipliers
are small by the split at the peak in Top64, since the
prefix precedes a substantial extra on the common ascent.
Splitting at R₂ therefore gives

    Y=y₀+y₁/C

with small coefficients, allowing y₁=0.

The long prefix argument of Eighth94 through the first
reverse drop applies unchanged: the congruence uses Λ
with small denominator, the retained denominator has
height one, and the omitted tail has height 1−f<−1.
Thus the merge extra has height zero, ht K=q=5, and
the single reverse drop exhausts A. With Bₛ=S/m_short,
write the retained long sum as

    H=d₀+P(d₁+d₂/A),     R_long/a_long=H+τ,
    E=ε/A+T'τ,            ε=T' c d₂,

where all d's are positive small and τ is positive of
height 1−f. Here the residue c is exactly the one above.
The common tail has upper height max(−4,d−q)≤−4.
Writing O_j for upper height −j, Floor75 and Quarter77 give

    T I Bₛ=Λ T'(H+τ)+O₆,      Y=Bₛ E/T'+O₄.

Consequently, for k=Λ ε/T,

    Y−k H/(I A) = Bₛ τ + Λ ε τ/(T I A) + O₄.

This is positive of height 2−f since ht Bₛ=1 and f≤9/2.

Put D₁=s d₁, D₂=s d₂, D₀=d₀+c d₁, D₃=c d₂. Then

    k H/(I A)=k/I [D₁ V+(D₀+D₂ V)/A+D₃/A²].

Expand in 1/I. The constant and first coefficients must
agree with Y because the difference has upper height −2
and any nonzero small coefficient has height zero. Thus

    y₀=k D₁ v₁,     y₁/u=k(D₁ v₁ b+D₂ v₁/a₁).

The coefficient of I⁻² in Y−k H/(I A) is therefore

    −k [(a+b)D₁ v₁ b+D₀/a₁+2b D₂ v₁/a₁].

It is strictly negative of height zero. The remainder has
upper height −3 by geometric expansion, contradicting
positivity. This excludes w=1 in these units. The smaller
values, including zero, and general finiteness remain open.
