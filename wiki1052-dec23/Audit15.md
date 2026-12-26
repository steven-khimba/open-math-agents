# A larger contribution from the second start

Under the conditional hypotheses of [Five14](Five14.md), including
tightness, I obtain

    R ≥ 47/9.

If the largest start's first even shift is nonsplit, the argument
gives R≥16/3. I found no fatal flaw in [Supplier14](Supplier14.md)
or Five14. This is a written audit assuming the earlier field and
height inputs and does not verify their external proofs.

## Excluding all order-eight shifts from the second start

Use w=2/3, w_j=w/3^j, X=2^(a/3) and Y=2^(a/9). Let the first
even prime at the largest start be q=(X²−X+C)/B. Consider any
odd supplier u of q when h₁=4. It has rate at least w by Supplier14.
I claim it cannot be in the first even shift of start 1, **regardless
of the number of preceding odd steps at either start**.

Write the second start's shift numerator as

    P(Y) = (Y²−Y+D)⁴ + E⁴,

with D,E the positive integral constant and denominator of its
first even prime. Thus ν₂(D)=ν₂(E). By the discriminant argument
of [Audit14](Audit14.md), P is irreducible over ℚ before further
subdivision. For a root α the field ℚ(α) contains a primitive
eighth root of unity ζ=(α²−α+D)/E and has degree two over ℚ(ζ).
Over the dyadic completion of ℚ(ζ) the quadratic splits by simple
reduction. At one place α has order zero and at the other its
integral order is 4ν₂(E)+1, since α(α−1)=Eζ−D.

Take any fixed subdivision Y=2^b T^N, b=(a/9) mod N. In ℚ(α)
the element α/2^b is not a square by the latter place, and the
field contains i so the exceptional −4 fourth powers are ruled
out too. If it is a p-th power for an odd p|N, then p|b by the
unit place, and hence p divides a/9. Eventually only p=3 is
possible by the hypotheses. Thus either P(2^b T^N) is irreducible
by the binomial criterion or α/2^b is a cube with 3|N. In the
latter case every irreducible factor has degree at most 2/3 of
the total degree. Indeed over ℚ(α) the binomial splits as a
difference of cubes, in degrees N/3 and 2N/3. For any root
one can take its corresponding conjugate of α and apply the
same bound, then multiply by eight. This argument specialises
termwise. In particular any proper factor over the small field
whose own degree exceeds 2/3 of the total would imply a proper
rational factor of that degree. To avoid grouping smaller
rational factors, note that **irreducibility** over the small
field of each individual factor also specialises along the
ultrafilter. Otherwise choose a rational monic factor of a
fixed proper degree on an ultrafilter-large set. Its height
is small by the fixed-degree factor height bound, yielding a
factor over the small field. For an elementary bound, clear
denominators to a primitive integral polynomial, use Gauss's
lemma to bound the leading coefficient of a primitive factor
by the original leading coefficient in absolute value, and
bound all roots by the original Cauchy bound. The elementary
symmetric functions now give the required height estimate.

If u divides this shift, tightness and the one-variable argument
of Supplier14 give a polynomial for it on some such subdivision.
It is an irreducible factor up to a scalar because a positive-rate
prime cannot split into two positive-degree factors with small
denominators. Its degree fraction is at least w/(4w₁)=3/4.
It must therefore be the entire P up to a small scalar.

We can now return to Y itself. Modulo Q=Y⁶−Y³+C the coefficients
of Y⁵ and Y⁴ in the remainder of P are respectively

    −12D−3,      6D²+12D−3.

Both are nonzero for positive integral D. A rational scalar does
not change that fact. But u is a root of unity modulo Q by
Supplier14. For even C this allows only ±1 and for C=1 all
exponents in the unique reduced representative are congruent
modulo three. This contradiction proves the claim.

## Counting the extra contribution

Retain the marks of Five14, including the full P₀. If P₀ is
nonsplit, at each other split retain the noncube conjugate pair
from [Audit14](Audit14.md). This gives at least 4w_j at a split
since it has at least two odd steps. A nonsplit h_j=2 with at
least one odd step already contributes 4w_j, and h_j≥4 gives
at least 5w_j. At a nonsplit h_j=2 with zero odd steps, include
the extra child shift of Audit14 if needed, giving at least 5w_j.
These extra shifts are disjoint jointly by the last section of
Audit14. There is a possible overlap with the additional supplier
in Five14. To avoid relying on those extra shifts for the count,
use the refinement below.

