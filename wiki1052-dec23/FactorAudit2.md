# Second audit of the reciprocal and fixed-factor bounds

**Verdict.** I found no fatal gap in [ReciprocalStripCase](ReciprocalStripCase.md)
or [FactorStrip](FactorStrip.md), assuming the strip argument as
reviewed in [StripAuditIndependent](StripAuditIndependent.md).
The discriminant and fixed-curve arguments resolve the reciprocal
cases left open in my earlier review. This is a written audit.
In particular the bound outside the first k is for each fixed k
along log₂ n=3a+o(a). It gives no uniform error for growing k.

## Single child

The rational root test works in the ultraproduct even with a
moving rational polynomial of bounded degree. Clear the finitely
many coefficient denominators and remove powers of the variable.
The two remaining extreme coefficients bound both entries of a
nonzero rational root by 2^o(a). Thus K is relatively algebraically
closed in the ambient field, hence in the function field. In
characteristic zero this gives geometric integrality. The rational
monic normalisation of P₀ follows separately from its fixed
algebraic roots and the fact that a rational sequence algebraic
over the constant rationals takes a fixed rational value along
the ultrafilter.

I checked the local discriminant estimate particularly for vertical
tangencies. For a branch with 1≤k<e the slack in the displayed
comparison is

    k(e−1) − (e−1) − k(k−1) = (k−1)(e−k−1) ≥ 0.

For k=e the degree-e term in the local parameter is shared by
all e conjugates. This gives slack zero or better even when the
coefficient vanishes. At the translated child centre the order m
forces every root to have order at least one in the base parameter.
Otherwise the monic term has uniquely lowest order. At a root of
A, order greater than one is impossible for a vanishing branch
because the constant coefficient has exactly the full local order.
Thus the two uses of k go in the correct directions. For distinct
branches the ordered cross terms have contribution at least
2 min(k_i e_j,k_j e_i). The centres used for subtraction are
disjoint since the single child point is positive and the roots
of A avoid the positive axis.

For deg A=γd′, n=d′mz and τ=1/d′ the resulting deficit satisfies

    Δ ≥ m²(1−d′z(1−z/γ)) > 0.

The finite ramification is at most m−Δ. In characteristic zero
[Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B)
gives the exact finite ramification 2g+m−2+s with s the number
of geometric points above infinity. Hence 2g+s≤1 and Δ=1.
The unique geometric point is rational and the
[genus-zero criterion](https://stacks.math.columbia.edu/tag/0C6L)
provides the polynomial parameter. The parity step also checks
out since Σ r²≡n modulo two. For even m the polynomial B has
odd degree, so at one of its real zeros the value of A is
nonpositive. For odd m the polynomial A itself takes the child
value. On the interval back to the original point one takes
the last crossing of that value. Polynomial continuity over the
real closure yields the prohibited zero of B. This handles both
parities without assuming a real branch of Z over the entire
positive axis.

## Several children

The key additional constraint is the use of the **smaller**
argument x in G(x)=G(2^k x). Each nonconstant coefficient
retains its binary valuation. Thus two least valuations can
coincide only for finitely many valuations of x. The odd
denominator parts agree by monicity at odd primes. This produces
a fixed integer c and a fixed curve with coordinates D,1/D,B.
The diagonal D=1 is immaterial as k tends to infinity.
[Siegel's theorem](https://arxiv.org/abs/0907.2097) applies to
this fixed curve after passing to an irreducible component.
The two missing places are forced by D and its inverse. Any
singular points may be discarded, since there are finitely many.

I tested the potentially problematic case of a nonmonotone G
with two distinct positive arguments. As x/y tends to zero,
equality excludes y tending to infinity by leading growth and
excludes y tending to zero by the first nonconstant term at
zero. Thus B(L) grows like L^e and its least exponent is zero
by oddness. The limit r is rational. The algebraic integer
argument uses the monic polynomial obtained from the scaled G
by subtracting its constant term. It gives u r^(d/H) integral.
The strict distance bound r<2ρ and integrality imply r is a
power of two, since writing r=2^j v with v odd rational first
forces v integral and then forces 2^j≥ρ. The real part of each
1/(r−α) is positive even for r=ρ since no α is positive.
Consequently the inverse estimate at r is valid.

The ensuing reflection is a polynomial identity by infinitely
many distinct x. A positive unit slope is excluded by periodicity.
Oddness gives B=1+2^k exactly. No proper perfect power is possible
for k>3 by the difference-of-powers arguments in the draft.
All h_i must therefore equal H. Reflection limits the root set
to two points, giving dmz≤2Hm. Since the q_i are distinct primes,
z≥Στ_i≥2H/d. Equality makes the quotient by q₁q₂ a small positive
integer, so Z belongs to K[T]. The linear minimal relation has
the wrong sign. This works even when the auxiliary d is not the
least common denominator.

## Fixed factors and tail

Distinct primitive factors stay coprime at the growing prime
because their pairwise resultants are fixed nonzero integers.
After enlarging the weight group, the refined factor has rate
γ≤β and z≤γ. Strict failure for β implies strict failure for γ.
Since the first ideal contributes deg A roots, its cost coefficient
is γ whereas the normalised sum of orders divides by d. The
complementary inequality therefore reads

    (γ−z)m ≤ γm−D₀,

as claimed. The endpoint z=γ instead uses one child jet.
The bounded-degree factorisation specialisation over K is valid
by specialising finitely many coefficients simultaneously,
retaining nonzero leading terms. If rotating the roots forces
A=A₁(T^H), irreducibility descends to A₁. Restarting with T^H
keeps the normalised factor rate γ, even when T^H differs from
2^floor(a/d′) by a bounded binary power. The new child's exponent
is one and its positive fibre remains disjoint from the roots.

Finally the same factor can occur in multiple seed groups. The
weighted Cauchy bound correctly counts β_i **with repetitions**.
For D=1 there are at most k groups, so x−x²/k≤1−1/k for k≥2
and 0≤x≤1. For D=3 with s=0 the maximum factor rate is 2/3,
and for D=4 with s=2 it is 1/2. Their individual bounds and
the stated first-three and first-four consequences follow.
No restriction on the total number of seed factors enters.
