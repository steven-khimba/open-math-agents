# A persistent half-degree factor if the adjacent quadratic splits

Use [Orders18](Orders18.md) and the mixed endpoint of
[Local26](Local26.md). Suppose the last two maps are T followed by
Q, where T is **internal**, so a nonempty prefix ending in a pure
map precedes it. Write

    P(X)=X²−X+1,     T(X)=P(X)/(3J),     Q(X)=(X^H+1)/(2D),
    F=Q ∘ T ∘ G,    ζ=ζ₆,    K=ℚ(ζ),     V^H=2Dζ−1.

Here G includes the seed, H≥2 is a power of two, D≡J≡1 modulo
three and the admissible cofactors and residues are as in Orders18.
Suppose the actual equation P(Y)=3JV **splits over K(V)**.

**Conclusion.** The polynomial P(F(X)) has a rational irreducible
factor of degree deg F, half the total, remaining irreducible on
all the substitutions X=2^b Z^N allowed in Orders18. This is a
pointwise algebraic assertion. Under the conditional accounting of
Orders18 it therefore supplies a mark of the current input rate,
even if the adjacent obstruction is genuine. It does not show
that a visible prime taking this half gives a new map of the
original pure or mixed form.

## Choosing the sign at three

The extension K(V)/K has degree H by the uniformiser test at
three in Local26. At this place the residue field is 𝔽₃ and
the absolute index is 2H. The two possible Y are

    (1 ± √−3 √(1−4JV))/2.

Both reduce to −1 at three. Their deviations from −1 have
absolute 3-order 1/2 and opposite leading coefficients. At two
there is just one place of K(V), with index H and residue field
𝔽₄, since V−1 has order 1/H. The Y reduce respectively to
one and zero there.

Let S be the nearest earlier quadratic, possibly the seed.
Between S and the split T lies a nonempty string of pure maps.
For H=2 choose the Y reducing to one at two. For H≥4 choose
the sign as follows. Invert this string at three along the actual
residues. Each inverse Z^h=2EU−1 has both simple lifts of the
residues ±1, since the actual output has residue E. The
deviation from the corresponding integer sign keeps order
1/2 and is multiplied in leading term by a fixed unit, by
the derivative of the pure map. Thus the resulting argument
U of the S inversion has U−1 of order 1/2, with opposite
leading coefficients between the two initial choices. For
S(X)=P(X)/(3J₀), the two values of 1−4J₀U also have order
1/2 and opposite leading coefficients. Their integral valuations
are H, even, so exactly one is a local square. Choose that sign.

We will prove below that every pure inversion has full degree
at a suitable dyadic place. Thus each stated local choice at
three for a pure inverse is available globally. The two
inductions can be interleaved from the endpoint backwards.

## All earlier quadratic inversions

For S itself change the last pure inverse at three to the
opposite residue, giving U≡−1. Then 1−4J₀U reduces to −1
and is nonsquare. As −3 is square this proves full global
degree at S.

For any quadratic earlier than S, use the norm to the field
of the inverse root W of S, exactly as in Local26. Assuming
full downstream degrees, a split would make

    M(C−W)

a square, where M is nonzero rational and C is rational,
integral at three and congruent to the actual input −1 of S.
Indeed if R is the intervening composition ending just before
S and the quadratic being tested has cofactor J₁, then
C=R(1/(4J₁)) and M=(−12J₁)^deg(R)/lc(R).

Use the actual-residue lifts again. If 1−4J₀U is locally square,
both images W±=(1±√−3 √(1−4J₀U))/2 are available over the
same completion of K(V). They differ from 1/2 by terms of
order 3/4, whereas C−1/2 has order at least one. Hence
(C−W+)/(C−W−) reduces to −1 in 𝔽₃, impossible for two squares
after the same multiplier. Otherwise H=2, and the extension
to W is unramified quadratic since the radicand has even
integral valuation. The absolute index remains four, so
M(C−W) has odd integral valuation, also impossible.

## Dyadic propagation when the chosen Y reduces to zero

For a unit Y use the original argument of Orders18, taking
the unit branch at every intermediate quadratic. For a
nonunit Y we have H≥4. The following more precise expansion
replaces the denominator test. Normalise the valuation of
each local field to have value group ℤ. Write e=v(2) and
π for a uniformiser. Coefficients in expansions are lifted
from the fixed unramified quadratic field at two. We will
keep a unit Z with

    Z−1 = c π^a + c′ π^(a+1) mod π^(a+2),
    c,c′ units,       a even,      a≥4,      e−a≥4.                (1)

The first pure inversion of degree h from the nonunit Y
will give (e,a)=(hH,H). Subsequent pure inversions send
(e,a) to (he,e+a). At an intermediate quadratic the unit
branch keeps (1). Indeed for the root 1+x the equation is
x+x²=3J₁Z−1 and both displayed terms survive. The root
reducing to zero has the same two nonzero terms up to sign.

