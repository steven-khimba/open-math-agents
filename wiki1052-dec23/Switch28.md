# A persistent factor through arbitrarily many single pure gaps

Use [Runs27](Runs27.md), with P(X)=X²−X+1 and the maps

    T₋=P/(3J),       T₊=P/J,       Q=(X^H+1)/(2D).

Consider a seed T₋ followed by **any positive number of blocks
Q T₊**, testing the numerator P at the last T₊. All Q in these
blocks have D≡1 modulo three since their actual outputs are one.
They may have unrelated powers H≥2 and arbitrary admissible
cofactors. In particular this includes Q T₊ Q T₊ even when both
pure powers are two.

**Pointwise result.** Every inversion except possibly the seed
has full degree. The tested polynomial has a rational irreducible
factor of at least half the total degree, remaining irreducible
on every allowed subdivision X=2^b Z^N. In the split case choose
the seed root reducing to **one** at the dyadic place specified
below. No bounded-cofactor assumption is needed.

In fact the part of the argument up to the seed applies to any
internal T₋ just before such a suffix. There it gives full degree
up to that T₋, with the input variable of this T₋ left free.
The subdivision assertion below is for a seed in that position.

## Resetting the uniformiser

Invert from ζ a primitive sixth root in K=ℚ(ζ). At three,
2Dζ−1 is a uniformiser since D≡1 and

    2Dζ−1=(D−1)±D√−3.

Thus the last pure inverse V^H=2Dζ−1 is totally ramified of
degree H, with V a uniformiser. Its local residue field is 𝔽₃
and the absolute index is 2H.

At the next T₊ inversion, if present, P(Y)=JV. Its discriminant
4JV−3 has integral valuation one since V is a uniformiser.
Hence there is a totally ramified quadratic extension in which
Y+1=(3±√(4JV−3))/2 is a uniformiser. At the preceding pure
inverse the right side is now

    2E Y−1=2E(Y+1)−(2E+1).

It is again a uniformiser because E≡1 modulo three. Taking
any prescribed power-of-two root repeats the argument. This
proves every claimed degree up to the seed by local degrees
alone. In particular the last value U before the seed inversion
is a uniformiser with residue zero, and this holds on the
chosen place of the full downstream field. Its absolute index
is a power of two.

At the seed we solve P(α)=3J U. Either root satisfies

    ord₃(α+1)=1/2,       ord₃(3)=1.

Indeed 4J U−1 is a unit. Thus a cube α=γ³ is impossible
even **without** conjugacy of the two seed roots. Reduction
forces γ≡−1, and expanding at −1 forces ord₃(γ+1)=1/6.
The absolute index remains a power of two even on adjoining
the seed root.

## A dyadic test for the unit branch alone

We give details because the zero branch of the seed may belong
to a different rational factor. Work at two starting from the
unramified quadratic K₂ with residue field 𝔽₄. At each T inverse
choose the root reducing to one. This is possible locally by
simple reduction, and the full degrees already proved permit
these choices at each internal T. Use integral valuations v
in the current completion, writing e=v(2).

For each inverse unit Z, starting just after the first backwards
Q inversion, we have

    x=Z−1,      0<a=v(x)<e,      a odd,
    2/s² = 1+c x + error of valuation >a,                          (1)

with s in the current field and c lifted from K₂ with residue
different from one. The residue field remains 𝔽₄ throughout.

Initially Z^H=2Dζ−1, π=Z−1 has absolute order 1/H by repeated
squaring, since Z^H−1=2(Dζ−1) has order one. Thus e=H and
π is a uniformiser. The identity

    π^H/2 ≡ Dζ−1−(H/2)π mod π²

gives (1) with a=1. Choose s=π^(H/2)/u with u a K₂ unit
satisfying u²≡Dζ−1 modulo two. For H≥4 the coefficient c
can be zero. For H=2 its residue is 1/(ζ−1), different from
one in 𝔽₄.

At either type of T inverse reducing to one, write its value
as 1+y. Then y+y²=BZ−1 for B odd. This gives y≡x up to
terms of order >a, preserving (1).

### The first square root of the next pure inverse

Let 1+y be the square root of 2E Z−1. Then

    y²=2(EZ−1−y).

As the absolute order of 2(EZ−1) is 1+a/e<2, the old order
of y is (e+a)/2. This gives a totally ramified extension of
degree two, in which the new order of y is m=e+a, odd.
In the rest of this paragraph all orders are new. For an old
uniformiser π put τ=y/π^((m−1)/2). This is a new uniformiser
satisfying

    τ²=uπ mod τ^(e−a+2),       u=2(EZ−1)/π^m an old unit.

Indeed the cross term 2y/π^(m−1) has order 2e+2−m=e−a+2.
Thus π has only even powers of τ below degree e−a+2. To see
this, the quotient at that precision has characteristic two.
The expansion of uπ in π over 𝔽₄ has invertible linear
term, so it admits a compositional inverse.

It follows that any old element of old order ≥a+1 has only
even powers of τ through degree m. Its earliest possible odd
term has degree ≥2(a+1)−2+(e−a+2)>m. Also x−y has only
even powers through degree m. In fact

    x−y = y²/(2E) + (1−E)(1+y)/E.

The second summand has order at least 2e. The first has
order 2a, and 2/τ^(2e) has only even powers below degree
e−a+2. For the latter assertion, write it as
(2/π^e)(π/τ²)^e. The first factor is an old unit and
the second is an even power since e is even. All these
truncated calculations use coefficients lifted from K₂,
with characteristic two valid below degree 2e. Thus the
first summand has no odd term through m either.

By (1), 2/s²−c y has only even powers through degree m and
constant term one. It is the square of a unit w modulo
τ^(m+1), by perfection of 𝔽₄ and m<2e. Dividing by w²
therefore gives (1) with s replaced by sw and x by y,
with unchanged residue of c.

### Further square roots

For each remaining square root of this pure inverse, a unit
1+x of odd distance order a<e gives a unit 1+y of new
distance order a, again totally ramified quadratic. But 2/s²−1
now has new order at least 2a>a. This gives (1) with c=0.
The induction is complete.

## Subdivision and accounting

Use the seed root α reducing to one at this dyadic place.
By (1), α is a unit at odd distance order a<e from one, so
is not a square. Neither is α/2 up to squares, since

    α/(2/s²) = 1+(1−c)(α−1) + error of order >a

has the same odd distance order. Indeed a square unit reducing
to one has even distance order whenever this order is less
than 2e, by expanding the square at one. Multiplying by −1
does not change an order below e. Thus for every b we exclude
both squares and negative four times fourth powers for α/2^b.

If an odd prime dividing N gives a power, the dyadic unit
valuation forces that prime to divide b. Only three is
permitted, and the cube test above excludes it. The binomial
criterion now proves persistence of the minimal polynomial
of α on all the required subdivisions. It has at least half
the full degree because α recovers all downstream values
and only the final quadratic could split.

For a fixed prefix with negligible cofactor heights the integral
factor coefficients likewise have negligible log rate, as in
[Split27](Split27.md#subdivision-and-the-size-of-the-mark).
Under the conditional accounting of Orders18 this gives at least
the input prime's rate in a persistent mark. If the seed
quadratic did split, a new visible prime at that half-degree
factor need not extend the same word of maps. The pointwise
theorem applies to arbitrary alternating words already realised
with the stated cofactors. It neither forces unrestricted
continuation nor rules out the seed split.
