# A determinant obstruction with several growing heads

Let a=ν₂(n) tend to infinity through unitary perfect numbers.
Assume L=log₂ n=O(a) and the number of canonical pure paths is
bounded. Heads may vary without restriction. At each top p^e
write the positive incoming valuations as f₁,...,f_j, including
the binary payment if present. Define

    d_p = e / gcd(f₁,...,f_j).

This is the least common denominator of the fractions of the
power supplied by each source. A single supplier gives d_p=1.

**Result.** Suppose d_p stays bounded. Write a=bm, b a power of
two and m odd. Then m is bounded, all nontrivial prime-power payments from 2^a+1
have log size ≫a, and every path whose top receives a binary
payment consists entirely of unit steps, including the step
from the formal anchor, with bounded length.

Equivalently, if m tends to infinity or the smallest binary payment
has log size o(a), some d_p must tend to infinity. In fact one
can require log(p^e)≫a and total path cost o(a) after extraction.
The conclusion allows any number of escaping heads up to the
chosen path bound. No uniform bound on the number of paths is
deduced.

## A bounded system of monic reductions

Use the subsequences, large tops and long paths of [SixSize](SixSize.md).
It suffices that d_p is bounded at the large tops. This holds
automatically on long paths by the bounded-exponent argument there.
Index the large tops by i and put xᵢ=pᵢ^(eᵢ/dᵢ), so Xᵢ=xᵢ^dᵢ.
Each xᵢ has log size ≫a. Every positive payment to it is at
least xᵢ, so no small top's head can pay it. Indeed the head is
at most that top. The only possible sources are the binary row
and the heads of the large paths.

Fix all bounded integer exponents by extraction. Write gᵢ for the
power of xᵢ from the binary row and hⱼᵢ for that from head j.
Thus gᵢ+∑ⱼ hⱼᵢ=dᵢ. Write D for all binary payments to small tops.
Its log is o(a). Work modulo 2^N for N=⌊εa⌋ as in SixSize, ε<1.
Then

    D ∏ xᵢ^gᵢ ≡ 1,
    xᵢ^dᵢ ≡ −vᵢ                           on long paths,
    xᵢ^dᵢ = 2^sᵢ cᵢ ∏ xⱼ^hᵢⱼ − Vᵢ        on other large paths.

Here cᵢ is the rest of the head output, going to small tops.
All coefficients have log absolute size o(a).

Treat the last two lines as rules replacing powers in monomials.
They terminate even in the presence of cycles. To see this, take a **single** member
of the extracted sequence and give each variable the fixed positive
weight log xᵢ from that member. Every short rule strictly decreases
weight since

    ∏ xⱼ^hᵢⱼ ≤ Cᵢ = oddpart(headᵢ+1) < headᵢ ≤ Xᵢ.

A long rule does so as well. These comparisons depend only on
the fixed exponents once the weights have been chosen. The number
of replacements from a bounded starting monomial is bounded
independently of subsequent members, since the finite list of
positive weight decreases has a positive minimum.

## A determinant smaller than its modulus

Take the vector w of values of all monomials with exponents
0≤uᵢ<dᵢ, including the constant one. Multiply each by G=∏ xᵢ^gᵢ
and apply the reductions in a fixed order. The resulting integer
matrix M satisfies G w ≡ M w. The dimension ∏dᵢ is fixed.
Every entry has log size o(a), using log(1+|entry|), because
each reduction tree has bounded size. Thus

    (I−D M) w ≡ 0 mod 2^N.

Multiplying by the adjugate and using the constant coordinate
shows 2^N divides det(I−D M). Its absolute value is at most
2^o(a), so it vanishes. It is also 1 modulo D. Hence D=1.

Every binary prime q now belongs to a large top and has payment
of log size ≫a. Choose q dividing 2^b+1. By odd lifting the
binary payment is at most (2^b+1)m. Thus b≫a and m is bounded.
For every binary prime q the order of 2 has 2-part 2b, so q≡1
modulo 2b. Each corresponding top therefore admits arbitrarily
many initial reverse unit steps unless the formal anchor intervenes.
Only boundedly many such steps are possible since the first half
of its log height contains boundedly many vertices by L=O(a).
This proves the conclusion. We have bounded the log size of
the payment from below, not necessarily that of the prime itself.

The [finite checks](check_path_matrix.py) exercise the reductions
on systems with cycles and verify the determinant divisibility.