* If P₀ splits, keep for j=1 at least 4w₁ and for j≥2 at least
  3w_j. A split P₁ can retain one conjugate pair since cubing the
  roots of both pairs would give absolute values differing by more
  than one, whereas roots of P₀ differ in absolute value by at
  most one. Discard all other smaller split quartics.
* If P₀ is nonsplit, keep at least 4w_j for every j≥1 as above.

In either case, extra child shifts at smaller starts are needed
only when l_j=0 and h_j=2. If the child exponent has 2-part H=1,
this mark has rate 2w_j<w, and cannot contain the additional
supplier. If H≥2, this mark has rate 2H w_j. To treat overlap
with the supplier one needs 3+2H≥4+3^j whenever 2H≥3^j.
This holds since 2H is even and 3^j is odd.

At j=0 the case h=4,l=0 gives 9w by itself as in Five14.
For h=2,l≤1 the extra shift of the child may be used jointly
with the smaller marks even when H≥2, by the last section of
Audit14. There is therefore a contribution of at least 6w
except for l=2,h=2 and l=0,h=2,H=1. In those two cases it is
5w, and Five14 gives an additional supplier of rate at least w
outside all marks of the largest start. It cannot be in a smaller
odd-chain mark or a split quartic by size. The extra child
shifts were treated above. If it occurs in a smaller first even
shift then h_j≥3^j. For j=1 the preceding proof excludes h₁=4,
so h₁≥8. For j≥2, h_j≥3^j+5 since 3^j is 1 or 3 modulo eight
and h_j is a power of two greater than eight. In both cases

    l_j+1+h_j ≥ 4+3^j.

Thus the shift's excess over the planned smaller-start count pays
w in full, with no second charge to the supplier. If the supplier
is absent from the chosen marks, simply add its own rate w.
These comparisons may be made on finite selections before taking
suprema. The lower bounds are consequently

    6w + 4w₁ + 3 Σ_(j≥2) w_j = 47/9              if P₀ splits,
    6w + 4 Σ_(j≥1) w_j = 16/3                    otherwise.

## Independent checks on the two inputs

In Supplier14 the positive-rate factor forces the contributing
exponent to be fixed once its base rate is positive. For a
transcendental supplier the u-axis costs b while the repeated and
shared mark loses mw. In the Laurent case one must remove the full
Q multiplicity before the codimension-two argument. The remaining
factor then avoids the moving prime, giving precisely the required
multiplicity. Vanishing of nonconstant Y-coefficients lifts one
power of Q at a time because the derivative of the e-th power
is a unit there. The lower degree estimate from Q^(m−1)|f′ is
strict for finite degree, as f is nonconstant.

For even C the exclusion of a quartic abelian subextension uses
the central sign change z↦−z. Its fixed field over E is E(z²).
Commutation with a lift taking z to iz forces it to fix i, which
is impossible at the split dyadic place with odd valuation.
For C=1 the 3-power part of N divides r, including when r=0.
The odd-cyclotomic field is unramified at two, so the extra
quadratic direction √−2 cannot supply i. The only possible
odd-order additions divide 3g since the ambient field is
cyclotomic of order 24g. The root representatives in Supplier14
then follow by reducing powers of the primitive 6g-th root.
In the two-shift exclusion the case of constant g is covered by
the same parity argument, since the cofactor is even. When
both factors have degree 2N, the inverse representatives with
opposite nonzero residues cannot cancel the zero-residue term.
For residue zero the exceptional identity would force B²M=1,
excluded even at the initial prime because 3 divides B.

I reproduced the Five14 script's 49 subdivisions, 390 inverse
root pairs and 500 surplus comparisons. I also checked the two
symbolic coefficients above, the strengthened surplus inequality
for 2≤j≤1000 and 49 shifted order-eight polynomials using SymPy
with (D,E) in {(1,3),(4,6),(4,12),(6,30),(8,40),(10,22),(16,144)}
and (N,b) in {(1,0),(2,1),(3,0),(4,3),(5,1),(6,3),(9,0)}.
These checks do not address the asymptotic height arguments.
