# The common multipliers vanish and the short leg takes at least half

Assume x=1/2, w=q=0 in [Single66](Single66.md). With
M=l C, K=N+l and the usual height units, we obtain

    d=0,     1/4≤c<1/2,      0<b=1/2−c≤1/4.

In particular both legs must have positive output. We give
the argument independently of the comparison at a quarter
in First72, except for the use of AllShort72 at c=1/2.

## The common product

The merge powers give small λ=D/r³. The two exact relations

    K=M y z−Q λ r⁴,       T' r=I T+M a S

imply

    K ≡ −Q λ (I T/T')⁴   modulo M.                        (1)

Here a congruence allows a rational multiple of the modulus with
denominator of log o(H). The right side is strictly negative
and small since Q,I,T,T',λ are small. A small rational has
both numerator and denominator of log o(H).

If d>0, take any common multiplier jump of size f>0, including
the final C as a possible jump. One exists by the vanishing
output bound of Distance66. Let L be the forward prefix
multiplier product through this jump, with preceding mass p.
In the positive expansion K=N+l retain just the terms before
and at that row (include l as the term at C). Later terms
are multiples of L, and the retained positive integer has
upper height p because Q is small. By (1) its sum with a
positive small rational is divisible by L up to small
denominators. This is impossible since ht L=p+f.
Thus d=0 and K is small.

## An odd rational avoided by the short series

Put Z=S/m. We claim

    ht |m T/T'−S/I|=c.                                    (2)

The target I T/T' is a ratio of odd integers. If c=0 then
Z has odd numerator over an even denominator and small height,
giving the assertion. If the short reverse multiplier list
has a first jump, the preceding prefix is small and cannot
equal the target: a nonempty prefix has odd numerator over
its even full denominator, and an empty prefix is zero.
The exponential tail does not affect the resulting separation.

If there is no first jump, exponential proximity to the target
along any subsequence would be impossible by Sum71. Indeed take
a jump with preceding mass p and size f such that p+f is less
than the proposed exponent. A prefix of denominator height p
would then have nonzero distance of height −p−f from a small
rational. This proves (2), allowing further ranked extraction
along any putative violating subsequence.

## Reducing at every long multiplier

Set A as in Distance66. The identities

    A M z=T² λ r²+P² Q K,     A I=T' R−a j

follow from the two defects (see Return68 and Distance66).
Modulo a one has

    P ≡ −T'/(Q I),   r ≡ I T/T',   z ≡ m T/T'−S/I.

Consequently A M z is congruent to a positive small rational
C₀=T² λ (I T/T')²+K(T')²/(Q I²).

Take a positive long multiplier jump of size f and write L
for the forward multiplier product through it, of height p+f.
Let P₀ and R₀ be the prefix extras and offset through this row.
All these extras are small by the descent/ascent division, and
R₀ has upper height p since it omits the last multiplier.
Modulo L, composition gives R ≡ (P/P₀) R₀. Hence

    −M (T')² R₀ (m T/T'−S/I)/(Q I² P₀) ≡ C₀   modulo L.

The left side has upper height p+c. It cannot equal C₀ if
c>0 by (2) and R₀≥1. We already have c>0 by Sum71. Thus
f≤c by rational separation.

All multipliers on the short leg also have size at most c.
The cut below 1/4 requires some jump at least 1/4 since
the two lists together have total 1/2. This gives c≥1/4.
Finally c<1/2 by AllShort72.

If c=1/4, the required quarter jump must be on the long leg:
a sole short jump of size 1/4 violates First72. Thus the
long leg then has exactly one positive multiplier jump.
