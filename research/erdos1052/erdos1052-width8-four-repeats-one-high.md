# A fixed four-repeat group cannot have exactly one high row

Consider a fixed closed four-row group from an unbounded-transfer width-eight family. Suppose all four rows are repeated and exactly one is high, as in the [four-repeat reduction](erdos1052-width8-four-repeats.md). The high row is $z^g$ of dyadic cost $c\ge13$. Put $X=2^c$, $N=8X$, and let $D$ denote the group's input product. Its abundance is $N/D$. The high row must be the cube of a Mersenne prime and supply both bases other than its unique donor. The resulting recipient equations contradict their parities and the square case of the Nagell–Ljunggren equation.

## The high base has no outside demand

The high exponent is odd, $g\ge3$, and $z+1=XL$ with $L$ positive odd. If $z\mid D$ and $L\ge3$, then $D/z<N/z\le8(z+1)/(3z)<3$. Thus $D=z$ by oddness. The abundance $N/z$ is then too large when $L\le5$ and below one when $L\ge9$. Indeed the four repeated rows have abundance at most $(10/9)(26/25)(50/49)(122/121)<8/5$. This leaves $L=7$. The group contains base 7 and has abundance above $8/7$, so it also contains $3^2$. If base 3 is absent, the abundance is at most $(26/25)(50/49)(122/121)(1+8191^{-3})<8/7$. If 3 appears with low even exponent at least four, replace $122/121$ by $82/81$ and the strict bound still holds. The successor of $3^2$ supplies 5, so the four bases are $3,5,7,z$. Since $7\mid z+1$, a primitive recipient of $z^g+1$ must differ from 7, and its order $2g\ge6$ excludes both 3 and 5. This contradicts closure.

If $L=1$ and $z\mid D$, the same abundance bounds give $5<D/z<9$, so $D=7z$. The abundance still exceeds $8/7$, again forcing the bases $3,5,7,z$ with the row $3^2$. The low row at 7 has even exponent and can supply only 5, so a primitive recipient at 5 forces its exponent to be two. Strong connectivity now forces 5 to supply $z$, since both 3 and 7 have even exponents. Reciprocity forbids the high row returning to 5. Also $z\equiv1\pmod3$, because the Mersenne index $c\ge13$ is odd, so $z$ cannot supply 3. Its only possible recipient 7 would have to receive $(z^g+1)/(z+1)\ge z^2-z+1>7^2$, contradicting the capacity at 7. Hence $z$ has no outside demand in either case.

## A unique donor and exponent three

