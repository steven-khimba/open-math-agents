# The first two reverse drops match

Assume x=1/2 throughout. Use [Common73](Common73.md) and
the two long series F,G and short series Z of [Sum71](Sum71.md).
Both G and Z have positive mass. We show that both have a first
positive jump, of the same dyadic size g≤1/8.

## A small constant

Put α=Q I/T', u=T² λ/Q, C*=(T')²/(Q I²), X=r/P.
By Distance66 and the composition R=P₁ R₀+a₀ R₁,

    H₀=A/a=T' P G/I+T' R₁/(a₁ I)−j/I,
    h=H₀+C* G=T' M m R₀/(Q I² P₀)+T' R₁/(a₁ I)−j/I.

The last expression has small denominator. Its value has
upper height zero by the first definition of h and First72.
Thus h is a small rational. Using

    H₀=(u X²+K)/(X+T/(Q P²)),    X=α Z+(Z+I T/T')/P

gives, with v=u α and s=K/α positive small,

    C* G+v Z+s/Z−h = O(2^{(−1/2+o(1))H}).                (1)

## Both lists cannot accumulate at their starts

Suppose neither has a first jump. For small dyadic t take the
first jumps ≥t in G,Z with sizes f,g and preceding masses p,q.
Then p,q>0 and p+q≤t. Write the prefixes as N/D,B/J using
the actual multiplier products D,J of heights p,q and absorbing
small factors into the numerators. These have small denominators.
The reduced denominator of B/J has height q by the short suffix
argument of AllShort72. Also gcd(D,J) is small by Top64.

The expression

    Ψ=D(v B²+s J²)+(C* N−h D) B J

cannot vanish. Reduction modulo J would give J dividing D v B²
up to small denominators, contradicting the preceding gcd bounds.
Divide by D J² and use (1) and the two tails. Separation gives

    p+2q ≥ min(p+f,q+g,1/2).

A missing band [t/2,t) would imply p+q≤t/2, impossible.
Summing the lower bounds for the bands below t exhausts t.
Thus every sufficiently small band has one jump at its lower
endpoint. Choose arbitrarily small t with t on Z and t/2 on G,
possible as each list occurs arbitrarily far down the sequence.
Now f≥2t, q<t/2 and p+2q<2t. Hence g=t and p+q=t.
All smaller jumps precede the selected jumps.

Extend the short prefix to just before its next jump ≥2t,
writing B₁=B W+e, J₁=J W with W of height t and e positive
small. Let Ψ₁ be the same expression with these substitutions.
The omitted tails have heights −p−f and at most −q−3t.
Thus Ψ₁ has upper height at most 2q<t. Modulo W it equals
D v e² of height p<t, so equality holds exactly after clearing
small denominators. In particular Ψ₁ is positive and
Ψ₁/(D J₁²) has height −2(q+t).

If f=2t the omitted positive G tail dominates the Z error
and (1), so Ψ₁ is negative. Otherwise f≥4t for sufficiently
small t by the band result. Then both errors and (1) have
upper height at most −3t, impossible since 2(q+t)<3t.

## One first jump implies two

If Z has a first jump, Sum71 gives one on G. Conversely if
G has one, replace G by its small prefix G₀ in (1). Then Z
approximates a root of

    v z²+(C* G₀−h) z+s=0

to some positive exponent, allowing a halving for a repeated
root as in AllShort72. A rational root is small and forces
a first jump on Z by Sum71. For an irrational root ζ, F is
exponentially close to κ ζ²−G₀ by Sum71, an affine function
of ζ with nonzero small rational slope since h−C* G₀
approximates the positive height-zero quantity v Z+s/Z.
Apply the two-prefix argument of AllShort72 to F and Z
at a dyadic t with 2t strictly below both error exponents.
Indeed F uses only ascent rows with small multipliers and
a small external scaling. Its prefix gcd and containment in
the entering product are exactly as there. Quadratic separation
forces both preceding masses and jumps to equal t, then the
core difference forces the short prefix exponentially close
to a small rational, contradicted by an earlier truncation.
This excludes the irrational case.

Let Z₀,G₀ be the small prefixes. Equation (1) holds exactly
on them by separation. Write g for the first short jump.
As g<1/4 by First72, the difference

    v Z+s/Z−v Z₀−s/Z₀
      =(v−s/Z₀²)(Z−Z₀)+s(Z−Z₀)²/(Z Z₀²)

would be positive and dominate the error even for zero linear
coefficient if v≥s/Z₀². Hence v<s/Z₀². The difference has
height −g and forces the first G jump to equal g as well.
By the combined cut bound in Sum71, g is dyadic, g≤1/8,
and every other output jump is ≥2g. In particular c=1/4
is impossible by the last paragraph of Common73.
