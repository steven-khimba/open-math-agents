# The first even shifts cost at least eleven thirds in tight radical

Use the hypotheses and conditional height and field arguments of
[OddChain13](OddChain13.md) with Δ=0. Thus a is odd, ν₃(a) tends
to infinity, the least prime divisor other than 3 tends to infinity
if present, and R is the bounded limiting ratio log₂ rad(n)/a.
Then

    R ≥ 11/3.                                                       (1)

The proof concerns the first even exponent reached from each
binary factor. It uses no assumption on that exponent's odd part,
nor on any later exponent. The geometric inputs remain conditional.

## Additional multipliers of three are unavailable on the first step

Write x=2^(a/3^(j+1)), w=2/3^(j+1), P(X)=X²−X+1.
Each start gives a prime q₀=P(x)/B₀ of rate w, and an odd
chain as in OddChain13. Since x≡−1 modulo 3 we have ν₃(P(x))=1.
Every prime divisor other than 3 is 1 modulo 3, by order six.
Thus B₀≡3 modulo 9 and q₀≡1 modulo 3. If this exponent is
odd, the next visible prime q₁ has

    q₁=(x²−x+C)/B,      C=1+B₀,      B=B₀(q₀+1)/q₁.

Hence C≡1 modulo 3 and ν₃(B)=1. These last two properties
also hold at the initial step with C=1 and B=B₀.

At the first even exponent let h denote its exponent 2-part.
The extra shift is

    A(X)=(X²−X+C)^h+B^h.

For either of the first two positions this polynomial is
irreducible over the rationals. For ζ primitive of order 2h,
a root recovers ζ and its quadratic over ℚ(ζ) has discriminant
1−4C+4Bζ. The absolute norm is (4C−1)^h+(4B)^h, nonsquare
for h≥4 by the fourth-power descent used in [Thirds13](Thirds13.md).
For h=2 a square discriminant in the Gaussian field would give
a Gaussian integer root u+iv by integrality. Then

    C=v²−u²+u,       ±B=v(2u−1).

Modulo 3 either v vanishes or u≡−1. Since C≡1 either condition
forces the other, contradicting ν₃(B)=1. This latter test also
applies at any later step with ν₃(B)=1.

## Comparing starts without irreducibility on subdivisions

Take two first-even shifts at distinct starts, the smaller-rate
variable Z and the larger-rate variable Z^m with m a positive
power of three greater than one. At any root z of an even shift
write s=ν₂(B)=ν₂(C). Then z(z−1)=Bζ−C has valuation s+1/h,
as C/B is an odd 2-adic unit. The roots therefore separate into
two nonempty types reducing to zero and one. Their respective
orders ν₂(z) and ν₂(z−1) are s+1/h. This uses the two simple
lifts of 0 and 1 modulo the maximal ideal.

If the smaller-rate polynomial is irreducible and shares a
root with the other after substitution, every one of its roots
maps under z↦z^m to a root of the other. The unit type preserves
its order since m is odd, whereas the nonunit type multiplies
its order by m. The two resulting orders cannot agree. Thus
the shifts are disjoint whenever the smaller-rate one is
irreducible. Further common subdivisions preserve disjointness.
Even without irreducibility the first-even shifts are disjoint
from all odd-chain marks by the valuation argument at the end of
OddChain13.

## Summation when the largest start takes an odd step

Every start supplies its initial weight w. Each odd step before
its first even exponent adds w by the new odd-chain mark. On
the largest start, w=2/3, retain its first-even shift, adding
at least 2w. If there is at least one odd step this gives a
bonus of at least 3w in all. At each later start with at least
two odd steps keep just the odd-chain marks, giving a bonus
of at least 2w. At every other later start keep also its
irreducible even shift, giving at least the same bonus. All
these marks are reduced and disjoint. The simultaneous marked
line calculation of OddChain13 on finite selections, followed
by exhaustion, gives

    R ≥ 1 + 3(2/3) + 2(1/3) = 11/3.

## When the largest start is already even

