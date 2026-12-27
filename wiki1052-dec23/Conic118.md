# A quadratic relation and a stronger spread bound

In the entropy-equality draft every incoming row extra has
height at most 643/1408. Equivalently, outside any one row
the input mass is at least 61/1408. This improves the
13/28 bound of Spread117. The second-largest row bound
of 1/32 still applies.

Use sixteenth units. By Strict116 and Distance66 it suffices
to consider a long extra U of height 8−e with e<61/88.
Use the equations and letters of Spread117. In particular
e=p+s+w+q, L=a₁ P₀³ P₁², Λ=r³/D, κ=B/U², δ=R₁/a₁,
and k is the height of K. Both Λ and κ have small denominators.
Here δ has height s since the first term of R₁ is P₁ and
the ascent multipliers in a₁ are small.

## An exact quadratic equation

Set b=I² T², h=(T')² δ, C₀=T H+(T')² K. Use the rational
H of Spread117, with denominator dividing a₁ P₀ and upper
height k. The following identity is exact:

    C₀ + Q h r − Q b r²/Λ
      = [Q² I² K + (T')² T κ/L] P² − P Q r H.            (1)

Indeed H+h/P=Q I² P(K+T Ybar)/r+(T')² Ybar, with
Ybar=(T D/P−K)/(T+P Q r). Multiply by T+P Q r and
use D=κ P³/L+δ. The two copies of T h/P cancel.

The right side of (1) is zero modulo U after clearing
small factors and P₀, since P=P₀ U P₁ and P²/L=U²/(a₁ P₀).
Also r³=Λδ modulo U after clearing small factors. Write

    N=C₀³ + Q³ h³ Λδ − Q³ b³ δ²/Λ + 3 C₀ Q² h b δ.

The product formula for a quadratic evaluated at the three
cube roots of r³ gives this expression modulo U. More
precisely P₀³ num(Λ) N is divisible by U up to small
denominators. To check the denominator, the norm polynomial
before replacing r³ has denominator dividing P₀³ num(Λ)³
up to small factors. The extra copies of num(Λ) can be
cancelled from the divisibility because the base of U is
different from the merge prime. No cancellation of P₀
against U is needed.

Now N is strictly positive eventually. The second term has
height 4(s+w+q), while the only negative term has height
2(s+w+q), strictly smaller since w+q>0 by Incoming74.
The mixed term has upper height k+2(s+w+q). Thus

    8−e ≤ 3p+4w+q + max(3k,4(s+w+q)).                     (2)

The mixed term is covered since k+2z≤max(3k,4z) for z≥0.
If the second branch of the maximum applies we get 8≤9e,
impossible. The same holds for k≤q. Hence k≤d and

    8 ≤ 4p+s+5w+2q+3d.                                   (3)

## A bound on individual common multipliers

The calculation in Common73 also works with positive w,q.
Since M y z=K+Q D r and T' r=I T+M a S, we have

    Λ (T')⁴ K ≡ −Q (I T)⁴    modulo M

after clearing the small denominator of Λ. At a positive
common multiplier jump f, let m be the preceding multiplier
mass in forward order. Reduce modulo the prefix product
through this jump. The offset expansion of K through the
jump is a positive integer of upper height m+q, and all
later terms are multiples of that prefix product. Hence
positivity and separation give m+f≤m+4w+2q, or

    f≤4w+2q.

By (3), d>1 since 5e+3<8. The cut below one then forces a
common jump ≥1. Consequently 4w+2q≥1.

## Combine the bounds

Use the two alternatives (2) of Spread117. Their derivation
only required 8−e>4+3e, valid here. If d≤C+B₀/2−2,
substitution in (3) gives

    14≤(35/2)p+10s+20w+(25/2)q≤20e,

which is impossible. Otherwise d≤2C−2 and

    14≤22p+13s+17w+14q
       =22e−9s−5w−8q ≤22e−5/4,

using 4w+2q≥1. Therefore e≥61/88, as claimed. Dividing
8−61/88 by sixteen gives the original units. The argument
restricts entropy equality and does not prove finiteness.
