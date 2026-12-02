# One high repeated row and two even exponents at width eight

Consider a fixed closed four-row part of an unbounded-transfer family at residual width eight, with three repeated rows, one simple row, and exactly one high repeated row. Suppose both other repeated exponents are even. Then the high row is fully supplied by the simple row. The even repeated origin of that simple row must also supply the other even repeated row, and the simple row must return to its donor.

Use the [closed graph and fixed-transfer bounds](erdos1052-width8-three-repeats.md). Write $c^f$ for the high repeated row, $d=v_2(c+1)\ge2$ for its cost, and $s$ for the simple row. The even rows cannot supply the high base $c$. If $c^f$ supplied $s$, reciprocity would prohibit a return from $s$ to $c$, so the high origin would have no incoming edge from either other group, contrary to strong connectivity. Hence one even row $a^e$ supplies $s$, and $s$ must supply $c$. The other even row $b^g$ only supplies $a$, since it cannot supply $c$ and $s$ has a unique supplier. In particular $a\equiv1\pmod4$. Write

$$ a^e+1=2s b^h,\qquad b^g+1=2a^j $$

with $h\ge0,j>0$. The simple row has cost one and $s\ge2c-1$. Thus the total cost is $d+3$. The [finite transfer screen](erdos1052-width8-three-repeats.md#extending-the-transfer-range) gives $d+3\ge16$, so $c\ge8191$.

## The simple row fills the high row's demand

Let $A$ be the abundance of the fixed four rows and $D$ their deficit product. We first have $A<8/7$. If $h>0$, both $a,b$ are $1\pmod4$, and their two repeated row values in increasing order are at least 25 and 169. If $h=0$, the odd output from the high row to $a,b$ has size at least $(c^f+1)/(c+1)>c^2/2$, so at least one of the two even row values exceeds $c/2$ and the other is at least 9. Using $s\ge2c-1$ and $c^f\ge c^3$, either case gives $A<8/7$ for $c\ge8191$.

Write $c+1=2^d H$ with $H$ odd. If $c$ has positive deficit, $D/c$ is an odd positive integer and the exact balance gives

$$ \frac{D}{c}=\frac{8(c+1)}{Hc A}. $$

If $H=1$, this lies strictly between 7 and 9. If $H\ge3$, it is less than 3, so would equal one. This forces $A=8(c+1)/(Hc)$. The cases $H\ge9$ give $A<1$, whereas $H\le7$ gives $A>8/7$. Thus $c$ has no deficit, and $s$ supplies all $f$ copies.

## A singleton even donor is impossible

Now suppose $h=0$, so $s=(a^e+1)/2$. The [case where the high row is also singleton](erdos1052-width8-three-repeats.md#a-singleton-high-row-with-two-even-rows-and-a-singleton-simple-donor) is already excluded. If the high row branches, it supplies both $a$ and $b$, giving

$$ c^f+1=2^d a^k b^l,\qquad a^e+3=4b^v c^f $$

with $k,l>0$ and $v\ge0$. There is no simple return to $a$ since $a\ne3$ and $s+1=(a^e+3)/2$. We have $j+k\le e$ and $v+l\le g$. Reducing the second equation modulo $a^k$ using the first gives

$$ a^k\mid4b^v+3. \tag{1} $$

If $v=0$, this forces $a=7$, inconsistent with $a\equiv1\pmod4$. Therefore $v>0$. It follows that $b\ne3$, since otherwise the second equation reduced modulo 3 would give $a^e\equiv0\pmod3$.

The even donor $a$ has positive deficit. Otherwise, as $c$ is filled, $D=b^{g-v-l}$ would give $D/b^g\le b^{-2}$. The exact abundance is

$$ A=(1+3/a^e)(1+1/b^g)(1+1/c^f),\qquad D<8\cdot2^d<9c. $$

With $a^e=4b^v c^f-3\ge c^f$, the positive integer $D(A-1)$ would be at most $2(3D/a^e+D/b^g+D/c^f)<1$. Thus $e\ge j+k+1$. As $e$ is a power of two by the primitive-divisor theorem for the sole recipient $s$, we get $e\ge4$. Reducing $a^e+3=4b^v c^f$ modulo 16 now gives $b\equiv3\pmod4$ and $v$ odd, so $b\ge7$.

Set $B=b^g$. Isolating its term in the integer gap gives

$$
 1\le D(A-1)=\frac{D}{B}
 + D(1+1/B)((1+3/a^e)(1+1/c^f)-1)
 <\frac{D}{B}+\frac{72}{c^2}.
$$

Consequently $B<8.1\cdot2^d$ and $a^j=(B+1)/2<4.1\cdot2^d$. On the other hand $a^k b^l=H H_f(c)$, where $H_f(c)=(c^f+1)/(c+1)$, and $b^l\le B/b^v$. If $f\ge5$, this gives $a^k>c^3/(8.1\cdot2^d)>4.1\cdot2^d>a^j$. If $f=3$, expanding $H_3(c)=(c+1)^2-3(c+1)+3$ yields

$$ a^k>\frac{H^3 b^v}{8.1}\left(1-\frac3{2^d H}\right)2^d. $$

Again $a^k>a^j$ whenever $H^3 b^v\ge35$. The remaining possibilities have $H=1,v=1$ and $b<35$. Here $H_3(c)$ is divisible by $b$ with $b\ne3$ and $b\nmid c+1$, so $b\equiv1\pmod6$ by the primitive order. With $b\equiv3\pmod4$, this leaves $7,19,31$. The case $b=31$ is impossible: $\operatorname{ord}_{31}(2)=5$ and the Mersenne index $d\ge13$ is prime, so $c\pmod{31}$ belongs to $\{1,3,7,15\}$, none of which zeros $H_3$.

For $b=7,19$, reduction of $a^e-1=4(bc^3-1)$ modulo $2^d$ gives $v_2(a^e-1)=2+v_2(b+1)$. Since $e$ is a power of two and $a$ odd, $v_2(a^e-1)\ge2+v_2(e)$, so $e\le8$ for $b=7$ and $e\le4$ for $b=19$. Also $a^j<5c$ and $a^e=4bc^3-3>(5c)^{8/3}$ for $c\ge8191$. If $j>e/4$, the only possible $e=4,8$ would give $e/j\le8/3$, a contradiction. Thus $j\le e/4$. If $k\le j$, then

$$ H_3(c)=a^k b^l <\frac{2a^{2j}}b\le\frac{2a^{e/2}}b<\frac{4c^{3/2}}{\sqrt b}<\frac{c^2}2, $$

contrary to the alternating quotient. Hence $j<k$ in all cases.

Finally raise (1) to the even exponent $g$ and use $b^g\equiv-1\pmod{a^j}$ with odd $v$. This gives $a^j\mid4^g+3^g$. But $a^j=(b^g+1)/2>4^g+3^g$ for $b\ge7$ and $g$ even except $b=7,g=2$. In that case $a=5,j=2$, and the capacity at $b$ forces $l=v=1$. Then (1) says $5^k\mid31$, impossible. The $h=0$ topology is therefore excluded, whether the high row has one or two recipients.

## The simple row has to return to its donor

Now take $h>0$, so $a,b\equiv1\pmod4$. Write the saturated successor at $s$ and the high successor as

$$ s+1=2a^u b^v c^f,\qquad c^f+1=2^d a^k b^l. $$

In particular $h+v+l\le g$, $j+k+u\le e$, and

$$ a^e+1+2b^h=4a^u b^{h+v}c^f. \tag{2} $$

Combining the row at $a$ with its simple child gives a factor $1+(1+2b^h)/a^e$. Its increment is at most $1/c^f$, since $s\ge2c^f-1$ and $a^e+1=2s b^h$. Isolating the term $D/B$, with $B=b^g$, in the integer gap as before gives $1<D/B+36/c^2$. Thus again $B<8.1\cdot2^d$ and $a^j<4.1\cdot2^d$. If the high row only supplied $b$, its incoming factor alone would require $B\ge H_f(c)>c^2/2$, impossible. Hence $k>0$.

Capacity gives $b^l\le B/b^{h+v}$. The comparison of $a^k=H H_f(c)/b^l$ with $a^j$ follows the earlier estimate, with $b^{h+v}$ in place of $b^v$. In particular $j<k$ unless $f=3,H=1,b^{h+v}<35$. For a singleton high row supplying $a$, we have $a^k=H_f(c)>c^2/2$, so $j<k$ also. In the exceptional branching case, the base $b$ divides $H_3(c)$ and does not divide the power of two $c+1$, so $b\equiv1\pmod6$. Since also $b\equiv1\pmod4$ and $b^{h+v}<35$ with $h\ge1$, it follows that $b=13,h=1,v=0$.

Suppose $u=0$. Reducing (2) modulo $a^k$ gives

$$ a^k\mid P=1+2b^h+4b^{h+v}. $$

In the exceptional case this is $a^k\mid79$, impossible since $a\equiv1\pmod4$. Otherwise $j<k$, so $a^j\mid P$. If $b\ge13$ and $h+v\le g-1$, then $P\le1+6b^{g-1}<a^j=(b^g+1)/2$. The same contradiction holds for $b=5$ when $h+v\le g-2$.

If $b=5$ and $h+v=g-1$, multiply by $b$ and use $b^g\equiv-1\pmod{a^j}$ to get $bP\equiv1+2b^{h+1}$. When $h\le g-2$ this positive residue is less than $a^j$. When $h=g-1$ it is congruent to $-1$. Both contradict $a^j\mid P$. Finally if $h+v=g$, then $l=0$ and $P\equiv2b^h-3\pmod{a^j}$. When $h<g$ this positive residue is less than $a^j$. When $h=g$ it is congruent to $-5$, but $a\ne5$ because the singleton high row has primitive order $2f\ge6$ at $a$. This rules out $u=0$.

The remaining case $u>0$ has $h<g$ because reducing (2) modulo $a$ gives $b^h\equiv-1/2$, whereas $b^g\equiv-1$. Also $a$ has positive deficit: otherwise $D=b^{g-h-v-l}$ gives $D/B\le1/b$ and the same integer-gap estimate gives $D(A-1)<1$. Finally $g$ is a power of two since the even row at $b$ has one recipient. Put $m=\min(j,u)$ and $q=\gcd(h,g)$. Reducing (2) modulo $a^m$ gives $b^h\equiv-1/2$, and $b^g\equiv-1\pmod{a^m}$. Raising to $g/q$ and $h/q$, respectively, yields

$$ a^m\mid 2^{g/q}+1. $$

Here $g/q$ is even and $h/q$ is odd because $h<g$ and $g$ is a power of two. In particular $u<j$, since otherwise $a^j=(b^g+1)/2>2^g+1$ for $b\ge5$ and $g\ge2$. The surviving branch therefore has a smaller positive return to $a$ from $s$ than from $b$.

In fact this return is exactly a Fermat-number valuation,

$$ u=v_a(2^{g/q}+1). $$

Indeed (2) gives $v_a(1+2b^h)=u$, since $e>u$ and the other factors on its right are prime to $a$. The exponent $g/q$ is a power of two and $a$ is odd, so lifting the exponent gives $v_a(( -2b^h)^{g/q}-1)=u$. Modulo $a^j$, this expression equals $-2^{g/q}-1$ because $b^g\equiv-1$ and $h/q$ is odd. As $u<j$, the two valuations agree.
