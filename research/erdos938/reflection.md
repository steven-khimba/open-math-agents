# Reflection symmetry on the smallest remaining covers

Use the notation and homogeneous abc assumption of [covers.md](covers.md).
Let a Laurent branch Q(v) supply infinitely many intruders. Suppose there
is a nonzero complex λ with Q(λ/v)=Q(v). Then the degree d of the
odd-multiplicity part of W cannot be four. Together with the earlier
exclusions this forces d≥6 for such a branch. No reflection is assumed
for a general algebraic relation.

## Reduction of the reflection

Let e be the gcd of the nonzero exponents occurring in Q. It divides
2n=46m. Put g=gcd(m,e). Replacing v by the new variable v^g reduces m
to m/g and d to d/g, since nonzero roots split into g distinct preimages
with unchanged multiplicity. The new parameter runs through a subsequence
of the reduced orbit, which suffices for the earlier d=0,2 arguments.
An odd d/g is impossible by parity of the total degree. Thus if d=4
then g=1. In particular e divides 46 and also 4 by the same splitting
argument, so e=1 or 2.

Comparing coefficients of opposite exponents shows that λ^e lies in
K=ℚ(√23) by Bézout. Comparing extreme terms gives

    λ^(46m) = η^(−46(2k₀+1)).

Thus λ^e is a unit of K, hence ±η^j. Comparing absolute values shows
m divides e(2k₀+1), so m divides 2k₀+1. Write q=(2k₀+1)/m, which is odd,
as is m. For e=2 the exponent 23m is odd, so λ² is positive. Consequently
in either case λ=±η^(−q).

Put u=cη^((q−1)/2) v, so that x=(u^n+(2/u)^n)/2^((n+1)/2) and the
reflection becomes u↦±2/u. Here n=23m is odd. With the positive sign
take t=(u+2/u)/2, and with the negative sign take t=i(u−2/u)/2 where
i²=−1. In either case Q is a polynomial in t, by pairing opposite
Laurent powers and using the recurrence for their symmetric sums.
In the positive case its coefficients are rational since t and Q take
rational values on the orbit. In the negative case t belongs to
√(−23)·ℚ on the orbit, so Q is a rational polynomial in t/√(−23).
Both conclusions follow by interpolation. We have respectively

    x²=P_n(t)²,      x²=2−P_n(t)²,

the latter by replacing u with iu. Accordingly let R=Q or R=−Q.
In both cases R−P_n² has degree at most n, by the interval bound.

## Counting the odd roots after projection

The degree-two map to t has branch values ±√2. They are conjugate over
either coefficient field (ℚ or ℚ(√−23)), so their multiplicities in R
are equal. Every other root has two distinct preimages, necessarily of
multiplicity at least two by the cover argument. Since d=4, exactly two
of these other roots have odd multiplicity. Their monic quadratic is
D=(t−h)²−z. In the positive case h,z are rational. In the negative case
the two roots divided by √(−23) form a Galois-stable pair over ℚ because
the excluded branch values after this scaling also form a rational pair.
Thus h belongs to √(−23)·ℚ and z is rational.

Removing D³ and possibly one factor t²−2 leaves only even multiplicities.
Hence R=A²D³ or R=(t²−2)A²D³ with polynomial A over ℂ. The latter is
impossible by [the derivative argument](shifted.md). In the former the
same note forces h=0, z=1 and n=4k+3. The sign-normalised polynomial part
A is unique, with only even powers of t²−1 by [centred.md](centred.md).

For the negative reflection put t₀=(u+2/u)/2. Since t²−1=−(t₀²−1),
the sign change in Q=−R cancels that of D³ and A(t)=A(t₀). Thus both
cases give exactly the same integer test on t₀=P_(q+2l)(5) for large l.
Only n=7 or 15 can work, whereas n is divisible by 23. This contradiction
excludes d=4.

This does not exclude the known constructions. Expressing their parameter
on these covers introduces additional powers of the orbit variable, so
the degree of their odd part on the cover exceeds four.

## It suffices to reflect the four odd roots

In fact it is enough that the set of four odd-multiplicity roots is
stable under v↦λ/v for any complex λ≠0. Choose μ²=λ, put v=μY and
make W,F,D monic in Y. Denote the normalised F,D by A,B. Then
Y⁴B(1/Y)=B(0)B(Y), with B(0)=±1. Write

    Σ g_j T^j = (B(T)/B(0))^(−3/2),      f=deg A=2n−6.

Since the normalised reciprocal of B equals B, the two gaps give

    A_j=A_0 g_j,       A_(f−j)=g_j       (0≤j≤n−1).

The overlap reflects the five indices n−5 through n−1 into one another.
Not all five g_j can vanish. Indeed differentiating the generating
function gives 2B g′+3B′g=0. In degree j−1, j≥4, the coefficient of
g_(j−4) is 2(j−4)+12=2j+4, and all other terms involve g_(j−3)
through g_j. Four consecutive zero coefficients at positive indices
would therefore propagate backwards to g_0=0, impossible. Applying
the two overlap equalities twice gives A_0²=1. Since the two ranges
cover all coefficients, Y^f A(1/Y)=A_0 A(Y).

It follows that the normalised W reverses with sign B(0), so that
Q(λ/v)=B(0) Q(v). The negative sign is impossible. Indeed if B(0)=−1,
both Y=1 and Y=−1 are roots of B. The leading-term comparison now gives
λ^(46m)=−η^(−46(2k₀+1)). As before λ^e lies in K (the coefficient ratios
acquire only a minus sign), and e divides 4 and 46m. The earlier reduction
still gives gcd(e,m)=1 without any symmetry assumption, so e=1 or 2.
For e=1 the power is even, impossible in a real field. For e=2 the
Laurent polynomial Q is even and its odd roots occur in opposite pairs.
Write the four distinct roots as α,−α,β,−β. Choose instead the reflection
parameter λ₁=αβ. This pairs α with β and −α with −β. On scaling by
a square root of λ₁ the product of the four scaled roots is now
α²β²/λ₁²=1. The preceding coefficient argument with this new parameter
therefore gives Q(λ₁/v)=Q(v), already excluded above.

Thus any remaining branch with d=4 has four odd roots admitting no
pairing by common product, even over ℂ.
