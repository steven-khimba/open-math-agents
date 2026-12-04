# A supplier cut for powers of two in receiver primes

Let $N$ be unitary perfect with $a=v_2(N)$. Fix
$1\le t\le v_2(a)$. Write an odd row as $x=p^e$.
Let $L_t$ be the rows with $v_2(p-1)\le t$, and
let $D_t$ be the rows with $v_2(e)<t$.

Every odd payment into $L_t$ comes from $D_t$.
Indeed, if an odd prime $q$ divides $p^e+1$, the
order of $p$ modulo $q$ has dyadic valuation
$v_2(e)+1$. Hence $v_2(q-1)\ge v_2(e)+1$. This
also shows that the binary row supplies nothing
to $L_t$.

If $L_t$ is nonempty, let $C=\sum_{x\in D_t}v_2(x+1)$.
The entire odd output of $D_t$ is its input to
$L_t$ times an integer $O\ge1$. With
$A(D_t)=\prod_{x\in D_t}(1+1/x)$, this gives
$$
 \frac{\prod_{x\in D_t\setminus L_t}x}
      {\prod_{x\in L_t\setminus D_t}x}
     =\frac{2^C O}{A(D_t)}>2^{C-1}\ge1 .
$$
Here $A(D_t)<2$ since it is part of the full
odd abundance. In particular $D_t\setminus L_t$
is nonempty. If $k=|L_t|$, the product of the
payments from $D_t\setminus L_t$ into $L_t$ is
larger than $2^{k-1}$. To see this, the portion
from $D_t\cap L_t$ is at most that set's entire
odd output. Divide the required product
$\prod_{x\in L_t}x$ by that output. Each row of
$D_t\cap L_t$ contributes at least one dyadic
unit, each other row of $L_t$ is at least 3, and
$A(D_t\cap L_t)<2$.

## Consequences when the binary exponent is a power of two

Put $a=2^t$. Each row outside $L_t$ has a prime
base congruent to 1 modulo $2a$. In increasing
order these bases are at least $1+2aj$, so their
total log abundance is at most $H_{a+1}/(2a)$,
where $H_m=\sum_{j=1}^m1/j$. This is strictly
smaller than $\log(2/(1+2^{-a}))$ for $a\ge2$.
For $a\ge4$ use $H_{a+1}\le(a+2)/2$; for $a=2$
the first three possible bases are bounded below
by $5,9,13$, giving at most $(6/5)(10/9)(14/13)<8/5$.

Thus every such solution contains a prime
$p\equiv1\pmod{2a}$ whose exponent is not
divisible by $a$. A family in which all
high-phase exponents are divisible by $a$ has
no solutions at these binary exponents, even
at unrestricted supplier overlap.

There is an unconditional growing requirement
on the number of low-phase rows:
$$
 2^{|L_t|}\gg \frac{\log a}{\log\log\log a}
 \qquad(a\longrightarrow\infty,\ a=2^t).
$$
Indeed their abundance has positive deficit
$\delta=2-A(L_t)\ll\log a/a$ by the bound on
the complementary rows. For any increasing
list of $k$ odd rows with product abundance
less than 2, the deficit is at least
$(5k)^{-2^k}$. If it were smaller, let $P_s$
be the prefix abundance and $M_s$ the product
of its $s$ rows, with $M_0=1$. The rational gap
$2-P_s$ is at least $1/M_s$. Inductively
$M_s\le(5k)^{2^s-1}$, so for $s<k$ the final
deficit is less than $1/(2M_s)$. Therefore the
remaining abundance has log at least
$\log(1+1/(4M_s))\ge1/(5M_s)$ and at most
$k/x_{s+1}$. This forces
$x_{s+1}\le5kM_s$ and proves the induction.
At the end the rational gap is at least
$1/M_k$, a contradiction.

Combining the two deficit bounds yields
$2^k\log(5k)\ge\log a-\log\log a-O(1)$.
If $k\ge\log_2\log a$ the asserted estimate
is immediate. Otherwise bound $\log(5k)$ by
$O(\log\log\log a)$. The same growing lower
bound follows for the cross-phase payment product.

The same argument works along any sequence with
$H=2^{v_2(a)}/\log(a+1)\to\infty$ by taking
$t=v_2(a)$. The upper abundance of the high bases
gives $\delta=O(1/H)$ and hence
$2^k\log(5k)\ge\log H-O(1)$. In particular such a
family cannot have a bounded number of low-phase
rows, irrespective of how large their exponents
are.

## Descent when the low bases do not pay the high bases

Let $a=2^t$ with $t\ge4$, put $L=L_t$ and let $H$
be the other odd rows. Denote by $D$ the product
of payments from $H$ to $L$, and by $I$ the
product from $L$ to $H$. For each high row
$x\equiv1\pmod{2a}$ the odd part of $x+1$ is
$(x+1)/2\equiv1\pmod a$. All its high
receivers are $1\bmod{2a}$, so its contribution
to $D$ is $1\bmod a$. Thus $D\equiv1\pmod a$.

Put $b=\sum_{x\in L}v_2(x+1)-1$. The cut gives
$$
 \frac{D}{I}=\frac{2^{b+1}}{A(L)}
            =2^b(1+2^{-a})A(H).
