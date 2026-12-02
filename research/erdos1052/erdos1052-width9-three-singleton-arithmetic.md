# Arithmetic of the width-nine three-singleton graph

Consider the [all-high three-singleton graph](erdos1052-width9-many-repeats.md#the-all-high-case-with-at-least-three-singleton-rows) on the five fixed repeated rows. The singleton Mersenne bases $x,y$ supply the branching base $a$, and the third singleton Mersenne base $z$ supplies the branching base $b$. The row at $a$ sends to $b,z$, while the row at $b$ sends to $x,y$. The branching bases are non-Mersenne. All five bases are $1\bmod3$ and all five costs are odd and at least three. In particular every base is $-1\bmod8$.

Write $H_f(t)=(t^f+1)/(t+1)$ for odd $f$, and let $f_x,f_y,f_z,e,g$ be the row exponents at $x,y,z,a,b$. Thus
\[
 H_{f_x}(x)=a^u,\qquad H_{f_y}(y)=a^v,\qquad H_{f_z}(z)=b^w.
\]

## The exponents and the smallest bases

The three singleton exponents are prime, by a distinct primitive receiver at order $2d$ for each nontrivial divisor $d$ of the exponent. The three output powers $u,v,w$ are odd by the square case of [Bennett and Levin's Proposition 1](https://arxiv.org/pdf/1312.4037). Since $H_f(t)\equiv f\pmod8$ at $t\equiv-1\pmod8$, the three singleton exponents are $7\bmod8$. Also $a$ has an odd positive exterior deficit, because its row exponent is odd and its only interior input has exponent $u+v$ even.

The two branching exponents are prime as well. A branching row's nontrivial odd part of its base plus one uses one recipient. Every primitive receiver must use the other, so there is only one possible nontrivial divisor of the row exponent. In particular that odd part of the base plus one is a power of just one recipient, called its baseline recipient. Relabel $x,y$ so that $b+1=2^\beta x^k$ for $k\ge1$. The primitive recipient is then $y$.

For any branching row, if its exponent differs from the baseline prime, its alternating quotient is a pure power of the primitive receiver, with odd output exponent by the same square exclusion. This makes its exponent $7\bmod8$. In the exceptional case the row exponent equals its baseline prime, which is itself $7\bmod8$. Thus all five row exponents are $7\bmod8$ and at least seven. In particular a primitive Mersenne recipient $t$ requires a prime $7\bmod8$ dividing $(t-1)/2$. The primes $7,31,131071$ cannot be such recipients.

If a Mersenne prime $t$ is a baseline recipient, its branching predecessor is $-1\bmod t$ and is supplied by at least one Mersenne singleton. The singleton's output exponent is odd, so its alternating quotient must be $-1\bmod t$. Let $T$ be the index of $t=2^T-1$ and let $Z$ be the index of that singleton. Reduction modulo $t$ says
\[
 (2^Z-1)^f\equiv-2^Z-1\pmod t
\]
for its prime exponent $f\equiv7\pmod8$. The exact residue checks below exclude $t=7,31$. For $t=127$, they force $Z\equiv3\pmod7$ and $f\equiv143\pmod{504}$. Since $143=11\cdot13$, the earliest possible prime exponent is 647.

Thus all three Mersenne bases are at least 127. The least base in the graph is a Mersenne base, since each non-Mersenne base exceeds its baseline recipient, with $b$ having Mersenne baseline $x$. At width nine the [least repeated base bound](erdos1052-terminal-prime-bounds.md#a-bound-for-the-least-repeated-prime-for-any-bounded-count) and [fixed-set reduction](erdos1052-width9-fixed-frontier.md) put the global least repeat among those three Mersenne rows and at most $10^{13}$. The candidate least bases are $127,8191,131071,524287,2147483647$.

## The baseline of the branch at $b$ cannot be 127

If $x=127$, the power $u$ in $a^u=H_{f_x}(127)$ is one. Indeed [Bennett and Levin's Proposition 1](https://arxiv.org/pdf/1312.4037) rules out a nontrivial perfect power with negative base $-127$, whose absolute value is below $10^4$ and which is outside the exceptional cases. In particular $a\equiv1\pmod{127}$. The baseline recipient of $a$ is $b$ or $z$. We have $b\equiv-1\pmod{127}$ and $z\equiv7\pmod{127}$ by the preceding quotient test. Both are nonsquares modulo 127, whereas 2 is a square. Thus from $a+1\equiv2\pmod{127}$ the baseline multiplicity in $a+1$ is even. The cost of the row at $a$ is odd, so $a+1$ is twice a square. But $127\equiv2\pmod5$ and $f_x\equiv3\pmod4$ give $a=H_{f_x}(127)\equiv3\pmod5$. Hence $(a+1)/2\equiv2\pmod5$, a contradiction.

The same argument excludes $z=127$ if $z$ is the baseline recipient of $a$. Indeed $b=H_{f_z}(127)\equiv1\pmod{127}$. Both singleton suppliers of $a$ have quotients $-1\bmod127$ because $a\equiv-1\pmod{127}$ and their output powers are odd. In particular the baseline $x$ of $b$ is $7\bmod127$ and is a nonsquare. Thus $b+1=2^\beta x^k\equiv2\pmod{127}$ forces even $k$, contradicting the same square test modulo five for $b$.

If $y$ supplies one copy of $a$ and $a+1=2^\alpha b^i$, then $a=H_{f_y}(y)\equiv1\pmod y$ and thus $b^i\equiv2^{1-\alpha}\pmod y$. The order of $b$ modulo $y$ is $2g$. The capacity at $b$ gives $0<i<g$. Hence the order of $b^i$ is $g$ or $2g$ since $g$ is prime. It must divide the prime Mersenne index of $y$, the order of 2 modulo $y$. Therefore $i$ is even and $g$ equals that Mersenne index. This rules out $y=8191$, whose index is 13, since $y$ supplies one copy of $a$ by the negative-base quotient bound and $g\equiv7\pmod8$. For $y=127$ the output exponent is again one. The parity of $i$ would make $a+1$ twice a square, already excluded modulo five. Together with the next section, this means the least Mersenne cannot be $y=127$ or $8191$.

## When $y$ is least, the branch at $a$ cannot have baseline $z$

Suppose $a+1=2^\alpha z^j$ with $j\ge1$, and that $y$ is the least Mersenne base and hence the least base. The other Mersenne bases $x,z$ exceed $4y$ since their Mersenne indices are distinct odd primes. The branching bases satisfy $a\ge8z-1$ and $b\ge8x-1$, so they also exceed $4y$. Let $N$ be two to the total dyadic cost and let $D$ be the fixed set's exterior input product. Its abundance is $A_S=N/D$, and
\[
 \frac{N}{ab}=
 \frac{(y+1)(1+1/x)(1+1/z)(1+1/a)(1+1/b)}{x^{k-1}z^{j-1}}.
\]
The numerator is between $y+1$ and $y+6$ for $y\ge127$. If $b$ has positive exterior deficit, both $a,b$ divide $D$. If $k>1$ or $j>1$ the displayed ratio is below one, contradicting $D\ge ab$. Otherwise $D/(ab)$ is between $y$ and $y+6$. For the lower bound use $A_S\le(1+y^{-7})^5<1+1/y$. No integer in this interval can be a product of the available bases, because all other bases exceed $4y$ and $y^2>y+6$.

Therefore $b$ is fully supplied. Let $i$ be the exponent sent there by $a$. We have $i+w=g$, so $i$ is even and $i\le g-1$. The primitive recipient of $a$ is $b$. Its alternating quotient would be the impossible square $b^i$ unless the exponent at $a$ equals its baseline prime $z$. Thus $e=z$ and lifting gives $H_z(a)=z b^i$. Also $g\le(y-1)/2<x$ by primitive order at $y$, so the alternating quotient of $b$ is $H_g(b)=y^\ell$ with $\ell\le f_y$ and no factor $x$.

For $t\ge7$ we have $(6/7)t^{r-1}<H_r(t)<t^{r-1}$ at any odd $r\ge3$. Consequently
\[
 \frac67 a^{z-1}<H_z(a)=z b^i\le z b^{g-1}
 <\frac87 z y^\ell\le\frac87 z y^{f_y}<\frac43 z y a^v.
\]
The capacity at $a$ gives $u+v\le z-1$, since $u+v$ is even. Thus $v\le z-2$. If $v<z-2$, oddness gives $v\le z-4$. The displayed inequality would then give $a^3<2zy$, impossible at $a\ge8z-1$ and $y<z$. Hence $v=z-2>y-1$. This contradicts [Bennett and Levin's Proposition 1](https://arxiv.org/pdf/1312.4037) applied to $H_{f_y}(y)=a^v$, which requires the output exponent $v$ to divide $y-1$ because $y$ is prime. This excludes the stated case.

## Replaying the small Mersenne residue tests

```python
from math import gcd, isqrt, lcm

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

for T, expected in [(3, []), (5, []), (7, [(3, 143)])]:
    t = (1 << T) - 1
    period = lcm(t - 1, 8)
    allowed = []
    for Z in range(1, T):
        z = (1 << Z) - 1
        for f in range(7, period, 8):
            if gcd(f, period) != 1 and not prime(f):
                continue
            if (pow(z, f, t) + z + 2) % t == 0:
                allowed.append((Z, f))
    assert allowed == expected

assert not prime(143) and prime(647)
assert pow(2, 63, 127) == 1
assert pow(7, 63, 127) == pow(126, 63, 127) == 126
assert (pow(127, 3, 5) + 127 + 2) * pow(2 * (127 + 1), -1, 5) % 5 == 2
```
