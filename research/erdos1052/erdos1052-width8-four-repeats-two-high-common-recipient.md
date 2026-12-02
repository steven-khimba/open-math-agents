# Two high singleton rows cannot share a recipient

Consider the [closed, strongly connected four-repeat set](erdos1052-width8-four-repeats.md) with exactly two high rows. Suppose both high rows have the same sole odd recipient. The supply graph is impossible, without a lower bound on the total dyadic cost.

Call the high bases $x,y$ and their common low recipient $a$. By [reciprocity](erdos1052-k3-all-repeated-exclusion.md), the row at $a$ cannot send to either high row, so its sole recipient is the other low base $b$. A low odd row would need at least two recipients, since it has both a nontrivial odd part in its baseline and a primitive prime outside it. Thus the exponent $e$ at $a$ is even. The only possible supplier of either $x$ or $y$ is $b$, so the low row at $b$ has odd exponent $f\ge3$ and supplies both $x,y$, with possible additional supply to $a$.

The high singleton bases are Mersenne primes, since otherwise a baseline and a distinct primitive recipient are required. Write their odd exponents as $g,h$. With $H_j(z)=(z^j+1)/(z+1)$ for odd $j$, the singleton equations give
\[
H_g(x)=a^u,\qquad H_h(y)=a^v,\qquad u,v\ge1,\qquad u+v\le e.
\]
A primitive order at $a$ gives $a\ge7$. If one of $u,v$ were even, its equation would be an impossible negative-base square by [Bennett and Levin, Proposition 1](https://arxiv.org/pdf/1312.4037). At least one of $x,y$ exceeds 3 and is $1\bmod3$. Its quotient is $1\bmod3$, and the corresponding valuation is odd, so $a\equiv1\pmod3$.

## The output at the even row

Write $a^e+1=2b^i$. As in the [two-high branching proof](erdos1052-width8-four-repeats-two-high-branching.md), the primitive layers force $e$ to be a power of two. [Cohn's classification](https://doi.org/10.1017/S0017089500031207) gives $i=1,2$ or the exceptional $(a,e,b,i)=(239,2,13,4)$. The exception contradicts $a\equiv1\pmod3$.

If $i=1$, then $b>(a^e)/2$. The supply at $b^f$ to $a$ is at most $e-u-v$, and supply to $x,y$ is at most $g,h$, respectively. Since $H_g(x)\ge x^2-x+1>(x-1)^2$, we have $x+1<3a^{u/2}$, and likewise $y+1<3a^{v/2}$. These give
\[
b^f+1\le2x^g y^h a^{e-u-v}
 <2(x+1)(y+1)a^e\le18a^{3e/2}.
\]
On the other hand $b^f>(a^e/2)^3$, larger than $18a^{3e/2}$ because $a\ge7,e\ge2$. This contradicts the supply bound.

If $i=2$, the [quartic argument](erdos1052-width8-zero-high-even-common-recipient.md) forces $e=2$, so $a^2+1=2b^2$, $u=v=1$, and $b^f$ cannot supply $a$. Exactly one of $x,y$, say $x$, divides the baseline $b+1$, since a primitive recipient must lie outside it. The distinct higher primitive layers then force $f$ prime. Lifting gives $H_f(b)=y^w x^\epsilon$, with $w\le h$ and $\epsilon=1$ exactly when $f=x$. Since $b$ is low odd and $x,y\equiv3\pmod4$, reduction modulo four gives $w+\epsilon$ even. The negative-base square exclusion removes $\epsilon=0$. Thus $f=x$ and $H_x(b)=x y^w$.

If $x\ge7$, the Pell relation gives $b>a/2$ and
\[
H_x(b)\ge b^5> a^5/32,
\qquad x y^w\le x y^h<x(y+1)a<6a^2.
\]
Here $x,y<1+\sqrt a$ follows from $u=v=1$. The upper bound is smaller than the lower bound for $a\ge7$, so $x=3$.

Now $b^2-b+1=3y^w<3(y+1)a$. If $a\ge1000$, then $b^2-b+1\ge a^2/2-a+1>a^2/3$, whereas $y+1<2+\sqrt a<a/16$ gives the opposite inequality. Hence $a<1000$. Since $a=H_g(3)$ with odd $g\ge3$, we get $a=7,61$ or $547$. The first is too small to equal $H_h(y)\ge y^2-y+1$ at $y\ge7$. The other two give nonsquares $(a^2+1)/2$ for $b^2$. This rules out the common recipient.

```python
from math import isqrt

assert [(3**g+1)//4 for g in (3,5,7)] == [7,61,547]
assert (3**9+1)//4 > 1000 and 7**2-7+1 > 7
for a in (61,547):
    value = (a*a+1)//2
    assert isqrt(value)**2 != value
```
