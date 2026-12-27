# A quantitative exclusion near the sixteenth

In the lower range 0<w<x<1/8 the draft gives

    max(x,2w) ≥ 1/16 + w/60.

We give slack in the constant to keep the arithmetic transparent.
Use [Endpoint78](Endpoint78.md) through (1). Measure heights in
units of 1/16 throughout the proof. Thus s=2 and h=max(x,2w).
Assume e=h−1<w/60. By TwoSided76 and x+w≤2 we have
0≤e<1/60 and 1≤x≤1+e. All bounds below on integer sizes
are upper heights, allowing the usual o(1) in the sequence.
Small denotes height zero or a rational with small numerator
and denominator.

## Quantitative budgets

With the preceding notation, Quarter77 and Endpoint78 give

    1−e≤j≤1+e,  3−e≤b≤3+e,  2≤u≤2+3e.

Indeed j≥(2+x−h)/2, b≥f−h and f≥4. Take the long
jump g≥2, with preceding mass p≥w. Let L be the odd
denominator of λ=D/r², of height h−x≤e. Now use

    N=L(T' m₀ R−T I λ a S₀).

As in Endpoint78 the positive omitted short tail dominates
the comparison error since j+f≤8−b<8. Thus N is a positive
integer of height b+h−f≤2e. For the long initial segment
through g, use A,P₀,ρ as in (2) there. Then

    N ≡ T' L m₀ P ρ    modulo A

up to small denominators, with A of height b−p and ρ of
upper height b−p−g and small denominator. If g>j+h
the positive right side has height at least j+h>2e and
strictly below b−p. This is impossible. Thus g≤2+2e,
and ρ has upper height 1+e−w.

## Two cuts with explicit errors

At the cut below 2 the short prefix m₀ and all long
multipliers outside g cross up to negligible factors. Their
masses are j and b−g, each ≤1+e and together ≥2−4e.
The exterior departure W of size ≥1 must therefore belong
to one of these groups, and has size ≤1+e. The return Y is
a physical constituent of P of size ≥1: such a constituent
exists by the cut below 1 since x+w>1 and w<1. The input
I crosses the cut below 2 as well, so no disjoint payment
of size ≥1 can be the return. In particular P/Y has height ≤e.

At the cut below 4 the jump g contains a physical payment
G of size ≥2, since otherwise it would cross the lower
cut along with m₀. Likewise the common jump u contains a
payment of size ≥2 by the lower input budget. These are the
exterior departure and return since the preceding two groups
and the inputs P,I also cross the cut below 4. In all these
arguments only substantial constituents are counted, using
the same vanishing bounds as Endpoint78.

Let V be the exact output at the lower cut and V' the
complementary output excluding G at the upper cut. Both
contain the same retained parts of the two groups of total
height ≥2−4e. Hence V'/V has numerator and denominator of
heights ≤4e. Put Z=V/W. If W belongs to the short prefix,
m₀/W has numerator and denominator heights ≤e. Otherwise
m₀/Z has both heights ≤2e, since Z has height ≤1 and
contains the crossing part of m₀ of height ≥1−e.

## Polynomial sizes

Use Y as the variable. In the first match write

    m Y=i W+B,    T₁ Y=i T₀+B Z.

The integers m,i have heights ≤e each, and B has height
≤2e by Layers64. The defects are small. Write W,Z as
affine polynomials with denominators i and B respectively. Each numerator has coefficient heights
≤2e. Thus V=W Z has numerator coefficient heights ≤4e
and denominator height ≤3e. Moreover V(0)=T₀ and the
affine polynomial m₀ has a root z with V(z)=0.

For the upper match the corresponding m',i',B' have
heights ≤2e,3e,5e respectively. Eliminating the return gives

    G=[m' i' T₀' + m' B' V' − T₁' B']/(T₁' i').

It follows that G as a polynomial is a positive multiple of
V plus a constant. Write it as G₂(Y)/d₂ with G₂ integral
quadratic. Substituting V'=(V'/V)V gives numerator
coefficient heights ≤15e (7e+4e+4e) and denominator
height ≤10e. Similarly write T' L m₀ P=F(Y)/d₁ using
the affine representation of m₀ and P=(P/Y)Y. Then F
has coefficient heights ≤6e and d₁ has height ≤4e.
Here T' is the original two-leg defect, independent of
the local notation for the two cuts.

## Eliminate the quadratic term

Write G₂=a₂ Y²+b₂ Y+c₂ and F=a₁ Y²+b₁ Y.
The linear polynomial

    D Y+C=a₂ F−a₁ G₂

has coefficient heights ≤21e and D≠0: at zero and z
the values differ because G₂ is a nonconstant affine
function of V, and F vanishes at both points.

Modulo the physical G which divides A we have

    ρ(D Y+C) ≡ a₂ d₁ N.

Multiply by H=a₂ D Y+b₂ D−a₂ C. The product
(D Y+C)H−D² G₂ is a constant R* of upper height ≤57e.
Consequently

    ρ R* ≡ a₂ d₁ N H    modulo G.

The right side has height at most 1+58e: H has coefficient
heights ≤36e, Y has height ≤1+e and N has height ≤2e.
It has height at least one, since H has nonzero integer
linear coefficient and constant of height <1. The left
side has upper height 1+58e−w<1. Both are strictly below
the modulus height ≥2, and the denominator of ρ is small.
This contradiction proves the bound.
