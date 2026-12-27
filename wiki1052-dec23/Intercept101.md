# The short input is strictly below 1/24 at the eighth

In the entropy-equality draft, x=1/8 implies w<1/24.
The two intercepts in Placement100 come from the same
path. Using their exact ratio removes the dependence on
the order of the common returns in the last comparison.

## The signed comparison

Assume equality and work in sixteenth units. Keep the
notation of Placement100. Thus

    p=p*=2/3,   t=1/3,   f=4+j,   0≤j≤1/6,   u=v=d=ℓ=0.

Write A=A₀, U=Z₂/A, H=N/I, Q₀=ν H for ν positive small.
Both U and H have small denominators and height 1/3.
Use O_s for upper absolute height −s. All identities are
along the sequence, with small rational coefficients allowed
to vary. The lower path equations are

    T₁ X=m T₀+B N,      T₁ Y=i T₀+B Z₂,
    m Y=i X+B,          m Z₂=T₁+i N.

Here m,i,B,T₀,T₁ are positive small. The intercepts of
Placement100 are c₂=m T₀/T₁ and c₄=i T₀/T₁, so

    c₂−c₄ X/Y=c₂ B/(m Y).

By the definitions of the positive corrections there,

    ΔS=c₂ S'/X,    ΔC=c₄ C'/Y,    S'−C'=η.

The short row X strictly precedes G, so R₊ has upper
height −2. Multiply (2) of Placement100 by X to get

    X L*=c₂ η+c₂ B C'/(m Y)+O₁=c₂ η+O₁.                   (1)

Here C' has upper height −1/3+j, and η is nonzero small.
In particular η is positive. This covers the case when
the common correction is present as well as when absent.

## Recover the leading factor of the long tail

Write D_f for the whole long multiplier product from the
start in forward order through the row at f, so the long
product is D_f A. Then

    (E−E₀)/T'=ρ P/(A D_f)

for positive small ρ. Indeed the initial segment has
negligible extras and its offset omits the multiplier at
f, with all earlier multipliers negligible in aggregate
since p=p*. Divide that offset by the initial extras.

Let β=ε/T' as in Placement100, so E₀/T'=β/A. The full
short sum B_short satisfies

    β B_short/A=F₀/Q₀+O_{4/3}.

Indeed the omitted common tail has upper height −t−1 or
smaller, the long-tail error has height 2−f≤−2 and the
original comparison error is smaller still. The common
prefix has height zero since the merge extra is negligible.
Thus the definition of L* gives

    L*=(ρ/β) m₀ A F₀ P/D_f · (1+O_{4/3}).                 (2)

Let W₈ be the departure below eight of height 4+d₈ and
write D_f=W₈ J. Then J has height j−d₈ and is integral.
We claim that for a positive small κ and positive R of
height d₈ with small denominator,

    W₈=κ R P N Y · (1+O₁).                                (3)

Use T₈' W₈=m₈ T₈+B₈ N₈ from Layers64. The inputs below
eight are exhausted by the leg and common extras. The
common prefix Q₀ exhausts H, so apart from it and the
return V only Y can have positive mass on the common path.

* If Y is common, N₈ is proportional to P I Q₀ Y by a
  positive small rational, even if Y and V share a row.
  Here i₈ is small, so take R=B₈ of height d₈.
* Otherwise Y belongs to i₈ and exhausts it up to small
  factors, and N₈ is proportional to P I Q₀. Split the
  exterior offset at the row taking Y. Terms strictly
  before that row give Y R for a positive integer R.
  The remaining terms have upper height d₈ since they omit
  Y, and all other extras are negligible. As B₈ has height
  1+d₈, R has height d₈ and the relative error is O₁.

The additive term m₈ T₈ has relative height −4 in both
cases. This proves (3).

## A reduction by the whole common prefix

Put D=J R of height j. We have X/N=B/T₁+O₁ and
Y/Z₂=B/T₁+O₁, with Z₂=A U. Substituting (2) and (3)
into (1) therefore gives

    c₂ η=(ρ/(β κ)) m₀ F₀/(D U)+O₁.

Clearing D U adds j+1/3≤1/2, and all remaining denominators
are small. Separation gives, for positive small k,

    m₀ F₀=k D U.                                          (4)

Recall the exact signed numerator

    η=A m₀ F₀−β S₀ Q₀.

By (4), Q₀=ν H and the complementary output equation,

    η−k D T₁/m = H (k D i I/m−β ν S₀).                    (5)

The bracket has small denominator. The left side has upper
height j≤1/6, strictly below ht H=1/3. Both sides must
therefore vanish. The first equality forces j=0, and the
second makes S₀/I a positive small rational.

## Why the short offset cannot have this value

The retained short interval is the terminal segment after
the X row in forward order. It has negligible multipliers
since j=0. Its extra product I₀ differs from I by a positive
small factor because X is on the descent. Thus S₀/I₀ is a
positive small rational. In forward order it equals

    Σ_h (product of multipliers strictly before h)
          / (product of extras through h),

using only rows of this interval. There is a positive extra
jump since the total is 2/3 and vanishing jumps have
negligible aggregate. Choose any such jump of size z>0,
with preceding mass l. The sum strictly before its row
has denominator height at most l. The positive remaining
tail has height −l−z, by the first omitted term, negligible
total multiplier height and subexponential term count.
The difference of the small rational and that prefix cannot
be nonzero with such a small absolute value. This contradiction
excludes equality. Smaller short inputs and general finiteness
remain open.