$$
Suppose $I=1$ and $2^b\le a^2/[4(t+2)]$.
Since $H_{a+1}\le t+2$, the high abundance
bound gives
$$
 0<(1+2^{-a})A(H)-1<2(t+2)/a<1.
$$
For the upper inequality, bound the logarithm
by $(t+2)/(2a)+2^{-a}\le(t+2)/a\le3/8$ and
use $e^u-1<2u$ in this range. If $b<t$ then
$1<D<2^{b+1}\le a$, contrary to $D\equiv1\pmod a$.
So $b\ge t$, and the budget condition implies
$0<D-2^b<a$. The congruence now forces
$D=2^b+1$. The low rows together with the
binary row $2^b$ form a smaller unitary perfect
number.

If every low row is simple, the
[squarefree odd-part classification](https://github.com/lefttosolve2/open-math-agents/pull/157305)
forces $b\in\{1,2,6\}$. This excludes the
no-return, low-budget case at every $t\ge7$.
For $4\le t\le6$ it forces $b=6$ and $D=65$.
Every nontrivial high contribution to $D$ is
at least $a+1$, so exactly one high row pays
the product 65 in that case.

There is a separate restriction if a high row
$x$ sends all its odd output to the low rows.
Its contribution is $D_x=(x+1)/2$. The
descent identity gives $A(H)-1<2^{-b}$,
so $1/x<2^{-b}$ and $D_x>2^{b-1}$.
Any second nontrivial contribution would
multiply this by at least $a+1$ and exceed
$D=2^b+1$. Hence $x=2^{b+1}+1$. This row is
prime: if $x=p^e$ with $e>1$ and $e$ odd,
the odd geometric factor of $p^e-1$ prevents
it being a power of two. If $e$ is even,
$p^{e/2}-1$ and $p^{e/2}+1$ are powers of
two differing by two, giving only $x=9$,
outside $b\ge t\ge4$. Primality forces $b+1$
to be a power of two. If $D$ itself is
prime, $b$ must also be a power of two,
which is impossible for consecutive $b$ and
$b+1$ in this range.

## A return-payment budget forces a repeated high cycle

Take any $t\ge4$ with $2^t\mid a$, put $M=2^t$ and
$K=1+\log(a+1)$, and suppose $M\ge4K$. Keep the
same definitions of $L,H,D,I,b$ for this choice of
$t$. The seed only pays high bases. Each high row
has dyadic cost one and its contribution to $D$
is $1\bmod M$. Thus $D\equiv1\bmod M$ and
$I\equiv1\bmod 2M$.

The harmonic bound with spacing $2M$ gives
$\log A(H)\le K/(2M)$. In particular $L$ is
nonempty, since $(1+2^{-a})A(H)<2$. Write
$\epsilon=(1+2^{-a})A(H)-1$. Since
$2^{-a}\le K/(2M)$ and $K/M\le1/4$, we have
$0<\epsilon<2K/M$. The cut yields
$$D=2^bI(1+\epsilon).$$
If $b<t$, the least positive gap $D-2^bI$ allowed
by the residue modulo $M$ is $M+1-2^b$ (equal to
$M$ when $b=0$). This exceeds $M/2$. Consequently
the single budget condition $2^b I\le M^2/(4K)$
forces $b\ge t$. It then gives $I\le M/(4K)<2M+1$,
so $I=1$. The preceding descent applies with modulus
$M$ and gives $D=2^b+1$. The low rows form a
unitary perfect number with binary exponent $b<a$.

There is exactly one high row paying the low rows,
because each nontrivial contribution is at least
$M+1$ and $D<(M+1)^2$. If the directed graph on
the high rows were acyclic, a terminal row $x$
would pay all of $D$, so $x=2^{b+1}+1$ is prime by
the prime-power argument above. Hence $b+1$ is a
power of two. There must be another high row:
otherwise $x$ would receive only the seed and
would equal $2^a+1$, although $b+1\le 2t+1<a$.
A terminal row $y$ in the high graph after removing
$x$ cannot pay low and can only pay $x$. Since $x$
is prime, $y+1=2x$. But $y=2^{b+2}+1>9$ can be
a prime power only if $b+2$ is a power of two,
contrary to $b+1$ being a power of two.

Thus every such solution either exceeds the budget
$2^b I\le M^2/(4K)$ or has a directed high cycle.
Every simple-to-simple edge strictly decreases the
prime, so a high cycle contains a repeated row.
The same cycle argument applies to the low-budget
power-of-two result above with $K=t+2$.

## Net payment out of the seed bases

[Board note 1304119](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=1303478)
applies the cut to the $r$ prime bases dividing
$S=2^a+1$. The ratio of outgoing to incoming odd
payments across this cut is $S A(R)/2^r$ for even
$a$, where $A(R)$ is the abundance of the seed rows.
The denominator is $2^r$ because every seed base
is $1\bmod 2M$ and costs exactly one dyadic unit.

The same spacing gives an extra bound when the
dyadic part is large. The $j$th seed base is at least
$1+2Mj$, so $(2M)^r r!<S<2^{a+1}$. In particular
$r<(a+1)/(t+1)$, and the base-two logarithm of the
net odd payment out of the seed bases is greater
than $a-(a+1)/(t+1)$. This applies even when the
cut has return payments. A bound on the number of
receivers still requires control over their
individual valuations.
