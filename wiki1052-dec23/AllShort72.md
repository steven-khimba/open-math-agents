# The short leg cannot take the whole output

In the single-product setting x=1/2, w=q=0 we have

    0<c<1/2.

Use [Sum71](Sum71.md) for positivity. Suppose c=1/2, so a,M
are small. Write H₀=A/a, u=T² λ/Q as in [First72](First72.md).
Both H₀ and K are small by Distance66 and k≤d=0. Thus

    u r²−H₀ P r+K P²=H₀ T/Q.                             (1)

Let X=r/P. Its distance from a positive real root ξ of
u y²−H₀ y+K is of upper height −1/2, and −1 for distinct
roots. Indeed a negative discriminant bounded away from zero
on the exponential scale contradicts (1). For distinct roots
their separation has log o(H) by rational separation applied
to the discriminant. All the roots have size 2^o(H) and are
positive. Choose the closer root.

Use Y=R/(aP), Z=S/m. Directly from Sum71,

    Y=T λ X²/Q + O(2^{(−1+o(1))H}),
    Z=T' X/(Q I) + O(2^{(−1/2+o(1))H}).

Hence Y and Z approximate respectively
Y*=T λ ξ²/Q and Z*=T' ξ/(Q I) to exponent at least 1/2.
A rational ξ would be small by the rational root theorem.
This is impossible: Z has a first reverse jump of size
strictly below 1/4 or no first jump by First72. In the first
case the small rational prefix must equal Z* and its tail is
too large. In the second, truncating before a sufficiently
early jump gives the rational separation contradiction of
Sum71. Thus ξ is irrational. Both comparison values are
quadratic irrational, since ξ² is affine in ξ with nonzero
slope. In particular

    Y* = h Z* + j,

with h nonzero and both coefficients small rationals.

## Two prefixes at the same cut

Here all multipliers on the long leg and all extras on the
short leg are small. Read Y forward through the long extras
and Z backwards through the short multipliers. Both lists
have mass 1/2 and the nested prefix property of Sum71.
Fix a dyadic t<1/4, say t=1/8. In either list take the first
jump f≥t with preceding mass p≤t. It exists by the cut bound.
The prefix approximates its comparison value to exponent
min(p+f,1/2). Substitution into the quadratic polynomial of
that value gives a nonzero rational of denominator height
at most 2p and absolute upper height −min(p+f,1/2).
Consequently p=f=t in both lists. The same argument excludes
a first positive jump of any size with preceding mass zero.

Let the two prefixes be B/N and C/J including all small
scalings. Their denominators have height t even in lowest
terms. For the long prefix the numerator is a partial path
offset up to small factors; its gcd with the prefix extras
divides the prefix multiplier times the next entering payment
by the composition equation. That payment is on a different
base from all preceding rows, and the multiplier is small.
For the short prefix the analogous gcd divides the small
suffix extra product times the payment entering the suffix.
Any copies of that prime among the suffix multipliers are
unselected internal payments and divide the small defect T'.

At a good cut tending to t from below write U,V for the exact
entering and leaving products. Both have height t and V−U
is a positive small integer. The prefix products are contained
in U,V respectively up to small factors, since their substantial
constituents have limiting weights strictly below t and cross
the cut. As in Sum71 pass to finite sublists then bound the
vanishing tail. Thus N/U and J/V are small rationals, and
gcd(N,J) is small. The difference B/N−h C/J−j cannot vanish
since the reduced denominators have positive height and small
gcd. But its upper height is −2t, so

    Z₁=B J−h C N−j N J

is a nonzero small rational. Multiply by U/N and reduce modulo J.
Since V/J is small, this yields

    (U/N) Z₁ ≡ h C (V−U)    modulo J

up to small denominators. Therefore C/J is within upper height
−t of a small rational: subtract the displayed small residue
divided by h(V−U) from C, then divide by J. The resulting
quotient has small denominator and absolute upper height zero.

This is impossible by truncating earlier inside the short
prefix. There is a jump with preceding mass l and size g
with l+g<t since there is no first positive jump. The earlier
prefix would be at nonzero distance of height −l−g from a
small rational despite denominator height at most l.
This proves the assertion.
