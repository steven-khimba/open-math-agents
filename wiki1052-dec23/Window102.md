# A wider interval from the two intercepts

In the entropy-equality draft, if x=1/8 then w≤7/176.
More precisely, in sixteenth units any survivor with
1/2<w<1 has w+ℓ≤7/11.

Use Placement100 through its first prefix comparison, with
w=1−a, b=a−ℓ, 1/3≤b<4/11, a<1/2. Absorb99 covers b<1/3.
We give details of the extension of Intercept101 since the
lower multipliers and the unused inputs now need not be small.

## Sizes and shared denominators

Write A for the long prefix product before f, U=Z₂/A,
H=N/I, and β=A E₀/T'. Put

    s=p−(1−b),    s*=p*−(1−b),    q₀=a−t.

Then 0≤s≤s*≤3b−1, ht β=s and β has small denominator
since J in Floor75 is integral. Indeed E has height −w−ℓ
and the positive omitted tail has strictly smaller height.
Also U/m₀ and H/Q₀ have small denominators as in Placement100,
of heights 1−u−p−j and q₀−v. The short prefix before
the first marked row avoids both X,G and the common prefix
avoids Y,V. All remaining short outputs other than X,G
have mass at most b, and all common extras other than Y,V
have mass at most a, using ht V≥5+v if Y is exterior.

Set D₀=A m₀ Q₀ and η=A m₀ F₀−β S₀ Q₀. This η is nonzero
of small denominator by the parity comparison in Placement100.
Keep L*, R₊, S*, C* as in that note, with β included
in S*. Thus

    η=S*−C*+L*+R₊+O₂,      ht L*=j+t+2+w−f.

The error bound uses p+j+t≤1+a, d<1 and ht Q=5+a.
The remaining short tail R₊ has upper height p+t−2−ℓ.
The signed retained terms are

    S*=β (Q₀/H)(N/X) S₁,    C*=(m₀/U)(Z₂/Y) C₁,

with S₁ now excluding β. The respective nested denominators
divide U/m₀ and H/Q₀ up to small factors by the same physical
lists as in Placement100. This includes additional factors on
the marked rows. Replace both N/X and Z₂/Y by T₁/B, where
B is the lower path offset of height u+v. Denote the results
by S',C'. The two positive corrections are exactly

    ΔS=c₂ S'/X,    ΔC=c₄ C'/Y,
    c₂=m T₀/T₁,   c₄=i T₀/T₁.

Absent terms give zero corrections. For present terms the
relative corrections have height −1. The upper heights of
S',C' are p+t−g−ℓ and p+j−z respectively. The second is
at most zero. Both denominators divide the shared product

    B (U/m₀)(H/Q₀),    of height e=1+a−p−j−t.

After adding e, the upper heights of L*, ΔS, ΔC and R₊
are respectively

    4−f−p,   b−j−g,   a−t−z,   b−1−j,

all strictly negative. Also e<2. Hence η=S'−C' exactly.

## The forced short row and quarter size

We have ΔS=L*+ΔC+R₊+O₂. Since f≤4+b by the output
budget reserving X,G and p*, L* has height greater than
−2. This forces X strictly before G in reverse order.
Write g=1+h with h≥u. Now ht S'=n=p+t−g−ℓ=s−q₀−h
by the first retained term. The remaining short tail has
upper height n−2. Nonzero η of small denominator requires
n≥0 unless C' has height zero. In that exceptional case
p+j=z=1 forces f=4, u=v=0 and g=1 by the budget.
Substituting j=1−p gives ht L*−(n−1)=2−2p−b,
strictly positive since p≤2b and 5b<2. This contradicts
the height of ΔS.

Thus n≥0 and C' has strictly negative upper height.
The intercept identity of Intercept101 gives

    X L*=c₂ η (1+O₁),    ht η=n.

Indeed the extra term c₂ B C'/(m Y) has relative upper
height −1, and the scaled O₂ and R₊ errors satisfy the
same bound. Comparing heights and using the output budget,

    f−4=j+h−s,        s*+2j+2h−s≤b,
    j+h≤b/2,          q₀+h≤s.

Here f≥4 also gives s≤j+h.

## Recover the leading factor and reduce

As in Intercept101 write D_f=W₈ J₈ for the full initial
long multiplier product through f. The initial offset
divided by the initial extras is ρ of small denominator
and height s*−s. This follows from the term at f, which
includes all earlier multipliers. With the common prefix
of height −ℓ we have

    β B_short/A=(F₀/Q₀)(1+O₁).

Indeed t≥ℓ, so the common omitted tail has relative upper
height at most −1. The other errors are smaller. Thus

    L*=(ρ/β) m₀ A F₀ P/D_f · (1+O₁).

Let K be i₈ with Y removed if exterior, and i₈ itself
otherwise. Its height r satisfies 0≤r≤q₀−v because K
and Q₀ are disjoint parts of H up to small factors. The
identity i₈ N₈ proportional to P N Y follows by exhausting
the input cut below four, as in Interval98. Thus

    W₈=κ R P N Y/K · (1+O₁),

with κ positive small and R of small denominator and
height d₈+r. If Y is common take R=B₈. Otherwise split
B₈ at Y as in Intercept101. The terms omitting Y have
upper height d₈+r, so dividing the earlier terms by Y
gives the claimed R with relative error at most O₁.

Put D=J₈ R of height s*−s+f−4+r. The lower equations
give (X/N)/(Y/Z₂)=1+O₁. Substitution and clearing give

    c₂ η β D U = (ρ/κ) K m₀ F₀.                           (1)

Indeed the left side has height s*−s+j+b+r−q₀≤2b<1
using s*+j≤b. Both sides have small denominators and
the relative error has upper height −1.

Multiply (1) by A m and use m Z₂=T₁+i I H. Then

    η (c₂ β D T₁−(ρ/κ) K m)
      = β Q₀ [(ρ/κ) K m S₀−c₂ η D i I (H/Q₀)].           (2)

The left side has upper height

    s*+j+u+r−q₀ ≤ s*+j+h−v.

To compare with t=a−q₀, use r≤q₀−v and q₀≤s−h.
The upper height plus q₀ is at most

    s*+j+h+s ≤ 2(3b−1)+b/2 < b ≤ a,

where the strict inequality is b<4/11. Since the bracket
on the right has small denominator, both sides vanish.
Eliminating the common factors gives

    S₀/I = η i (H/Q₀)/(β T₁).

## The half cut

The right side has denominator height at most s. The
retained short interval has multiplier mass j and contains
all the short extras up to negligible factors. Since w>1/2,
one extra jump has height z'≥1/2 by the input cut below
one half. Apply the last truncation in Intercept101 to
S₀/I₀ at that jump with preceding extra mass l. The omitted
positive tail has upper height j−l−z', while the difference
of the retained prefix and S₀/I₀ has denominator height at
most l+s. This is impossible since

    j+s ≤ b/2+3b−1 < 1/2.

This proves the claimed bound. It does not settle the
smaller short inputs or general finiteness.
