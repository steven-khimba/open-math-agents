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
