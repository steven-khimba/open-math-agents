# A seventh-power residue strengthens the lower-range gap

Under the entropy equality assumptions, if x<1/8 then

    w < 1/28,
    x−2w ≥ 1/64 whenever w>1/32.

Use [Consecutive83](Consecutive83.md) through the two physical
returns, with heights in units of 1/16. Thus w>1/2,
e=x−2w≤2−3w<1/2, and

    a'+b'+h+k=r≤e,     d₈≤e−r,      b₁≤b'.

The large common extra U of height 2+a' comes before V of
height 4+b'. Let p be the base of U. Write X for the selected
payment entering U. It is a power of p of height 26−r.
Composition from that row up to V gives

    M d* Y₈^7 = L X + R,                                    (1)

where L includes U and the intervening extras, M is small
and R is a positive integer of upper height h. The coefficient
d* is the selected payment entering V divided by Y₈^7. It
has small numerator and denominator height b'+k+7b₁, both
supported on the base of V, which is different from p.
Here L differs from the L of Consecutive83 by a factor Y₄.

## The upper return modulo the earlier input

Use the path at the cut below eight. There

    Y₈ = i₈ B₈ N₈/(m₈ T₈') + C₈,
    C₈ = i₈ T₈/T₈' + B₈/m₈.

The product U divides the complementary input N₈ up to small
factors. Indeed every substantial constituent fills a source
below the cut and enters the marked row inside it. None is
the return into V. Put Z=m₈ T₈'. It has height d₈ and Z C₈
is integral of height d₈+b₁. If d*=n/q in lowest terms, the
integer

    E = M n (Z C₈)^7 − q R Z^7

is divisible by U up to small factors, by (1) and the
congruence Z Y₈ ≡ Z C₈ modulo U. No large denominator
has been inverted.

## Why this integer cannot vanish

Measure p-adic valuations in height units, so a nonzero
integer's valuation is at most its height. In this paragraph
valuation bounds are limiting bounds after extraction.
Y₈ is a p-adic unit, and Y₈−C₈ has valuation at least
2+a'−d₈>1 by the preceding return relation. It is nonzero
and its valuation is at most 4+b₁+d₈, by clearing Z and
bounding the numerator. The factor

    (Y₈^7−C₈^7)/(Y₈−C₈)

has negligible valuation. Indeed it differs from 7 Y₈^6 by
a multiple of Y₈−C₈ over the p-integral rationals, and
the valuation of the fixed integer 7 is negligible even
when p=7. If E vanished along a subsequence, subtraction
from (1) would give

    M d* (Y₈^7−C₈^7)=L X.

The left side has valuation at most 4+b₁+d₈≤4+e,
the right at least 26−r. This is impossible.

## Counting the remaining mass

The nonzero E has upper height 7d₈+b'+k+7b₁+h.
Consequently

    2+a' ≤ 7d₈+b'+k+7b₁+h
         ≤ 7(e−r)+r−a'+7b₁
         ≤ 7e+r−8a' ≤ 8e.

This gives e≥1/4. Moreover r≤2−3w−e. Thus

    2 ≤ 7e+r ≤ 6e+2−3w ≤ 7(2−3w).

Consequently w≤4/7. Equality would require e=2/7,
r=0 and d₈=2/7 by the bound on E. We exclude this next.

## The equality case

Now a=a'=b₁=b'=h=k=d₄=0. Put y=Y₄, v=Y₈,
m=m₈ and B=B₈. The ratio t=B/m has height zero,
with m and B both of height 2/7. By the quadratic
comparison in Consecutive83,

    v = A t y(y−C)+D+F t,

where A,C,D,F are positive small rationals. Indeed C=C₄,
D=i₈ T₈/T₈', F=1, and A=i₈ H/(T₈' A₄) there. H is
small by the denominator bound there and its zero height.
All coefficients of the consecutive-power identity are
also small, giving

    v^7 = K y^14 + J

with K,J positive small rationals. The relative deficit
of v/y² from A t has height −2. Hence

    L=m^7[(A t)^7−K]

is positive small, by its small denominator and height
7(2/7)−2=0. From the constant term used above,

    S=m^7[(D+F t)^7−J]/y

has small denominator since y divides U and U divides E
up to small factors. Its absolute upper height is zero and
it is nonzero by the valuation argument. Thus S is small.

Expand the seventh power to first order in 1/y. Since
y has height two, the remaining error after multiplying
by y has upper height −2. This yields

    L y/m^7 = 7 C (A t)^7 + O_2,

where O_2 denotes upper height −2. Substitution of S
and replacement of (A t)^7 by K give

    L [(D+F t)^7−J] − 7 C S K = O_2.

Subtract L (F/A)^7 [(A t)^7−K], also of upper height
−2. The resulting polynomial in t has degree six with
nonzero leading coefficient 7 L D F^6 and small rational
coefficients. At t=B/m its denominator has upper height
12/7<2. It must vanish exactly. The rational root theorem
makes t small. This is impossible since (A t)^7−K is a
positive number of height −2 and would have small denominator.

Thus w<4/7, or w<1/28 in original units. The case w≤1/2
already satisfies this restriction. This result leaves the
remaining mixed placements open.