If h≥4 its first shift alone adds at least 4w, as required.
Suppose h=2 and put B=B₀. We claim that P(X)²+B² stays
irreducible under X↦2^b X^N for all b≥0 and N≥1. Let α
satisfy P(α)=Bi. The field ℚ(α) is quadratic over ℚ(i) by
the preceding Gaussian argument. At the dyadic completion of
ℚ(i) the quadratic splits by the two simple reductions,
and at the root reducing to zero ν₂(α)=1/2. Hence α/2^b
has odd integral order there, excluding squares and negative
four times fourth powers. Its norm to ℚ(i) is (1−Bi)/2^(2b).

No dyadic rational multiple 2^l(1−Bi), l integral, is an odd
prime p-th power in ℚ(i) for B odd and B>1. Here is a proof
of this additional case of [Packet12](Packet12.md).

Adjust l by a multiple of p into [0,p−1]. The order at 1+i
is 2l+1, so l=j=(p−1)/2. A p-th root is a Gaussian integer
u+iv of order one there. Both coordinates are odd and u
divides the real part 2^j, so u=±1. After changing signs
and conjugating, the real part of (1+bi)^p is ±2^j with
b≡1 modulo 4. This is the same sign as at b=1, since both
real parts reduce to 1 modulo p.

Suppose b≠1 and put t=ν₂(b−1)≥2. Expand around 1+ i.
The real part of the k-th term for k≥1, when nonzero, has order

    kt + j − floor(k/2) + ν₂(binom(p,k)).

Indeed the real part of i^k(1+i)^(p−k), if nonzero, has
absolute value 2^floor((p−k)/2). If p≡3 modulo 4 the linear
term is nonzero and has uniquely least order. If p≡1 modulo 4
the linear term vanishes and the quadratic term has order
2t+j+ν₂(p−1)−2. Every k≥3 has strictly larger order since

    ν₂(binom(p,k)) ≥ ν₂(p−1)−floor(log₂ k),

by extracting p(p−1)/(k(k−1)), and
2(k−2)−floor(k/2)+2−floor(log₂ k)>0.
Thus the real part cannot be unchanged. So b=1, forcing B=1
by comparing the imaginary and real parts, a contradiction.

This proves the required odd-power exclusion on taking norms.
The binomial criterion now gives the claimed irreducibility.
Notice that B≥3 since ν₃(B)=1.

By tightness and the field factorisation of Thirds13 there is
therefore a prime r of rate 2w with

    r=(P(x)²+B²)/D,       D=2B²D₁,       D₁ a positive odd integer
    of negligible log.

Indeed q₀²+1 has 2-order one. Let h' be the exponent 2-part
at r, allowing h'=1. Mark the polynomial

    (P(X)²+B²)^h' + D^h'.

Its roots are simple since the derivative can vanish only at
P(X)²+B²=0, P(X)=0 or X=1/2, none a root. It is disjoint
from the preceding quartic and all initial marks. For the latter
it suffices that it have no unit-circle root. On that circle

    |P(X)²+B²| ≤ 9+B² ≤ 2B² ≤ D.

Equality throughout requires X=−1 by the triangle inequality,
giving positive real value and hence no root. All initial marks
have roots of unity on the common variable for the starts.
This proves disjointness before further common subdivisions.
The new polynomial thus adds at least 2w to the preceding 2w
and the unit of starting weights. Again R≥11/3.

## Limits

This result requires the cited geometric inputs and tight radical.
It gives no contradiction for larger bounded ratios. The Gaussian
calculation and the comparison of individual polynomials are
ordinary algebra independent of those inputs.

**Independent consequence.** For odd D>1 and integers b≥0, N≥1,

    (2^b X^N+1)²+D²

is irreducible over ℚ. Indeed (Di−1)/2^b has odd integral
order at 1+i and the Gaussian lemma excludes odd prime powers
(the minus sign is an odd power). The binomial criterion over
ℚ(i) suffices since a root recovers i. The exclusion of D=1
is essential, as noted in Packet12.

The unique-minimum calculation was checked for the 94 odd primes
below 500 and t from 2 through 9 by evaluating the order formula
with integer binomial coefficients, omitting terms with p+k
congruent to 2 modulo 4. In all 752 cases the strictly smallest
order occurred at the asserted index.