Only low rows with odd exponent can send to $z$. The least repeated base has even exponent by the [one-high reduction](erdos1052-width8-four-repeats.md#when-exactly-one-row-is-high), so there are at most two donors. If there are two, reciprocity leaves only the least, even row as a recipient of $z$. Then $z$ is Mersenne, and that recipient's base is at least $2g+1\ge7$. Its row is at least $z^2-z+1$. The two odd low donors have bases $1\bmod4$ and each needs another recipient besides $z$, of base at least 5. They supply all $g\ge3$ copies of $z$ between them. Their powers are at least $10z-1$ and $10z^2-1$ in some order. The exact abundance gives the positive integer gap
\[
 0<N-D<N\sum_{w\text{ a row}}\frac1w
 \le 8(z+1)\left(\frac1{10z-1}+\frac1{10z^2-1}+\frac1{z^2-z+1}+\frac1{z^3}\right)<1 .
\]
The final inequality holds at every $z\ge8191$. Therefore the donor is unique. Write its power as $B\ge2z^g-1$, and the two other powers as $x\le y$. By reciprocity the high row can supply only their bases, and receiving capacity gives $xy\ge(z^g+1)/X$.

The same integer gap gives $x<24X$. Otherwise $1/x+1/y\le2/(3N)$, while the other two reciprocals contribute at most $2/z^g$ and still leave a gap below one. Remove the row $x$ from the abundance and write
\[
 \delta=Nx-D(x+1)>0,
 \qquad \delta<Nx\left(\frac1y+\frac1B+\frac1{z^g}\right).
\]
These inequalities follow from $1-\prod_i(1-t_i)\le\sum_i t_i$, applied to the inverse abundances of the remaining rows. Using $y>(z^g+1)/(24X^2)$ gives
\[
 \delta< \frac{4608X^4+384X^2}{z^g}<1\qquad(g\ge5),
\]
since $X\le z+1$ and $z\ge8191$. This contradicts integrality. Thus $g=3$.

## The high base is Mersenne and has two recipients

Put $H=z^2-z+1$. If $L>1$, the odd part of $z+1$ must be a power $L=r^u$ of one recipient, since a primitive prime at order six must lie outside $z+1$ and there are at most two recipients. The quotient $H$ is $\epsilon s^v$ for the other recipient $s\equiv1\pmod6$. Here $\epsilon=3$ if $r=3$ and otherwise $\epsilon=1$. Indeed $\gcd(H,z+1)\mid3$, and substituting $z=3j-1$ gives $H=3(3j^2-3j+1)$ when $3\mid z+1$. The receiving row at $s$ is at least $H/3>24X$, so it is the larger row $y$. Write $y=V H/\epsilon$ with $V$ a nonnegative power of $s$.

The same notation applies if $L=1$ and the high row has only one recipient $s$. In this case $\epsilon=1$, and $s\equiv1\pmod6$ because it divides $H$ and $z\equiv1\pmod3$. Again $H>24X$, so $y=VH$ is the receiving row.

Let $K=N-D$. The smaller row has cost one and $D$ is odd, so $\delta=Nx-D(x+1)\equiv2\pmod4$. Also $K$ is odd, $K(x+1)=N+\delta$, and
\[
 K\delta=N(N+\delta-K)\Phi,\qquad
 \Phi=1-\frac{y}{y+1}\frac{B}{B+1}\frac{z^3}{z^3+1}.
\]
In particular $K\delta$ is a positive integer congruent to two modulo four. Define $\theta=64\epsilon/(L^2V)$ and $R=N^2\Phi$. From $1/(y+1)\le\Phi\le1/y+2/z^3$ and $(z+1)^2/H\le1+4/z$,
\[
 \theta-\frac{390}{z^2}\le R\le \theta+\frac{4\theta+130/L^2}{z}.
\]
For the lower bound note $N^2/y<65$ and $y\ge z^2/(2\epsilon)$ with $\epsilon\le3$. Since $x<3N$, we have $\delta<3R$. Also $K<(N+\delta)/x\le R/2+R/N$ using $\delta\ge2$ and $\delta=Nx\Phi$. Therefore $|K\delta-R|<4R^2/N$.

The bounds $z\ge8191$, $N\ge65536$ now give $|K\delta-\theta|<1/20$ when $L\ge3$ or $V\ge7$, and $|K\delta-64|<1/3$ when $L=V=1$. In the first range we must have $\theta>39/20$. With $L>1$ this leaves only $L=5,V=1$, $L=9,V=1$, or $L=3,V\in\{1,7\}$. Their respective ratios are $64/25$, $64/27$, $64/3$, $64/21$, each farther than $1/20$ from the allowed positive integers. If $L=V=1$, the ratio 64 is excluded modulo four. If $L=1,V>1$, the possible prime powers with $\theta>39/20$ are $V\in\{7,13,19,31\}$. Their ratios $64/V$ again lie farther than $1/20$ from the allowed integers. This proves that $z$ must be Mersenne and supply both recipients.

## The branching case forces an arrow between the two recipients

The remaining high row has $z=2^c-1$ and sends the odd product $H=r^u s^v$. Both recipient primes are $1\bmod6$. Since the unique donor has odd exponent and closure excludes 3, its base is also $1\bmod3$. Thus all bases in the group are $1\bmod3$, $K=N-D$ is an odd multiple of three, and $\delta\equiv2\pmod{12}$. In particular $K\delta\equiv6\pmod{12}$.

Write $b^f$ for the donor. Its low odd row needs a second recipient besides $z$. The prime-power factorisation of $b^f+1$ uses at most three distinct odd primes. One comes from $b+1$, and every nontrivial divisor $d$ of $f$ supplies a distinct primitive order $2d$ prime. Hence $f$ is a prime or prime square. If $v_z(b+1)=1$, then $v_z(b^f+1)=3$ gives $f=z^2$ by lifting. The two primitive recipients of orders $2z$ and $2z^2$ would have to be $r,s$, so $x\ge(2z+1)^2>24X$. Therefore $v_z(b+1)\ne1$. If $z\mid b+1$ at all, then $b\ge2z^2-1>N$, so the donor's demand is also fully supplied.

The second abundance gap gives $2\le\delta<Nx(1/y+2/z^3)$. Since $Nx<192X^2$ and $384X^2/z^3<1/10$ at $z\ge8191$, this implies $y<200X^2$.

The two recipients of $z$ must have an arrow between them. If neither sends to the other, both have sole recipient $b$. The smaller row then gives $b\le(x+1)/2<13X$, so $z\nmid b+1$ by the earlier valuation bound. Since $b$ has low cost and odd exponent, the odd part of $b+1$ is nontrivial. It therefore includes one recipient $t$ of $z$. The row at $t$ satisfies $t^a+1=2b^j$ for some $a,j\ge1$, contradicting $1\equiv2(-1)^j\pmod t$ at $t\ge7$. In particular the two recipients cannot both be $3\bmod4$. At least one is $3\bmod4$ since $H\equiv3\pmod4$, and both would have even exponents if they were both $3\bmod4$, preventing an arrow between them.

## The recipient congruent to one modulo four has odd exponent

Write $q\equiv3\pmod4$ and $p\equiv1\pmod4$ for the recipients of $z$, with rows $Q=q^E$, $P=p^F$ and $H=q^u p^v$. The exponent $E$ is even because $Q$ is low. Suppose $F$ is also even. Then $p$ cannot send to $q$ and has sole recipient $b$. The required arrow between the recipients is $q\to p$. Thus
\[
 Q+1=2p^\ell b^h,\qquad P+1=2b^j,
 \qquad \ell,j\ge1,\quad h\ge0.
\]

The exponent $F$ is a power of two. Indeed if it had an odd factor, the initial layer $p^{2^{v_2(F)}}+1$ and a primitive prime at order $2F$ would give different recipients. [Cohn's lemma](https://doi.org/10.1017/S0017089500031207) applied to $(p^{F/2})^2+1=2b^j$ gives $j\in\{1,2\}$, since the exceptional value $p^{F/2}=239$ is impossible modulo three.

If $p\mid b+1$ then $P+1=2b^j$ gives $1\equiv2(-1)^j\pmod p$, impossible at $p\ge7$. We can also exclude $z\mid b+1$. If $h\ge1$ then both recipient rows send to $b$, so $b<13X$ using the smaller row. If $h=0$, let $M=(B+1)/(2z^3)$ be the part of the donor's odd output besides $z^3$. Capacity gives $HM\,p^\ell\le QP$, so $B+1<4z^3 P/H<1600z^3$. In either case the earlier implication $z\mid b+1\Rightarrow b\ge2z^2-1$ gives a contradiction, using $B\ge b^3$ in the second case. Thus $b+1=2q^a$ for some $a\ge1$.

If $j=2$ then $p^F\equiv1\pmod q$. Since $F$ is a power of two and $q\equiv3\pmod4$, the order of $p$ modulo $q$ divides two. Reducing the equation for $Q+1$ modulo $q$ with $b\equiv-1$ and $p\equiv\pm1$ gives $1\equiv\pm2\pmod q$, impossible. Thus $j=1$ and $P=4q^a-3$. If $a$ were even then this square would lie strictly between the consecutive squares $(2q^{a/2}-1)^2$ and $(2q^{a/2})^2$. Therefore $a$ is odd, $b=2q^a-1\equiv5\pmod8$, and the order of $p$ modulo $b$ is $2F$. It follows that $F=2$. In particular $P=p^2$ can receive exactly the one copy of $p$ from each of $z$ and $q$, so $v=\ell=1$. The donor supplies $q$ and no $p$, and the exponent it supplies at $q$ is at least $a$.

If $h=0$ then the earlier capacity bound already gives $P>H/2$ and $B+1<4z^3P/H$. But $B\ge b^3=(P+1)^3/8$, so these imply $H^3<128z^3$, impossible for $z\ge8191$. If $h\ge1$ then $Q>P$, since $Q+1=2pb^h>2b=P+1$. Thus $x=P<24X$. The gap bound $2\le\delta<Nx(1/Q+2/z^3)$ gives $Q<(80/19)Xp^2$ using $2Nx/z^3<1/10$. The receiving capacity at $q$ also gives
\[
 Q\ge q^{u+a}=\frac{H(p^2+3)}{4p}>\frac{Hp}{4}.
\]
It follows that $p>19H/(320X)$, hence $p^2>24X$ at $X\ge8192$, a contradiction. This excludes every case with both recipient exponents even. The remaining recipient at $p$ has odd prime exponent, since it is low and can have only the two recipients $b,q$.

## The odd exponent is also impossible

Keep the notation $p\equiv1\pmod4$, $q\equiv3\pmod4$ with $P=p^F$ now of odd prime exponent. The row at $p$ must send to both $q,b$. The odd part of $p+1$ is therefore a power of one of these primes, because a primitive prime at order $2F$ has to come from outside $p+1$.

First suppose $p\mid b+1$. If $p+1=2b^s$ then $p>b$ and $b>p$, which is impossible. Otherwise $p+1=2q^s$, so $p>q$. Writing $k=v_b(P+1)$, lifting gives $P+1=2q^{s+v_q(F)}b^k$. Reduce this equality modulo $p$ using $b\equiv-1$ and $2q^s\equiv1\pmod p$. It gives $1\equiv q^{v_q(F)}(-1)^k\pmod p$. If $F=q$ then $q\equiv\pm1\pmod p$, impossible for odd $7\le q<p$. Otherwise $k$ is even and $(p^F+1)/(p+1)=b^k$ is a square. [Bennett and Levin's Proposition 1](https://arxiv.org/pdf/1312.4037) rules out this square with base $-p$ and odd exponent $F$. Thus $p\nmid b+1$.

If $q$ sends to $b$, both $P,Q$ send to $b$ and $b<13X$. If $q$ has sole recipient $p$, the same capacity bound as above gives $B+1<4z^3 P/H<1600z^3$. Either way $z\mid b+1$ is impossible, since it would require $b\ge2z^2-1$. Hence $b+1=2q^a$ for some $a\ge1$.

If $p+1=2q^s$, both $p,b$ are $-1\bmod q$, so $Q+1=2p^\ell b^h$ gives the impossible congruence $1\equiv\pm2\pmod q$. Thus $p+1=2b^s$ and $p\equiv2(-1)^s-1\pmod q$. If $s$ is even, $p\equiv1\pmod q$ and the same congruence for $Q+1$ applies. If $s$ is odd, $p\equiv-3\pmod q$. This is a square modulo $q$ because $q\equiv1\pmod6$. But $q\mid p^F+1$, so $p$ is a nonsquare modulo $q$ because $F$ is odd and $q\equiv3\pmod4$. This contradiction excludes the last case.

### Replaying the interval bounds

```python
from fractions import Fraction as F

z, N = 8191, 65536
assert 8 * (z + 1) * (F(1,10*z-1) + F(1,10*z*z-1)
                      + F(1,z*z-z+1) + F(1,z**3)) < 1
assert F(2,3) + F(16*(z+1),z**3) < 1
assert F(4608*(z+1)**4+384*(z+1)**2,z**5) < 1
assert F(z*z-z+1,3) > 24*(z+1)
assert F(384*(z+1)**2,z**3) < F(1,10)
assert z*z-z+1 > F((z+1)**2,2)
assert 2*z*z-1 > 13*(z+1)
assert (2*z*z-1)**3 + 1 > 1600*z**3
assert (z*z-z+1)**3 > 128*z**3
assert z*z-z+1 > F(99,100)*(z+1)**2
assert (19*F(99,100)/320)**2*(z+1) > 24

def ratio_error(theta, inverse_L_square):
    tail = (4*theta + 130*inverse_L_square)/z
    return tail + F(390,z*z) + 4*(theta+tail)**2/N

assert ratio_error(F(64,3),F(1,9)) < F(1,20)
assert ratio_error(F(64,7),F(1)) < F(1,20)
assert ratio_error(F(64),F(1)) < F(1,3)
assert F(64,7*7) < F(39,20) and F(64,37) < F(39,20)
assert F(192,27*27) < F(39,20)
assert F(64,25*7) < F(39,20) and F(192,81*7) < F(39,20)
assert F(192,9*13) < F(39,20)
for value in [F(64,25), F(64,27), F(64,3), F(64,21),
              *(F(64,p) for p in (7,13,19,31))]:
    assert all(abs(value-n)>F(1,20) for n in range(2,66,4))
assert all(abs(64-n)>F(1,3) for n in range(2,70,4))
```
