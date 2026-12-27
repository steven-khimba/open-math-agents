# A cubic comparison bounds the largest incoming row

Under the entropy-equality draft every extra input product on
a row of the theta configuration has height at most 13/28.
At least two different rows have extra products of height
at least 1/32. The previous bounds were 23/48 and 1/64.

Use sixteenth units below, so x+w+q=8. By Distance66 and
Return93, w≤4 and q≤6. Suppose a long row extra U has height
8−e with e<4/7. Use the notation and composition of Spread76:

    P=P₀ U P₁,     a=a₀ a₁,      a₁ D=U P₁ B+R₁,
    e=p+s+w+q,    ht P₀=p,      ht P₁=s,
    Λ=r³/D,       κ=B/U²,       L=a₁ P₀³ P₁²,
    δ=R₁/a₁,      ξ³=Λ κ/L,     X=r/P.

The marked row lies on the ascent and B is its entering
payment. The rational numbers Λ,κ have small denominators
and heights 4w+q, p+2e respectively by the same-prime
property. Also a₁ is small, δ is positive of upper height s,
X and ξ have height 2w+q and X³=ξ³+Λ δ/P³. Thus X exceeds
ξ by a relative error of upper height s−16−x.

## How much output can the common path carry?

Truncate the two normalised reverse series of Spread76 before
the first jump ≥4 on each, using the full series if absent.
Write l,j for the retained masses and set

    C=3p+2s+2w+2q,       B₀=3p+2s+6w+3q,
    u=min(4+l,x−s),      v=min(4+j,8).

The three separation inequalities of Spread76 give

    u≤3l+2C,   v≤3j+B₀,   min(u,v)≤l+j+C.                 (1)

These estimates precede the numerical use of e<1/48 in
original units there. They hold here since x−s≥8−e, all
subtractions in the two series have the same strict signs,
and the same denominator products absorb P₀ and I.

There must be a jump ≥4 on a leg. Otherwise both series
are full, so the product comparison has accuracy at least
8−e, impossible since l+j≤4 and C≤3e. Consequently l+j≤4−d,
where d is the common output mass. As 8−e>4+C, one of
4+l,4+j is at most 4−d+C. Applying the corresponding cube
inequality to that smaller term yields

    d≤2C−2   or   d≤C+B₀/2−2.                             (2)

In particular k=ht K≤max(q,d)≤max(q,6e−2).

## A rational expression with a short denominator

Write Y=R₀/(a P₀), using the initial long offset before U.
Put Ybar=R/(a P)=Y+δ/P and Y*=T ξ²/(Λ Q). Here R is the
full long offset. The exact formula of Spread76 reads

    Ybar = [T X²/(Λ Q)]/[1+T/(P Q r)] − K/(T+P Q r).

The correction from X/ξ has strictly smaller height than
−16, whereas T/(P Q r) has height −16. Thus Ybar<Y* and
Y*−Ybar has upper height k−16. Both have height zero.

Use J of Floor75 and E=J+T' R/a. The exact identity (4)
there gives E=I(K+T Ybar)/X. Consider

    H=Q I E + (T')² Y
     =Q I(J+T' δ) + T' M m R₀/P₀,

where M=l_common C_split and T'+P Q I=M a m. In particular
the denominator of H divides a₁ P₀, even when the descending
multipliers have large height. Its comparison value is

    H*=Q I²(K+T Y*)/ξ + (T')² Y*.

All summands are positive and H<H*. The difference has
upper height s−x, since the first summand changes by terms
of upper heights k−16 and k+s−16−x while the second includes
the removed δ/P. Both H,H* have upper height k.

## A cubic with just one positive root

Write

    A=(T')² T/Q + Q I² K L/κ,      B₁=I² T².

Then H*=(A ξ²+B₁ ξ)/Λ. It is the unique positive root of

    F(y)=y³−3 A B₁ κ y/(Λ L)
             −A³ κ²/(Λ L²)−B₁³ κ/(Λ² L).

Indeed substitution gives zero and the coefficient signs
give a single positive root. So F(H) is nonzero. Its upper
height is s−x+2k by subtraction from F(H*), since the
linear coefficient is three times the product of the two
positive summands of H*.

After clearing small factors the denominator of F(H) divides

    Q³ num(κ) num(Λ)² L².

For clarity, A has denominator dividing Q num(κ). The
linear term cancels the κ denominator and L² absorbs the
additional P₀ in H. In the first constant term κ² cancels
two copies of that denominator. The cube of H is covered
by L² up to the small a₁. Thus the denominator height is
at most 9p+6s+7q+10w. Separation forces

    8 ≤ 9p+7s+8q+11w+2k.                                  (3)

If k≤q the right side is at most 11e. Otherwise use (2).
For the first option the right side is at most

    21p+15s+16q+19w−4,

and for the second it is at most

    18p+13s+15q+21w−4.

Both bounds are at most 21e−4, strictly below 8. This
contradiction proves the claimed upper bound. Outside the
largest row at least 4/7 units remain. The combined allowance
strictly below 1/2 is only 1/2 by Distance66, forcing the
second row. Dividing by sixteen gives the original units.

This is conditional on the flow and path results. It bounds
row products, which can each contain several physical payments.
