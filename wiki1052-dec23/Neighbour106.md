# A neighbourhood below 1/32

The entropy-equality draft gives, for x=1/8,

    w ≤ (1−1/5000)/32.

Use units of 1/16. By Double105 it suffices to exclude
w=(1−e)/2 with 0<e<1/5000. Write a=1−w, b=a−ℓ and
k=1−b. We track the sizes of coefficients in the two
reductions of Double105.

## Location of the lower departure

The budgets of Eighth94 and Placement100 give

    w+ℓ≤p≤p*,    p*+d≤1+a,    d₄≤2a,    f≤(9+a)/2<5.

Here p* is the long mass outside f, p its part preceding f
in reverse order, and d the common output mass. For clarity,
the short mass ≥f−2 gives the last bound and d≤1+a, so G
is short. If G exceeds two its row has preceding mass ≥w
giving the bound on d₄. Applying the positive residue bound
to the long product outside f times M gives p*+d≤1+a.
The peak split gives ht K_common=5+a−ℓ as in Absorb99
since 6−p>d. Thus the first reverse long jump has size k.

The cut below two has inputs I,C and outputs Z,m₄ up to
small factors, since d₄<2 and Z contains the long product
outside f, leaving at most 2−w<2. Thus either Y belongs
to L or ℓ≤a−v. In the first case ℓ≥1, since L has height
at most 2a<2 and crosses below two. Then d₄=0 by the
preceding mass bound w+ℓ on both legs if G exceeds two.
The reduction of D modulo Y in Last104 gives a contradiction.
Hence k≤1−v. If the first jump contains X we have k=1,
u=v=0 and ℓ=a. The same short preceding bound gives d₄=0
and the normalisation of Absorb99 applies.

Write A for the first long jump product of height k. It
does not contain X. The physical lists below eight and
four in Placement100 still exhaust the cuts, with d₈<1
and the short total ≤4−w<4. Consequently X is on the
short leg, in the long prefix before f, or outside both.
The last choice is impossible. Indeed j+p≤1 where j
precedes G in reverse short order. Reserve f, G and X
if X is on another output row, or reserve G of size at
least three if X comes from m₄. Use the no-short-part
comparison of Last104 with the full prefix of mass p.
More explicitly, U there is Z₂ divided by the full long
prefix, and m₀ divides U up to small factors. The retained
common denominator bound is B(U/m₀)(H/Q₀) as in Window102.
Its height is 1+a−p−j−t<2. The scaled errors after adding
this height have upper bounds 4−f−p, a−t−z and b−1−j,
all negative. The error from V onwards is bounded by O_{3−a} since
p+j≤1, t≤a and d≤1+a.
The long tail has height j+t+2+w−f≥2+w−(9+a)/2,
strictly greater than −3+a. Separation gives η=−C',
contradicting positivity as in Last104.

## If X is short

Here p*+d≤1−u by the output budget. Use Window102 with
its full prefix product (distinct from the first jump A)
and the correction in Factor103. We detail the bounds
needed past a=1/2. Define s=p−k, s*=p*−k, q₀=a−t.
The shared denominator height is less than two and the
four strict margins in Window102 require only b<1,
a<1, g≥1 and z≥1. The original error and the remainder
at V are O₃ since p+j≤1 and d<1. The positive long tail
has height ≥−1−a−b>−3 since f≤4+b. Thus X strictly
precedes G and n≥0 exactly as in Factor103. With g=1+h,

    s*+2j+2h−s≤b,    q₀+h≤s≤j+h,    u≤h,    v≤q₀.

The approximation preceding (1) of Window102 still has
relative error O₁. If s*−s+j+b+r−q₀<1, its clearing
is exact. Then the full-factor gap of Factor103 is at
least a−b+j+h, with exact gap a−s* when j=h=0.
Whenever this is positive the same contradiction follows
by truncation at any positive short extra. Thus either

    s*−s+j+b+r−q₀≥1

or j=h=0 and s*=a=b. In the latter case the first
inequality holds too, since p*≤1 and s*=b then give
s=q₀=r=0 and 2a>1. Hence

    j+2h≤2b−1≤e,   s≤e,   v≤e,   k≤1/2,
    p*≥2k−j≥1−2e,   d₄≤1−p*≤2e.

