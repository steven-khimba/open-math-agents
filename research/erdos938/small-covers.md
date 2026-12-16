# Low-degree algebraic intruders in the 23 family

**Conditional written result.** Put x=P_m(5) and x+y√23=(5+√23)η^((m−1)/2),
where η=24+5√23 and m=23(2k+1), k≥0. Assume the homogeneous binary
radical inequality in [the cover reduction](covers.md). For any fixed
polynomial G(x,y,Q) over ℚ of Q-degree at most 12, nonzero on the
cylinder x²−23y²=2, all but finitely many intruders satisfying G=0
are the following ones:

    7 divides m,    t=P_(m/7)(5),
    Q=(8t⁴−16t²+1)²(t²−1)³.

Here an intruder is a powerful nonsquare in ((x−2)²,x²−2). This
classifies the possible infinite branches. It does not assert that
every G vanishes on the displayed example. The example is the
[known degree-seven obstruction](density.md), so the conclusion
cannot simply exclude all degrees through 12. In particular removing
k≡3 mod 7 rules out any fixed finite list of such relations eventually.
The degree refers to the actual Pell coordinates x,y, not the coordinates
before applying P₂₃.

## Minimal parametrisation

Take a component with infinitely many integral hits. Apply the
[Siegel and unit argument](covers.md#reduction-to-a-power-map) directly
to x+y√23. Over K=ℚ(√23) there is a coordinate v, equal to 1 at a
chosen hit of index m₀, with

    x=Cvⁿ+C′v^(−n),  C=(5+√23)η^((m₀−1)/2)/2,  CC′=1/2,
    C/C′=η^m₀,   1≤n≤deg_Q G,   Q∈K[v,v⁻¹].

Primes on coefficients denote conjugation, which sends v to 1/v.
The original coordinates generate the function field K(v) over K.
Consequently gcd(n, all exponents of Q)=1. Otherwise all three
coordinates are functions of v^g with g>1. We may choose infinitely
many hits with v→+∞ by taking the basepoint on the same real end
as the hits (change the sign of v if needed, scaling at that point).
In fact |v|→∞ follows from the formula for x+y√23.

The interval and conjugation force the terms of Q of absolute
exponent greater than n to be just C²v^(2n) and C′²v^(−2n).
As in [covers.md](covers.md#why-the-remaining-tests-become-periodic),
the radical assumption precludes any simple nonzero zero of Q.
The same proof uses v=±η^l here since vⁿ=η^((m−m₀)/2).
The monic polynomial v^(2n)Q/C² thus factors as F²D³ with F,D monic
over K and D the product of the distinct odd-multiplicity roots.
Writing f=deg F and d=deg D gives 2f+3d=4n and d even.

The [d=0 and d=2 exclusions](covers.md#excluding-zero-or-two-odd-roots-on-every-cover)
apply with this n and m₀. For d=0 the square root has form
Cvⁿ+a±C′v^(−n). Only the middle square is possible with the plus
sign. In the minus case two different integral multiples of √23
would be less than two apart. For d=2 the overlapping inverse-series
coefficients force D(0)^(2n)=η^(−2m₀), with D(0) a square in K.
Its square root is a unit, yielding 2nj=−m₀, impossible for odd m₀.
Hence d≥4 and f+d≤2n−2.

## The prime 23 forces unit roots

Count the roots of F and D with weights 2 and 3. Newton's identities
at both ends give the weighted sum of U(r) equal to 4n times the
constant coefficient of U for every Laurent polynomial U supported on
[1−n,n−1]. At the unique prime over 23, conjugation followed by
inversion permutes the roots, so the outside roots (absolute value
greater than one) have weight at most 2n. First suppose n≤11 and that some roots lie outside.

Write O for the monic product of outside factors in FD and I for the
remaining product, of degree s. If s≤n−1, apply the identity to
Z^(−s)IO. Both s and deg O are at most n−1, the latter by inversion
symmetry and f+d≤2n−2. Its constant coefficient is nonzero, since the product of
all outside roots strictly dominates the other summands. Otherwise
choose B of degree less than deg O representing Z^(n−1)/I modulo O.
In the basis 1,Z,…,Z^(deg O−1) multiplication by Z⁻¹ is integral and
nilpotent after reduction, and the element Z⁻¹ itself has coefficients
in the maximal ideal, by dividing O by O(0). Thus B has coefficients
in that ideal by writing it as Z^(n−1−s) times the product of
(1−r/Z)⁻¹ for the remaining roots. Now Z^(1−n)IB evaluates to
one outside and zero elsewhere, with allowed support since deg(IB)
is at most f+d−1. Its constant coefficient is in the maximal ideal
since I is integral and B reduces to zero. The outside
weight must vanish modulo 23, impossible since 2n≤22. For n=12
the [additional Taylor argument](outside.md) rules out outside weight
23 as well. Inversion rules out inside roots too. This adapts the [earlier selector argument](torus.md).

## Normalisation and the finite calculation

In the completion of K at π=√23 choose the unique ρ≡1 mod π with
ρ^(2n)=η^(−m₀), by Hensel since η≡1 and 23∤2n. Then ρ′=ρ⁻¹.
Set W(Z)=2 Z^(2n)Q(ρZ). Its two extreme coefficients are 1 and
conjugation reverses its coefficients. Normalise its factors F,D
anew with constant coefficients 1, so W=F²D³. They are integral
since all roots are units. Conjugation reverses each factor up to
normalisation by its leading coefficient, since the odd part is
canonical. Modulo π, conjugation is trivial. Each reduced factor is
therefore reciprocal up to its leading sign ±1. The sign of D is
positive by the leading coefficient of W.

For each possible (n,d) choose the factor A with fewer free coefficients
and enumerate its reciprocal or signed reciprocal reductions. Set
W=A^p B^q with {p,q}={2,3}. Compute B through index n−1 modulo 23
using A^p B^q=1 mod Zⁿ. Specifically

    q k B_k = −Σ_{j=1}^k (q(k−j)+pj) A_j B_(k−j).

The indices are invertible, and both degrees are ≤2n−2 so reversal
determines any missing coefficients. Check the overlap including
indices past the degree. There are exactly 52 coefficient pairs.
An independent implementation using the binomial series A^(−p/q)
and direct multiplication gives the same 52 pairs.

Impose the coefficients in positions 1,…,n−1 and 3n+1,…,4n,
including the highest coefficient 1. Use every positive-index
coefficient of F,D as a variable without symmetry assumptions. In all
52 cases the Jacobian has full column rank modulo π. Thus any two
solutions with the same reduction agree by subtracting, dividing
by the least valuation of their differences and reducing. This works
also in finite extensions. In particular reversing each factor and dividing by its leading
coefficient gives another solution with the same reduction, hence W
is reciprocal. Conjugation also reverses W, so W is defined over
ℚ₂₃. The factors with constant terms 1 are canonical and therefore
also defined over ℚ₂₃. An ordinary lift modulo 23² is necessary. For the two pairs
(n,d)=(9,8) the augmented rank is 15 versus rank 14, impossible.

## From local symmetry to global composition

Reciprocity gives Q(v)=Q(ρ²/v). Ratios of opposite nonzero coefficients
show (ρ²)^e∈K for e the gcd of the nonzero exponents of Q. Since
(ρ²)^n=η^(−m₀) and gcd(e,n)=1, Bézout gives ρ²∈K. It is a unit,
hence ±η^j. The negative sign contradicts reduction to 1 modulo π.
Thus n divides m₀, n is odd, and ρ²=η^(−m₀/n). At every hit
n divides m too, since v is a unit and vⁿ=η^((m−m₀)/2).

The finite list for odd n with d>4 now contains only n=9 with
d=6 or 12. Both factors modulo π involve only powers of Z³.
Substitute ζZ for Z with ζ a primitive cube root of unity. This
preserves the extreme coefficients and the gaps, and gives the same
residual factors. Uniqueness forces W to involve only Z³, contrary
to the gcd condition since 3 divides 2n.

It remains that d=4. Set u=(5+√23)η^((m₀/n−1)/2)v. The reflection
is u↦2/u and x=P_n(t) for t=(u+2/u)/2. Hence Q is a polynomial
in t, with rational coefficients by interpolation on the hits.
There t=P_(m/n)(5). The two branch values ±√2 are conjugate.
As in [the four-root projection](reflection.md), there are two odd
roots away from these values, each of multiplicity at least three.
Thus Q=A²D₀³ or Q=(t²−2)A²D₀³ for a monic rational quadratic D₀.
The [derivative test](shifted.md#a-second-exclusion-using-the-derivative)
excludes the second case. For the first, the [centre test](shifted.md)
and [integer test](centred.md) leave only degree 7 among odd degrees up to 11,
with precisely the claimed formula. As a finite cross-check, the
[rank script](residue_check.py) also computes the centre resultants
for n=3,5,7,9,11 and verifies that the ideal generated by G, w G_w,
G_z in the derivative test contains 1 for every one of these degrees.
Here G and w refer to the notation of the centre test.

## Reproduction

Run in this directory, with assertions enabled.

~~~sh
python3 residue_lift.py > residue_lift.log
clang++ -O3 -std=c++17 -Wall -Wextra residue_direct.cpp -o /tmp/e938_direct
/tmp/e938_direct > residue_direct.log 2> residue_counts.log
python3 residue_check.py > residue_check.log
~~~

[First search](residue_covers.py), [linear systems](residue_lift.py),
[independent search](residue_direct.cpp), [rank checks](residue_check.py)
and [comparison log](residue_check.log). The rank check uses exact
perturbations by 23 and finite-field matrix rank. This is a written
proof with finite calculations. It places no bound on the degrees
needed to cover all intruders.
