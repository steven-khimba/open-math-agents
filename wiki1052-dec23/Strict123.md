# The seven-eighths share is excluded

Under the entropy-equality draft every incoming row extra has
height strictly below 7/16 in original units. The combined
mass is 1/2. This removes the equality case of Quarter121
and gives no explicit numerical margin. The argument relies
on Ladder122 and the earlier limiting reductions.

## A rational approximation with a denominator of height one

Use sixteenth units. At equality Ladder122 leaves only
p=s=q=0, w=1. The input I has height one and is supplied
up to a small odd factor by R₂. The two short multiplier
payments W=W₂ and V=W₄ have respective heights one and
two. They exhaust the short multipliers and occur on
distinct rows. The long quarter has size four and preceding
reverse mass l=1−d, with k=d≤1. Small rational means both
numerator and denominator of negligible log height.

Let y denote I. The path at two gives W=a y−b for positive
small a,b, with b odd over odd. The path at four gives

    T'₄ V=m₄ T₄+B₄ N₄.

Since R₂ goes directly to a selected short row, it crosses
the cut below four and is distinct from R₄ (of weight ≥2).
Thus N₄/y has small denominator. In particular V has the
small residue m₄ T₄/T'₄ modulo y, even over odd.

Keep the long truncation Y₀ before the quarter and use the
full short series Z=S/(m y) as in Transfer120. Write A for
the actual retained long multiplier product of height l,
including the negligible terminal factors. With t=T', put

    D=A(H−t²Y₀),       B=A t(K+T Y₀).

Both have small denominators by Spread117 and p=0. Both
are positive of height one. For D use H*−t²Y*=Q I²(K+T Y*)/ξ
of height k and the errors below. The comparison gives

    D Z−B = error of upper height −4.                       (1)

Indeed Y*−Y₀ has height −l−4, H*−H has upper height −7,
and Z*−Z has upper height −8. Multiplication by A costs l.

## The two exact short series

There are positive small rationals c,h,f,g such that

    Z = c+h/y+f/W+g/(W V)            (W first in reverse),  (2)
    Z = c+h/y+f/V+g/(W V)            (V first in reverse).  (3)

To see this use the row sum of Theta64. From the marked
short extra onward in forward order the terms omit that
extra and contribute h/y. Terms earlier in forward order
include it, cancelling y up to small factors. The two drops
are on the descent, before the marked extra. Group these
earlier terms by the substantial multipliers remaining in
their denominators. Each drop row contributes to its own
group. The central sum c is nonempty since Z has height
zero and the other terms all have negative height. All
coefficient denominators divide a common small product.

Write C=B−cD. This is a positive small rational since
D(Z−c) has height zero and (1) holds. We claim

    D=α y+β

for small coefficients with α positive. In (2), Z−c differs
from (h+f/a)/y by a term of upper height −2. In (3) use
h/y instead. In either case let the positive numerator be
u. Thus D−(C/u)y has upper height zero and small denominator,
so is itself small. This proves the claim without requiring
a fixed limit of any coefficient.

## V is quadratic in y

In (2) multiply (1) by y W. The polynomial

    J(y)=D(h W+f y)−C y W

has value −g D y/V plus an error of upper height −2.
This has height zero, so J is a constant polynomial by
dominance at y of positive height. Its constant is strictly
negative. Multiplication by V shows V+(g/J)D y has upper
height zero and small denominator. It is a small constant,
giving the desired quadratic.

In (3), α=C/h. Multiplication by y W V gives

    h β W V + D y(f W+g) = error of upper height zero.

The second term has height three, so β cannot vanish.
The error has small denominator and can be absorbed as
a small constant. Divide the resulting polynomial in y by
the affine W and h β. The remainder divided by W has upper
height −1 but equals V minus a polynomial with small
coefficients. Separation forces exact equality with the
polynomial quotient. This again makes V quadratic.

In both cases the constant V(0) must equal m₄ T₄/T'₄ by
the earlier congruence: their difference is small and a
multiple of y up to small denominators. This conclusion
does not require the other coefficients to be 2-integral.

## An odd divisor cannot have that constant

By Ladder122 the marked short row gives

    m₁ r=λ y⁹+S₁,

with m₁ even small, λ a small odd ratio and S₁ odd small.
Since t r=I T+M a_long S, the polynomial

    F(y)=t λ y⁹−m₁ T y+t S₁

has physical value m₁ M a_long S. In particular S divides
that value after clearing a small odd denominator.

Replace the one large short extra in the row expansion for
S by y divided by its small complementary factor. Replace
the two payments by W(y) and V(y). This yields a polynomial
G with small coefficients and G(I)=S, of degree four by
the height of S=m I Z. Its constant term is even over odd:
all terms before the marked extra contain y, and the rest
are the product of the preceding multipliers times S₁.
That product contains V(0), W(0) and an integer. The
physical S is odd by the row sum.

As in Lift70, G divides F over the rationals. A remainder
of degree below four would evaluate to a multiple of S up
to small denominators, yet have upper height at most three.
It must vanish, and hence vanish identically. Write G=c₀ G₀
with G₀ primitive integral. By Gauss's lemma G₀ divides the
integer polynomial obtained by clearing the odd denominator
of F. Its constant is therefore odd. This forces c₀ to have
positive two-adic valuation since G(0) is even over odd.
But then G(I) cannot be odd. This excludes equality.

The argument rules out this particular extreme concentration.
It does not exclude other entropy-equality configurations.
