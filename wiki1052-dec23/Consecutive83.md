# A gap below the line 2w=x

Under entropy equality suppose x<1/8. In original units,

    2w<x,       w≤7/180,
    x−2w≥1/120 whenever w>1/32.

In particular the equality placement left in Opposite82 is
excluded. The argument below compares consecutive common
inputs with the returns at two successive cuts.

## Output and input budgets

Use units of 1/16. By Opposite82 we have 1<x<2, 2w≤x,
and by TwoSided76 x+w≤2. It suffices to treat w>1/2.
Write e=x−2w≥0, so e≤2−3w<1/2.

Use the notation of Opposite82. All constructions through
(3) there remain valid: Quarter77 gives j≥1, p≥w and
Endpoint78 gives 2≤u<4. Thus p+j>1 and the same two
exterior paths are available. If W is long, 1≤z≤p≤1
and j=1. The two upper heights in (3) are then at most
1−w and x−1, both <w since x+w≤2. Thus W is short.
For z≤j the first height is again ≤1−w<w. The second
must reach at least w. Equivalently

    (4−b−j)+(j−z)+(p−w)+(g−2) ≤ e.                         (1)

All summands are nonnegative and 4−b−j≥f−4.

Let t be the preceding common mass before u and put
r=2−x−w−t≥0. Here r is a mass, not the merge payment.
We next prove

    r+(g−2) ≤ j−z.                                         (2)

Use the comparison K/Q=B E/T' plus an error of upper height
x+w−8 in Quarter77, with B=S/m and E=J+T' R_long/a.
Stop B immediately before the short multiplier containing W
in reverse order. Call the prefix B₀ and its multiplier mass
l≤j−z. Write E₀ for the truncation before g on the long
leg and Y for the common prefix before u.

The difference B₀ E₀/T'−Y is nonzero by the even-denominator
argument of Quarter77, and its denominator has height at most
l+p+t. Both retained leg intervals are nonempty because the
terminal multipliers are negligible. The common tail has
upper height max(−t−u,d−q), with d≤e by (1), q≥6.
The short truncation costs upper height −l−z in the product,
using ht E≤−w. This is strictly below −l−p−t because

    p+t ≤ w+e+2−x−w=2−2w<1≤z.

Also l+p≤2−z≤1, so the common tail and original error
are strictly smaller than the separation threshold. The long
tail in the product has upper height x+w−p−g. Consequently
g≤x+w+l+t, giving (2).

## Two physical returns

There is a common row extra of size ≥4 by the input cut
below 4. It follows u in forward order, since u<4 is the
first size ≥2. Denote the two actual row extras by U,V
with heights 2+a' and 4+b' respectively. Let h and k be
the common extra masses strictly between them and after V.
Then

    a'+b'+h+k=r.

The two physical returns at cuts below 4 and 8 belong to
U and V respectively. For U this was established in Opposite82.
For V the remaining inputs have positive total and individually
are below 4, so V must contain a payment ≥4 by the cut below
4. All selected inputs have individual heights strictly below
8, so they exhaust the input at the cut below 8. This precludes
a separate return of size ≥4. The same reasoning applies to
the output at f: all other jumps are <4, and f≤4+e. Thus
the departure at 8 is a constituent of that jump. These
statements use whole labelled payments and the vanishing
estimates of Distance66 as in Opposite82.

Write Y₄,Y₈ for those physical returns and let their heights
be 2+a and 4+b₁. Thus 0≤a≤a', 0≤b₁≤b'. Let the departure
heights be 2+d₄ and 4+d₈. By (1) and (2),

    d₄+d₈ ≤ (g−2)+(f−4) ≤ e−r.

Write N₄,N₈ for the complementary input products. Then

    H=N₈/(N₄ Y₄)

has denominator of height at most r−a. Indeed both N₄ and
N₈ contain the retained crossing payments of P,I and the
common prefix of mass t, totalling 2−r. Also Y₄ divides
N₈. Since N₄ has height 2−a, cancellation proves the bound.
No divisibility of the entire lower input product is assumed.

## A quadratic comparison with a sign

At each cut i in {4,8}, Layers64 gives

    Yᵢ=Aᵢ Nᵢ+Cᵢ,
    Aᵢ=iᵢ Bᵢ/(mᵢ Tᵢ'),     Cᵢ=iᵢ Tᵢ/Tᵢ'+Bᵢ/mᵢ,

using the path notation of Opposite82. The positive constants
C₄,C₈ have heights a,b₁ respectively. Substitution gives

    Y₈=D Y₄(Y₄−C₄)+C₈,       D=A₈ H/A₄.

D has height b₁−2a. Its denominator has height at most

    d₈ + a + (a+d₄) + (r−a) ≤ e+a,

using the factors m₈, i₄, B₄ and the denominator of H.
The ratio Y₈/Y₄² is strictly below D, with relative deficit
of height −2: C₄/Y₄ has height −2 and C₈/(D Y₄²)
has height −4.

## The selected powers give the opposite error

The selected payments entering U and V have heights 26−r
and 28−b'−k. Indeed the common ascent starts with the product
of merge payments of height 24+x+w and gains t before U,
then 2+a'+h more before V. The marked rows lie after the
merge since the merge extra has height ≤1 by TwoSided76.
The ascent multipliers have negligible total.

These selected payments are powers of the same respective
primes as Y₄ and Y₈. Write them as c Y₄^13 and d* Y₈^7.
Thus c and d* have small numerators and denominator heights
r+13a and b'+k+7b₁, by prime-power cancellation. Composing
from the row at U up to but excluding V gives

    M d* Y₈^7=L c Y₄^14+R,

where M is small, L is U/Y₄ times the intervening extras,
and R is a positive offset of upper height h. In particular
L is integral with height a'−a+h. On dividing by Y₄^14,

    M d* D^7 − L c
      = M d* [D^7−(Y₈/Y₄²)^7] + R/Y₄^14 > 0.

Its height is −b'−k−14a−2 by the relative deficit, since
the offset term has upper height h−28−14a. Its denominator
has upper height

    b'+k+7b₁ + 7(e+a) + r+13a.

Rational separation now requires

    2 ≤ 7b₁+6a+r+7e ≤ 8r+7e ≤ 15e.

This proves e≥2/15 in these units. Hence 3w≤2−2/15,
so w≤28/45. Dividing by 16 gives the stated bounds.
For w≤1/2 the strict inequality follows already from x>1.
The remaining lower placements and general finiteness are open.
