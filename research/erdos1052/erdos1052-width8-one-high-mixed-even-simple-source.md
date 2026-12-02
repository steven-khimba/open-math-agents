# The even row cannot supply the simple row in the mixed one-high case

Take the [four-row fixed set at width eight](erdos1052-width8-three-repeats.md), with even repeated row $a^e$, low odd repeated row $b^g$, high repeated row $c^f$ and simple row $s$. Suppose $a^e$ supplies $s$. This placement is impossible.

## Equations and saturation

The low odd row $b^g$ has a baseline odd recipient and a distinct primitive recipient, so it supplies both $a$ and $c$. Reciprocity prevents $c^f$ supplying $b$, and the simple column is already filled. Thus $c^f$ supplies only $a$. The primitive layers at orders $2t$ for divisors $t>1$ of $f$ force $f$ to be prime and $c$ to be Mersenne. Put
\[
 c+1=2^d,\qquad H_t(x)=\frac{x^t+1}{x+1}\quad(t\text{ odd}),\qquad H_f(c)=a^k.
\]
We have $\operatorname{ord}_a(c)=2f$, hence $a\ge7$. The even row cannot supply $c$, and every odd prime factor of $a^e+1$ is $1\bmod4$, so $s$ is low. The equations and capacities are
\[
 a^e+1=2s b^h,\qquad b^g+1=2a^j c^\ell,\qquad
 s+1=2a^u b^v c^w,\qquad
 j+k+u\le e,\quad h+v\le g,\quad \ell+w\le f,
\]
with $j,k,\ell>0$ and all other valuations nonnegative.

The [finite transfer screen](erdos1052-width8-three-repeats.md#extending-the-transfer-range) requires $d+3\ge16$, so $c\ge8191$. The row $s$ cannot be 5 since that would supply the absent base 3, hence $s\ge13$. Write $A_S$ for the product of $1+1/x$ over the four rows and $D$ for their odd deficit. Then
\[
 1<A_S<8/7,\qquad D A_S=2^{d+3}=8(c+1).
\]
The bound uses $a^e\ge49$, $b^g\ge125$, $c^f\ge8191^3$ and $s\ge13$. If $\ell+w<f$, then $D/c$ is an odd integer lying strictly between 7 and 9. Thus $\ell+w=f$ and $D=a^P b^Q$ for $P=e-j-k-u$ and $Q=g-h-v$.

The identity $a^e+1+2b^h=4a^u b^{h+v}c^w$ gives
\[
 1\le a^P<\frac{4b^{h+v}c^w}{a^j a^k}
 =\frac{8c^f b^{h+v}}{(b^g+1)H_f(c)}
 <8(c+1)b^{-Q}. \tag{1}
\]
We also use
\[
 0<8(c+1)-D\le8(c+1)\sum_{x\ \mathrm{in}\ S}\frac1{x+1}. \tag{2}
\]
This follows from $1-\prod_x(1-1/(x+1))\le\sum_x1/(x+1)$.

## The baseline of the low odd row uses $a$

Exactly one of $a,c$ divides $b+1$, since the primitive recipient must lie outside the baseline. The same distinct-layer argument makes $g$ prime.

In this branch $b+1=2a^r$ and $H_g(b)=c^\ell a^\epsilon$ with $\epsilon=1$ exactly when $g=a$, by lifting. If $\epsilon=0$, then $H_g(b)\equiv1\pmod4$ and $c\equiv3\pmod4$ give even $\ell$. The square exclusion in [Bennett–Levin, Proposition 1](https://arxiv.org/pdf/1312.4037), at base $-b$, makes this impossible. Hence $g=a$, and the primitive order at $c$ gives $2a\mid c-1$. Thus $c^f\equiv1\pmod a$, contradicting $a\mid c^f+1$. This short contradiction was found independently by the other proof scout.

## The baseline of the low odd row uses $c$

Here $b+1=2c^r$ for some $r\ge1$. Lifting gives $\ell=r+\epsilon$ with $\epsilon=1$ if $g=c$ and zero otherwise.

If $w\ge2$ then $s\ge2c^2-1$, $a^e+1\ge2s$, $b^g\ge(2c-1)^3$ and $c^f\ge c^3$. The right side of (2) is below one, contradicting integrality. Thus $w\le1$.

If $r\ge2$, then $b\ge2c^2-1>8(c+1)$ and (1) gives $Q=0$. If $v>0$, then $s\ge2b-1$ and the right side of (2) is again below one. Thus $v=0$ and $h=g$. Reducing $a^e+1=2s b^g$ modulo $a$ gives $1\equiv-2s$, because $b^g\equiv-1\pmod a$. If $u>0$ then $s\equiv-1\pmod a$, contradicting this congruence. Hence $u=0$ and $s=2c-1$, since $w=0$ would give $s=1$.

Let $A_R$ denote the product over the three repeats. Cancelling the abundance factor of $s$ gives
\[
 D A_R=8(c+1)\left(1-\frac1{2c}\right)=8c+4-\frac4c.
\]
The product inequality gives $D(A_R-1)\le8(c+1)\sum_{x\ \mathrm{repeated}}1/(x+1)$. Since $a^e+1=2(2c-1)b^g$ and $b^g,c^f\ge c^3$, this bound plus $4/c$ is strictly less than one. It follows that $8c+3<D<8c+4$, impossible.

If $r=1$, then $f=\ell+w=r+\epsilon+w\ge3$ forces $f=3$ and $\epsilon=w=1$. Now $b=2c-1$, $g=c$ and $a^k=H_3(c)=c^2-c+1$. [Bennett–Levin, Proposition 1](https://arxiv.org/pdf/1312.4037), at base $-c$, forces $k=1$ because $c\ge8191$ and the exponent 3 is excluded for perfect powers at these bases. Thus $a=c^2-c+1>8(c+1)>D$, so $P=0$. But $D$ lies strictly between $7(c+1)$ and $8(c+1)$, hence strictly between $b$ and $b^2$, contradicting $D=b^Q$.

Together with the [high supplier](erdos1052-width8-one-high-mixed-high-simple-source.md) and the [direct](erdos1052-width8-one-high-mixed-low-source-direct-high.md) and [indirect](erdos1052-width8-one-high-mixed-low-source-no-direct-high.md) low odd supplier cases, this excludes one high repeat, one even repeat and one low odd repeat in the four-row fixed set.

## Exact bounds

The upper bounds below are checked at $c=8191$. Each summand $(c+1)/q(c)$ decreases for $c\ge8191$. The polynomials $q(c)$ appearing here have nonnegative coefficients in $c-1$, with the linear coefficient at least half the constant coefficient. This gives monotonicity on dividing each term by $c+1$.

~~~python
from fractions import Fraction as F

c = 8191
total = 8 * (c + 1)
cube = F(1, c**3 + 1)
large_simple = F(1, 2*c*c) + F(1, 4*c*c - 2)

assert F(50, 49) * F(126, 125) * F(14, 13) * F(c**3 + 1, c**3) < F(8, 7)
assert total < 9*c
assert total < 2*c*c - 1
assert total * (large_simple + F(1, (2*c - 1)**3 + 1) + cube) < 1

b = 2*c*c - 1
assert total * (F(1, 2*b) + F(1, 4*b - 2) + F(1, b**3 + 1) + cube) < 1
repeat_gap = F(1, 2*(2*c - 1)*b**3) + F(1, b**3 + 1) + cube
assert F(4, c) + total * repeat_gap < 1

assert c*c - c + 1 > total
assert 7*(c + 1) > 2*c - 1 and total < (2*c - 1)**2
~~~
