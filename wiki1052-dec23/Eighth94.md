# The first endpoint after Return93

Under entropy equality, if x=1/8 then w≤1/12. If also
0<w<1/12 the quarter drop must be long. For any positive
w at this endpoint the exterior return at the cut below
1/4 supplies all of P up to negligible factors, and the
departure at that cut is outside the long leg.

## The ninth power

Use units of 1/16, so x=2. Assume 0<w<2 by Lift70.
The input cut below 2 forces a physical payment R of size
2 in P, since otherwise P and I together would exceed two.
This payment exhausts P and is the return below 4: a
disjoint return of size ≥2 would leave no room for I.
All but negligible long input therefore belongs to one row.
The selected payment entering it has height 16 and shares
its prime, so is proportional to R⁸ by a positive small
rational. Composing from there as in Zero79 gives

    D=F(P),       F(X)=α X⁹+β,

with positive small rational coefficients. Indeed the
multipliers from this ascent row onwards are small and
the offset omits its only substantial extra.

Write G,Z for departure and complementary output below 4,
and N₄=I C for the complementary input. C has height 2−w
and small denominator. Use the local equations

    m₄ R=i₄ G+B₄,       T₄' R=i₄ T₄+B₄ Z,
    T₄' G=m₄ T₄+B₄ N₄,   T₄'=m₄ Z−i₄ N₄.

Here i₄ is small. Put h=max(2,2w), and write D/r²=l/k
in lowest terms. Then l,k have heights h−2w,h−2.
The two-leg relation T' r=I T+M a S gives

    k T'² F(P) ≡ l I² T²    modulo a.                       (1)

Suppose A divides the long multiplier a up to small factors
and P≡c, I C≡−n modulo A for positive small c,n. We use
congruences allowing small denominators. Multiply (1) by C.
The positive sum

    k T'² F(c) C + l n I T²

is divisible by A up to small factors, so ht A≤h−w<2.
This applies to any part of a dividing Z by the two local
equations for T₄'. It also applies to G if G is long of
height exactly two: then m₄ and B₄ are small, and the first
and third equations supply the required residues. Thus that
placement of G is impossible.

## Excluding a larger long departure

Both legs have positive mass, at least w and min(w,2−w)
respectively by TwoSided76 since d≤h<4<q=6−w. The output
cut below 4 forces a jump f≥4 on a leg. It contains the
departure below 8: the selected outputs all have individual
heights below 8 and exhaust that cut, and a second distinct
jump ≥4 is impossible here. For the latter observation,
two such jumps would have to be on different legs and use
all eight units, violating the positive preceding masses
from TwoSided76. The payment G crosses below 4 and is
distinct from the departure below 8.

Suppose G is long of size 2+d₄>2. Its row has multiplier
height g≥2+d₄. If f is long as well, the long total is
at least 6+d₄+w. Indeed the first of the two rows in
reverse order has preceding mass ≥w, and if they coincide
their payments already sum to ≥6+d₄. When w≥1 the short
total is ≥2−w. When w≤1 the short total is ≥f−2≥2 by
Floor75, comparing the prefix before f with the full short
leg (equality would require zero preceding mass). Both
alternatives exceed the budget.

Thus f is short. Write j for its preceding mass and p for
the mass preceding g. We have p≥w and j≥min(w,2−w).
For w≥1 this already gives f+g+p+j>8. For w<1, (1) of
Floor75 gives the positive integer

    N=T' m₀ R_long−T I λ a S₀

of height b+2−f, using the short prefix before f and
λ=D/r², now integral. This is the same tail calculation
as in Complement88, with j+f≤8−b<8. Here b=ht a.
As there, N≡T' m₀ P ρ modulo G with ρ of upper height
b−p−g and small denominator. Multiply by m₄ and substitute
the first local relation to get

    m₄ N ≡ T' m₀ (P/R) B₄ ρ    modulo G.

