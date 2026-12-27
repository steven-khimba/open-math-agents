# A first short drop must be strictly below a quarter

Use [Sum71](Sum71.md), so x=1/2, w=q=0. Suppose the
short multipliers in reverse order have a first positive
limiting jump of height g. Then

    g ≤ b+k ≤ 1/2−c,       g<1/4,

where k=ht K≤d and b,c,d are the output masses of Distance66.
The case with no first jump is separate. All heights use H
units and small rationals have numerator and denominator of
log o(H). Congruences allow factors of small denominator.

## A second comparison

Write M=l C, λ=D/r³, Z=S/m. Let Z₀ be the prefix before g,
positive small since Z has height zero. Put

    α=Q I Z₀/T',   E=r−α P,   u=T² λ/Q,    H₀=A/a.

Here A is the integer from Distance66. We have

    E=(Q I/T')P(Z−Z₀)+Z+I T/T'.

Thus E is positive with small denominator and height 1/2−g,
since g<1/2 by Sum71. The two formulas for A give exactly

    H₀=T λ r²−P Q R/a,
    H₀ (T/Q+P r)=u r²+P² K.                              (1)

Define h=H₀−K/α. Subtraction gives

    (h−uα)(T/Q+P r)
      =(uα−K/α)P E+u E²−(uα+K/α)T/Q.                    (2)

The right side cannot vanish. If uα=K/α, the term u E²
dominates the constant. Otherwise the coefficient uα−K/α
has height k when k>0, and height zero when k=0 by small
denominators. Hence P E times this coefficient dominates.
It follows that h−uα is nonzero of upper height k−g.
Its denominator has height at most b, so g≤b+k. As c≥g,
we obtain g≤1/4.

## The equality cases

Suppose g=1/4. Use g as the height unit in the remainder
of the proof. Then ht P=2, ht E=1 and b+k=1, c=1, k=d
in the new units. The short output is a single jump, so

    S=m Z₀+ε,      E=v M a+v₀,

where ε is positive small by the reverse expansion and
v=ε/T', v₀=Z₀+I T/T' are positive small. By Sum71 either
b=1 and K is small, or b=0 and k=1.

### A large long multiplier

If b=1 let H₁=uα+K/α and H₀=H₁+j/a. The rational j is
small and nonzero by (2), and M is small. Put y=a, so
E=v M y+v₀ is affine in y. After substitution, (1) gives

    α j P² + [(H₁−2uα)y+j] E P
             + (H₁ y+j)T/Q − u y E² = 0.                  (3)

Here H₁−2uα cannot vanish: otherwise the first term has
height four and all other terms have upper height three.
Equation (3) forces P to be a quadratic polynomial in y
with small coefficients. For details divide by α j to get
P²+B(y)P+C(y)=0 with degrees two and at most three. Then
P=−B−C/P=−B+O(2^{(1+o(1))gH}). Consequently
P=−B+C/B+O(2^{o(H)}). Divide C by B and keep the polynomial
quotient. The remaining error has small denominator and upper
height zero, so it is a small rational and can be absorbed
into the constant term.

All polynomial identities so obtained hold formally: a nonzero
polynomial of bounded degree with small coefficients cannot
vanish at y of positive height. In particular

    (H₁ y+j)(T/Q+P r)=y(u r²+K P²),      r=α P+E.

At the nonzero real root of H₁ y+j the positive coefficients
u,K force r=P=0. The right side has at least a double zero
and the left a simple zero, impossible.

### A large common multiplier

If b=0, h is small by (2), and C=uα²−αh is positive small.
Indeed K has height one, so the first term on the right of
(2) dominates and is negative. The first long input jump U
has height one by Sum71, since no long multiplier is substantial.
Use the first identity in (1) to write

    Δ=R/a−(T λ/Q)(α² P+2α E)=(T λ E²−H₀)/(P Q).

This is positive small: its denominator in the first expression
is small, and in the second expression the numerator is dominated
by T λ E² of height two. The second identity in (1) gives

    H₀ E−2uα E−T Δ=C P.
    H₀(E+C/(Q Δ))=C T λ E²/(Q Δ)+2uα E+T Δ.               (4)

Divide the second polynomial by its linear factor. The remainder
after division contributes an exponentially small error of small
denominator, as H₀ has small denominator. Thus H₀ is affine in
E and the displayed identity holds formally. Its constant term
is T Q Δ²/C>0. Now P=(T λ E²−H₀)/(Q Δ) is quadratic in E,
with positive leading and negative constant coefficients.
The same is true of r=α P+E. In particular both polynomials
have simple roots.

Split the long path immediately before U. Its prior extras and
all multipliers are small. Composition from U gives

    D=U P₁ B/a₁+δ,      R/a=ρ P+δ,

where B is the entering payment at U, a₁ the suffix multiplier,
P₁ the later extras, and ρ positive small from the prefix.
The offset δ is therefore a polynomial in E of degree at most
two by the definition of Δ. Since B and U have the same base
and heights four and one, B/U⁴ has small denominator. Thus

    U⁵ divides F(E)=λ r(E)³−δ(E)

up to small denominators. Also U divides P(E), and U is
coprime to P(E)/U by distinct bases of the other long rows.

A root of multiplicity
at least five would annihilate both the third and fourth
derivatives of r³. After translation to the vertex and scaling,
r³ is (y²−d₀)³ with d₀ nonzero. Its third derivative is
120y³−72d₀ y, with three simple roots. Thus every root of F
has multiplicity at most four, which suffices.

Consequently gcd(F,P⁵) divides P⁴ over the rationals. A Bézout
identity expresses P⁴ as a polynomial combination of F and P⁵
with small coefficients by bounded-degree Euclidean division.
Evaluation would force U⁵ to divide P(E)⁴ up to small
denominators, contradicting the coprimality above. This excludes
the second equality case too.

## Later jumps

Every positive short multiplier jump f with reverse preceding
mass j satisfies

    f ≤ b+k+j ≤ 1/2−c+j,      hence f≤1/4.

For j=0 this was proved above. Otherwise use the same equations
(1),(2) with Z₀ the prefix before f. Now α has reduced numerator
and denominator heights j: the prefix gcd divides its small
extra product times its entering payment, whose overlap with
the prefix multipliers is internal and negligible. The value
of α still has height zero. The positive E has height
1/2−j−f≥0 by the first displayed formula for E. Equation (2)
gives upper height k−j−f for h−uα. This difference is nonzero:
if H₀=uα+K/α then the denominator of α divides the product
of a and small factors after using coprimality of the numerator
and denominator of α and clearing coefficients. This contradicts
the negligible gcd of a and m from Top64, since that denominator
divides m up to small factors. The difference has denominator
height at most b+2j. Comparing heights proves the bound, using
c≥j+f for the final conclusion. Equality f=1/4 requires
k=d and c=j+f, so this jump must be the last in reverse order.