### One square root

Suppose in the current field an odd unit radicand A has

    v(A−x₀²)=m odd,     1<m<2e,
    x₀=1+cπ^j,         2j=m−1,     c a unit.

Write B=2e+2−m. Assume B≥4 and 2j−2+B>m. The inverse has
degree two, and in the extension Z=√A satisfies (1) with
new e equal to 2e and a=m−1, provided the indicated margins
hold. To see the degree, any square y² with y−x₀ of order
less than e has even difference order from x₀², and otherwise
the difference order is at least 2e. The same calculation in
the extension gives the old order m/2 for Z−x₀, proving total
ramification and giving a new uniformiser

    τ=(Z−x₀)/π^((m−1)/2).

In the new valuation τ²=uπ modulo τ^B, where
u=(A−x₀²)/π^m is an old unit. Indeed the cross term has
order 2e+1−(m−1)=B. Consequently π has an expansion
with only even powers of τ below B. For precision, modulo
τ^B the ring has characteristic two, the old unit expands
in π over 𝔽₄, and the series uπ has invertible linear
term, so it admits a compositional inverse. Hence cπ^j
has no odd term through degree m, since the earliest
possible one has degree at least 2j−2+B. The term
π^((m−1)/2) τ has order m, giving both nonzero coefficients
in Z−1. Also in the new field 2 divided by τ^(2e) has
no linear term in τ, since 2/π^e is an old unit and π/τ²
has no such term. This last assertion persists if the
uniformiser changes since 2e is even.

### Initial and subsequent radicands

Initially take π=V−1, e=H. Here

    π^H/2 ≡ Dζ−1 mod π²,

by the binomial theorem since H≥4 is a power of two.
Also v(Y)=1 by P(Y)=3JV. Thus A=2EY−1 differs from
1 first at order H with a nonzero next coefficient at H+1.
For the first square root use j=H/2 and choose c so c² matches
the leading coefficient, possible over 𝔽₄. The cross term
2cπ^j has order H+j>H+1. Therefore m=H+1.

Once (1) holds, the next radical is either Z itself for
further square roots in the same pure inversion, or
2EZ−1 starting the next pure inversion. In the first case
A−1 has the two nonzero terms at a,a+1. In the second
case they occur at e+a,e+a+1 since 2/π^e has no linear
term and E is odd. Write a₀ for a or e+a respectively.
Take j=a₀/2 and match the leading coefficient as before.
The cross term has order e+j>a₀+1 because 2e−a₀≥4.
Thus m=a₀+1. In all applications B=2e+1−a₀≥5 and
2j−2+B=2e−1>m. The margins for (1) follow as well.
This proves all stated degree and propagation claims.

## Subdivision and the size of the mark

Let α be the inverse root after the seed quadratic. It recovers
every downstream value, including V and ζ. The tower now has
degree 2H deg G=deg F over ℚ, giving the asserted factor.

For the nonunit construction use the dyadic seed root reducing
to zero. After removing its even power of the uniformiser,
α has a unit part with a nonzero linear term. Dividing by 2^b
preserves this property since the normalised unit of 2 has
no linear term. Thus α/2^b cannot be a square or a negative
four times a fourth power, since every square unit and −1
have zero linear term. For the original unit construction
the odd valuation argument of Orders18 applies directly.

The other seed root is a unit at the same place. Any odd
prime l dividing N for which α/2^b is an l-th power must
therefore divide b since the absolute dyadic index is a
power of two. By the subdivision condition only three remains.
Exactly as in Orders18, let γ³=α if a cube exists. In the
quadratic extension over the first row field the conjugate of
α is 1−α. Both reduce to −1 at three by the inverse equations.
The relative trace s and norm v of γ then reduce to one and
s³−1=3sv, forcing the order of s−1 to be 1/3, impossible
since the absolute index at three is a power of two. All fields
are built from quadratic extensions, and the seed remains
quadratic by the proof above. The binomial criterion now gives
the stated persistence.

For fixed map degrees and cofactors of negligible log rate,
the primitive integral factor has coefficients of negligible
log rate too. Clear denominators in the full polynomial,
bound its roots by one plus the maximum ratio to the leading
coefficient, and use that the integral factor's leading
coefficient divides that of the cleared polynomial. At the
actual positive binary input its log rate is therefore exactly
the degree times the input rate. Denominators in the displayed
maps cost negligible rate. This factor is coprime to the
current prime input of P apart from the cleared denominators,
since P(x)≡1 modulo x. Thus the usual persistent-mark argument
gives the half-rate charge or a distinct prime of that rate,
under the same conditional inputs as Orders18.

In particular the extra mark is as large as the current prime.
Nothing here identifies its own successor marks with the maps
of Orders18. An iteration through that new factor, or exclusion
of the original split, would require a further argument.