The two upper heights are b+2−f+d₄ and j+d₄+b−p−g.
Both are below 2+d₄ by b+j≤4 and p,j>0. Thus equality
holds. But gcd(m₀,N) is small by Top64 and Floor75 as
in Divisor91. Also gcd(m₀,m₄) is small: m₀ crosses below
4 outside G since j<2, and substantial payments in m₄
fill targets already unable to receive another substantial
payment from m₀. The same second-payment estimate as in
Top64 applies to the two disjoint source lists. Equality
would force j=0, impossible.

## The long multipliers below four

If f is short, every substantial long multiplier payment
crosses below 4 and belongs to Z. Thus b≤h−w. Floor75
gives b≥f−h, so w≤1 is impossible, and for w>1 we get
b=w and 3w≥4. If f is long the product A of all long
multipliers outside that row likewise divides Z up to
small factors, since the total outside f is at most four
and the short mass is positive. Its height lies between
w and h−w. In particular for w>1 it equals w and all
that mass precedes f in reverse order.

## An upper bound when w>1

In both placements let A denote the full long multiplier
if f is short, or the long reverse prefix before f otherwise.
It has height w and divides Z up to small factors. Put
Λ=r²/D, an integer of height 2w−2. From (1) and the
local residues we have, exactly as in Eliminate81,

    δ A=Λ C+γ I,       P=c+A U,       I C=−n+A V,

with positive small δ,γ,c,n. The rationals U,V are positive
of height 2−w and have small denominators.

We give the error details for adapting Merge80 and Eliminate81.
Write B=S/m, E=J+T' R_long/a in the notation of Floor75.
Its height is −w−ℓ, where ℓ is the merge extra height:
the common series gives ht K=q−ℓ when q−ℓ>d. More directly,
the retained expression E₀ on the long prefix A has even
reduced denominator by parity and absolute height at least
−w. Its omitted tail is absent or has height 2−w−f<−w.
Thus E has height at least −w. Formula (4) of Floor75
and ht K≤max(q−ℓ,d)≤q now give ht K=q and ℓ=0.

The first reverse long drop has height w. Indeed split the
retained offset at the single marked row, giving R₀/A as
a small terminal term plus P times a reverse series with
small coefficients and denominator dividing A up to small
factors. Replacing P by c in this series changes E₀ by a
rational of small denominator. The reduced series therefore
differs from a small rational by a positive term of height
−w. The truncation argument of Merge80 excludes accumulation
at its start and forces the first jump to have size w.
It exhausts A. Consequently, with positive small coefficients,

    R_long/a=d₀+P(d₁+d₂/A)+O_{w+2},
    E=ε/A+O_{w+2},       ε=T' c d₂.

Here O_z denotes upper height −z. The retained terminal and
constant terms combine exactly as in Eliminate81 by small
denominators. The inequality d₁>0 follows from ht(R_long/a)=2.

Let Y be the common series prefix before the first extra
of size ≥4. Such an extra is forced by the cut below 4.
The other common inputs have total at most 2−w. In particular
the denominator product Q₀ of Y divides C up to small factors,
since these payments cross below 4 separately from P and I.
Also d≤2 since f, the long mass outside it and the short
minimum outside it use at least 4+w+(2−w) if f is long,
and at least 4+w+(2−w) by the short preceding bound if
f is short. Thus Y has height zero and the tail has upper
height max(−4,d−q)≤w−4. The comparisons of Floor75 and Quarter77 give

    T I B=Λ T' R_long/a+O_{8−2w},
    K/Q=B E/T'+O_{6−w}.

After multiplication by I, replacing E by ε/A in the
second comparison costs upper height w−2<0. Replacing Y
by the full series costs at most 2w−4, and the other errors
also have strictly negative height. Hence

    θ=I Y−k₀ Λ U,       k₀=ε d₁/T,

is positive of height zero: the retained correction
(ε/T)d₂ Λ U/A has height zero and Λ/A has height w−2.
Now put L=δ C−γ V. We have I L=Λ C V−δ n, so L is
positive of height 2−w. Substitution gives

    Λ(Y C V−k₀ U L)=δ n Y+θ L.

The bracket has small denominator since Q₀ divides C up
to small factors. Positivity on the right forces 2w−2≤2−w,
or w≤4/3. Rescaling proves the claims. The equality case,
smaller positive short inputs and w=0 remain open here.