Here r≤q₀ and the last bound reserves X and G separately.
These are the only short placements still to check.

## If X is long

Since A and X are disjoint, p*≥k+1+u and p*≤1+a,
so u+ℓ≤e. Also d₄≤e by reserving the short preceding
mass k if G exceeds two. We can now treat both placements
at the same smaller cut.

## Affine coefficients

Use the cost convention of Interval98 with e as unit.
Write J=i H, K=B H, c=m T₀ and F=T₁ X as in Double105.
Then F=c+I K and m Z₂=T₁+I J. In both placements u≤e,
d₄≤2e and w≤k≤a. The height of J is a. Below one
the input groups I,J and the output groups A,Z₂/A,m
exhaust the cut as in Double105. All individual heights
are below one. Since I has height below 1/2, the return
is in J. The departure is in A or Z₂/A, each of height
at most a. Both path excesses are therefore at most e/2.

The complementary input below one is I times a rational
of cost at most 1, since the unused part of J has height
at most e/2. The path equations give the two outputs as
affine polynomials in I of cost at most 3 each, and the
return of cost at most 5. Indeed each path multiplier and
extra costs at most 1 and the offset costs at most 1.
The complementary output uses the defect equation, and
the departure has only a small defect denominator. Thus
J costs at most 6 and A at most 4 as affine polynomials:
each differs from the corresponding return or output by
a ratio of cost ≤1. For A on the complementary side the
remaining factors outside A have height ≤e/2, since that
side has height ≤1/2. Both slopes are nonzero by height.
The quadratic Z₂=(T₁+I J)/m costs at most 7.

Inverting A gives I=I₀+I₁ A with common cost ≤4.
The intercept is nonzero, since otherwise I=I₁ A and
T₁/A=m(Z₂/A)−I₁ J has denominator height at most 4e
but height −k. Here J and Z₂/A as actual products have
small denominators. Finally

    P=c₀+c₁ F Z₂,

where c₀ is positive small and c₁ costs at most 4 by
the local return equation: B₄ and m₄ have height d₄≤2e
and m₄ Z is proportional to X Z₂ by cut exhaustion.

## The two polynomial reductions

For X short, K=(B/i)J costs at most 9 since u,v≤e.
Hence F costs at most 10. Let A* be the long product
outside f, of height p*. It divides Z₂ up to small factors,
and Z₂/A* has cost ≤2. As in Absorb99,

    λ T₁²−γ J²=δ A*,

where γ is positive small. The quotient has small denominator
and upper height 1+e−p*≤3e. Thus λ is a polynomial in I
of cost at most 12+3+7+2=24.

For X long, F A divides the long product up to small factors.
Use the double reduction with the factors of c left visible:

    λ c²=γ K²+δ F,
    γ(I K−c)+δ I² ≡ 0    modulo A.

Indeed λ I²−γ is a multiple of F A with small denominator.
The first equality follows by reducing after multiplication
by K². The second follows by factoring out F as in Double105.
The quotient δ has small denominator and upper height
1+e+2u−(1+u)≤2e. Therefore

    γ(I₀ K−c)+δ I₀²=A V.

The denominator of V has height at most 8e: subtract the
full congruence before dividing by A and use the common
denominator of I₀,I₁ squared. Its absolute upper height
is at most a+u+4e−k≤6e by the displayed equation. Thus
V costs at most 14. Solving for K gives cost at most
14+4+1+2+8+4=33 as an affine polynomial in I. Consequently
F costs at most 34 and λ at most 66+2+34+2=104.

In either case P costs at most 45. The degrees of P and
λ are four and two, since the formulas give these upper
bounds and the heights 2 and 1+e exclude smaller degrees.
Finally D and λ are powers of the same prime, giving

    α P⁹+β=κ λ¹⁸,        cost κ≤18.

The difference polynomial costs at most 9·45+18+18·104
=2295. As 2295e<w, it must vanish identically by dominance
at I. The multiplicity contradiction of Double105 applies.
This proves the stated interval, leaving smaller inputs
and the general finiteness problem unresolved.
