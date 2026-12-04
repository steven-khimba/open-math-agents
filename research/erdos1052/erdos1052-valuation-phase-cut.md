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

## Cyclotomic seed layers force payments away from selected small primes

Take \(a=Mm\), where \(M=2^t\), \(t\ge2\), and \(m\) is odd.
For \(d\mid m\), write \(F_d=\Phi_{2d}(2^M)\) and let \(R_d\)
be the seed bases of order \(2Md\) for 2. A prime \(q\) of order
\(2Mr\) appears in \(F_r\) at its initial valuation and in
\(F_{rq^j}\) at valuation one for each \(j\ge1\). These are
the only occurrences. Indeed LTE gives \(v_q(2^{Mc}+1)=0\)
when \(r\nmid c\), and \(v_q(2^{Mr}+1)+v_q(c/r)\) otherwise.
Möbius inversion gives the claim.

Fix \(g\mid m\) and select the seed bases in \(R(g)=\bigcup_{g\mid d\mid m}R_d\).
Write \(r_g=|R(g)|\) and \(S_g\) for their contribution to \(2^a+1\)
with full multiplicity. These bases are all 1 modulo \(g\)
and have dyadic cost one. Thus none can pay a prime dividing
\(g\). If \(O_g,W_g\) are the outgoing and incoming odd-row
payments for this cut, then \(O_g/W_g=S_g A(R(g))/2^{r_g}\).

The selected cyclotomic factors have logarithmic mass
\[
\log_2\prod_{g\mid d\mid m} F_d =
a\prod_{p\mid g}(1-p^{-(v_p(m)-v_p(g)+1)})+\delta,
\qquad |\delta|<\frac{2^{1-M}\tau(m)}{\log 2}.
\]
Indeed the main terms are \(M\varphi(d)\) and sum by
multiplicativity. For each \(d\), use
\(F_d=\prod_{c\mid d}(2^{Mc}+1)^{\mu(d/c)}\) to bound the absolute
natural-log error by \(\sum_{c\ge1}2^{-Mc}<2^{1-M}\).
A prime appearing in a selected \(F_d\) but outside \(R(g)\)
can occur only in a layer \(d=rq^j\) with \(g\mid d\) and
\(g\nmid r\), so \(q\mid g\). Its loss is at most \(v_q(m)\log_2 q\)
over all selected layers. Therefore the net outgoing log mass
to bases outside the prime support of \(g\) is at least the main
term above minus the stated error, \(r_g\), and
\(\sum_{q\mid g}v_q(m)\log_2 q\).
For a fixed \(g\) with \(v_q(m)\to\infty\) for every \(q\mid g\),
this is \(a-o(a)\). For the error, use \(\tau(m)=O(\sqrt m)\),
and for the number of seed bases use \(r_g!\le 2^a+1\), which
gives \(r_g=O(a/\log(a+2))\). The cut allows arbitrary returns.

The same restriction propagates down simple chains. Let \(P\)
be all odd rows with bases 1 modulo \(2Mg\), and let \(U\)
be the rows reached from \(R(g)\) by following payments within
\(P\). The cut of \(U\) has at least \(S_g\) of binary input
and dyadic cost \(|U|\), so its net odd output exceeds
\(S_g/2^{|U|}\). Every outgoing payment goes outside \(P\).
In each source row the full odd successor is 1 modulo \(Mg\),
as is the part paid within \(P\). Therefore the part paid
outside \(P\) is 1 modulo \(Mg\). Each nontrivial such product
is at least \(Mg+1\). If its receiving primes are all at most
\(Y\), it requires at least \(\log(Mg+1)/\log Y\) valuation
units. In particular a payment to a sole simple prime below
\(Mg+1\) cannot be such an exit.

## Amplification at a seed row forces new prime factors

Fix a seed row \(p^e\) at even \(a\). For any set of odd
receivers \(q\) from this row, write \(k_q=v_q(e)\).
LTE separates \(k_q\) from the baseline
\(v_q(p^{\operatorname{ord}_q(p)/2}+1)\) in the payment.
Put \(U=\prod_q q^{k_q}\), \(h=v_2(e)+1\),
\(T=\tau(U)\), and \(L=\log_2 U\).

For every \(d\mid U\), [Bang–Zsigmondy](https://zenodo.org/records/2131326)
gives a prime \(\ell_d\) of order \(2^h d\) for \(p\).
The index-six exception has base 2. At index two
the obstruction would be \(p+1\) a power of two,
impossible for an even-\(a\) seed base \(p\equiv1\bmod4\).
The indices divide \(2e\) but do not divide \(e\), so all
these distinct primes divide \(p^e+1\). Each satisfies
\(\log_2\ell_d>h+\log_2 d\). Pairing divisors with their
complements sums these lower bounds to \(T(h+L/2)\).

The selected primes that are seed bases have product
dividing \(2^a+1\). If \(B\) of the selected primes
are nonseed bases, deleting their lower bounds loses
at most \(B(h+L)\). Consequently
\[
B(h+L)>T(h+L/2)-(a+1).
\]
In particular a large LTE contribution spread across several
target primes incurs a divisor-count constraint. This leaves
the baseline valuations at the half-orders as a separate
source of potentially concentrated payments.

## The cycle criterion with returns and sparse simple high rows

Keep \(M=2^t\mid a\), \(t\ge4\), and set \(B=2^b I\) and
\(\epsilon=(1+2^{-a})A(H)-1\). Suppose \(L\) is nonempty,
\(B\epsilon<M/2\), \(b+1<a\), and \(I<(2M+1)^{2M}\).
The gap \(D-B=B\epsilon\) and the residue test force
\(b\ge t\) and \(D=B+1\), without assuming \(I=1\).

Any high prime power \(p^e=2^k I+1\), \(k\ge1\), must
be simple under the bound on \(I\). Indeed \(3\nmid I\),
so even \(e\) is impossible. For odd \(e>1\), the odd
factor \((p^e-1)/(p-1)\) divides \(I\), so it is 1 modulo
\(2M\). It is also \(e\) modulo \(2M\) because \(p\) is
high. Therefore \(e\ge2M+1\), and this factor is at least
\((2M+1)^{2M}\), a contradiction.

If a high row \(x\) has no high child, then its output to
\(L\) is \((x+1)/2\). Since \(1/x\le A(H)-1<1/B\), this
output exceeds half of \(D\). It must be all of \(D\), so
\(x=2^{b+1}I+1\) is prime by the previous argument. If it
is the only high row, its input product is \((2^a+1)I\).
Primality forces \(I=1\), then \(b+1=a\), a contradiction.
If the high graph is acyclic, a terminal row \(y\) after
removing \(x\) cannot pay \(L\) or any high row except
\(x\). Because \(x\) is prime, this gives \(y+1=2x\), hence
\(y=2^{b+2}I+1\) is also prime. But exactly one of \(x,y\)
is divisible by 3. Thus there is a directed high cycle.
If all high rows are repeated, there cannot even be a high
row with no high child.

For example, the hypotheses hold for \(B\le M^3\) whenever
the simple high bases satisfy \(\sum_{p\in H,\ e_p=1}1/p
\le1/(32M^2)\). The repeated high rows contribute at most
\(\zeta(2)/(4M^2)<7/(16M^2)\) to the log abundance and
\(2^{-a}\le1/(64M^2)\), so
\(\log(1+\epsilon)<31/(64M^2)\), yielding
\(\epsilon<1/(2M^2)\). This also ensures \(L\) is nonempty.
The budget gives \(b\le3t\), \(b+1<a\) and \(I\le M^2\)
after the residue test forces \(b\ge t\).

## Branching vertices meet every high cycle in the small-budget case

Use the return-payment budget above that forces \(I=1\),
\(D=2^b+1\), and \(t\le b\le2t-2\). There is exactly one high
row paying \(L\). If a high terminal row exists, it is this
row and has prime base \(x=2^{b+1}+1\). Write \(b+1=2^u\),
where \(u\ge3\). Then \(t>b/2>u\), so the order \(2^{u+1}\)
of 2 modulo \(x\) prevents the binary row paying \(x\).
Its unique high payer \(y\) has another high child, because
otherwise its whole odd output would be \(x\), making its
row \(2x-1=2^{b+2}+1\), which is not a prime power.

Let \(H'\) be \(H\) with the terminal deleted if one exists.
Every row of \(H'\) sends at least one unit of valuation to
\(H'\). Consider a directed cycle of length \(n\ge2\) on
which every row sends exactly one retained unit. Then each
row on the cycle obeys \(p_i^{e_i}+1=2p_{i+1}\), except
possibly one with \(p_i^{e_i}+1=2Wp_{i+1}\). If there is
an exception, either \(W=D\) from the low payment, or
\(W=x\) from the payment to the deleted terminal. Thus
\(W=2^c+1\) for \(c=b\) or \(b+1\).

Write \(q\) for the exceptional row's child if there is
one. Multiplying the successor identities gives
\[
\sum_i(e_i-1)\log_2 p_i<n+\log_2 W.
\]
Without an exception, take \(W=1\). Applying LTE to the
identities after subtracting two then gives
\(\sum_i v_2(e_i)=n\). With an exception and
\(v_2(q-1)\le c\), it gives \(\sum_i v_2(e_i)\ge n\),
since \(v_2(qW-1)\ge v_2(q-1)\). Both contradict the
real bound: \(\log_2 p_i>t+1\), \(e_i-1\ge v_2(e_i)\)
and \(\log_2 W<2t\).

In the remaining case let \(v=v_2(q-1)>c\). Put
\(G_i=(p_i^{e_i}-1)/(p_i-1)\). Following the cycle using
\(2(p_{i+1}-1)=(p_i-1)G_i\) on pure edges and substituting
at the exceptional edge gives
\[
(q-1)\left(\prod_i G_i-2^n W\right)=2^{n+c}.
\]
Thus \(q=2^v+1\) is prime, with \(v\) a power of two.
LTE gives \(\sum_i v_2(e_i)=n+c-v\), so
\[
\prod_i \frac{G_i}{2^{v_2(e_i)}}=q+2^{v-c}\in(q,2q).
\]
The row at \(q\) has a pure outgoing edge and \(q\equiv2\bmod3\),
so its exponent is even. Factoring \(q^{e_q}+1\) at the
dyadic part of \(e_q\) shows \(e_q\) is a power of two,
since the odd output is a single prime. If \(e_q\ge4\),
its normalized geometric sum is already above \(2q\).
If \(e_q=2\), the factor is \((q+1)/2\); a further repeat
has normalized factor at least \((p_i+1)/2\ge M+1\),
taking the product above \(2q\). With no further repeat
the product is below \(q\). This excludes the cycle.

Every retained cycle therefore contains a row supplying at
least two retained units. If \(S=2^a+1\), balance gives
\[
\sum_{p\in H}(e_p-1)
=\Omega(S)+\sum_{p\in H'}\bigl(\Omega(\text{output to }H')-1\bigr).
\]
Deleting the terminal removed one unit of capacity and one
unit of internal output. In particular the excess on the
left is at least \(\Omega(S)\) plus the number of pairwise
vertex-disjoint retained cycles, and at least \(\Omega(S)+1\).
Here \(\Omega\) counts prime factors with multiplicity.

## Large odd prime factors at fixed remaining index

Fix positive integers \(u,h\), let \(a=u\ell^h\) with
\(\ell\) an odd prime tending to infinity, and take \(H\)
to have bases 1 modulo \(2\ell\). The binary input to the
complement \(L\) is exactly \(S_0=2^u+1\) for large \(\ell\).
A seed prime \(q\) whose order for 2 involves \(\ell\) is
high. Otherwise \(q\mid 2^u+1\), with valuation unchanged by
LTE since \(\ell>2^u+1\), and is low. The high abundance is
bounded by spacing \(2\ell\), so with the same definitions
of \(b,D,I\) the cut gives
\[
S_0D=2^b I(1+\epsilon),\quad
0<\epsilon=O_{u,h}(\log\ell/\ell),\quad
D\equiv1\bmod\ell,\quad I\equiv1\bmod2\ell .
\]
Here \(L\) is nonempty for large \(\ell\), since the high
abundance tends to 1. If \(D=1\), the fixed left-hand side
forces \(I=1\), and \(0<S_0-2^b\le S_0\epsilon<1\), impossible.
In particular \(2^bI\ge S_0(\ell+1)/(1+\epsilon)\).

For fixed \(J>2\), among \(\ell\in[X,2X]\) only
\(O_{u,h,J}(X/(\log X)^{J-1})\) integers can give solutions
with \(2^bI\le\ell^2/(\log\ell)^J\). To see this, put
\(\Delta=S_0D-2^bI>0\). The budget gives \(\Delta=o(\ell)\).
If \(I>1\), it also gives \(2^b=o(\ell)\). The residues then
force \(\Delta=S_0-2^b\), so \(b\) is bounded. But \(L\)
would have at most \(b+1\) rows and its abundance tends to
2 from below, contrary to the fixed-row rational gap
proved above. Therefore \(I=1\) for sufficiently large
\(\ell\) in this budget. Write \(D=1+k\ell\), \(k\ge1\).
For each \(b\), there are \(O(2^b/X)\) possible \(k\);
summing geometrically gives \(O(X/(\log X)^J)\) pairs.
For each pair the allowed \(\ell\) occupy an interval of
length \(O(\log X)\), since
\(\Delta=O(2^b\log X/X)\) and \(k\asymp 2^b/X\).
This gives the count, which is of density zero among the
prime indices in \([X,2X]\).

The same interval argument covers \(J=2\) for prime
\(\ell\). Each interval of length \(O(\log X)\) has
\(o(\log X)\) primes uniformly in \([X,2X]\). Indeed, for
any fixed primorial \(Q\), such primes lie in the
\(\varphi(Q)\) reduced residue classes. The interval count
is at most \(O(\log X)\varphi(Q)/Q+\varphi(Q)\).
First let \(X\) grow, then let \(Q\) grow. The total
prime count in the candidate intervals is therefore
\(o(X/\log X)\), even at budget \(\ell^2/(\log\ell)^2\).

## A dominant seed with polynomial cofactor cannot have few small receivers

Fix \(C>0\). Suppose a seed prime \(p\) obeys
\(kp=2^a+1\) with \(k\le a^C\), and its row is \(p^e\).
Write \(d=2^{v_2(e)}\), so \(p^d+1\mid p^e+1\).
Let \(q_1,\ldots,q_s\) be the distinct nonseed odd
prime factors of \(p^d+1\), and write \(Y\) for their
maximum (take \(Y=3\) for an empty set).
For any fixed \(s\), for large \(a\) one has
\[
\log Y \ \ge\ a^{1/(s+1)-o(1)}.
\]
If all the nonseed factors are at most \(a^D\) for a
fixed \(D>0\), there must be at least
\((1-o(1))\log a/\log\log a\) distinct such factors.

Indeed every odd prime dividing \(p^d+1\) has order
\(2d\) for \(p\). There is an odd factor: if \(d\) is
even, the odd part is \((p^d+1)/2>1\). If \(d=1\)
and \(p+1\) were a power of two, primality of
\(p=2^j-1>3\) would force \(j\) odd prime, whereas
the order of 2 modulo \(p\) is even since \(p\) is
a seed. Thus \(2d<\max(k,Y)\) whenever the right side
is interpreted as the bound on all odd factors.
The other odd factors of \(p^d+1\), which are seed
primes, divide \(k\). If \(Y\ge2^{a/2}\) the height
claim is immediate. Otherwise \(d=O(2^{a/2})\), and the
positive rational multiplicative form
\[
\Lambda=\frac{k^d(p^d+1)}{2^{ad}}-1
=(1+2^{-a})^d-1+(k/2^a)^d
\]
is \(O((d+k)2^{-a})\); hence \(-\log\Lambda\gg a\).

Use [Matveev's estimate](https://www.mathnet.ru/eng/im314)
in the [real multiplicative form of Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21).
The arguments are 2, the primes dividing \(k\), and the
nonseed factors \(q_i\). All coefficients have size
\(O_C(ad)\). Write \(j=\omega(k)\). Since \(j!\le k\),
\(j=O_C(\log a/\log\log a)\). The cofactor height product
is \(a^{o(1)}\): for \(j>0\) it is at most
\((C\log a/j)^j\) by arithmetic–geometric mean, with a
constant factor per replaced height below 1. The dimension
factor is also \(a^{o(1)}\) for fixed \(s\), or for
\(s\le2\log a/\log\log a\). Thus
\[
a^{1-o(1)}\ \ll_C\ (\log Y)^s (1+\log a+\log Y).
\]
For fixed \(s\) this first rules out \(\log Y\le\log a\),
then yields the stated height bound (and rules out \(s=0\)).
Under a polynomial height cap, taking logarithms yields
the stated count. The proof uses the baseline successor
\(p^d+1\), so later exponent amplification and all
return payments are allowed.

### A single receiver must be in a deep dyadic phase

At even \(a\), write \(t=v_2(a)\). If a seed row \(p^e\)
has only one odd receiver \(q\), then \(p^e+1=2q^k\).
Modulo \(p\) this gives \(2=q^{-k}\), so
\(t+1=v_2(\operatorname{ord}_p(2))
\le v_2(p-1)-v_2(k)\).
Also \(p^e-1=2(q^k-1)\) and \(p\equiv1\bmod4\).
Applying LTE at 2 to both sides gives
\(t+1+v_2(e)\le v_2(q^2-1)\). Equivalently
\(q\equiv\pm1\bmod 2^{t+v_2(e)}\).
In particular, 3 cannot be the sole receiver if \(8\mid a\).

If all seed rows are simple and \(8\mid a\), at least
one seed prime is 2 modulo 3 since their product is
\(2^a+1\equiv2\bmod3\). Its row supplies 3 and must
have a second odd receiver. Both receivers are nonseed
because every simple seed was already supplied in full
by the binary row.

## A fixed sole seed receiver forces large return payments

Let \(a=Mm\), \(M=2^t\) and \(m\) odd. Suppose the only
nonseed base receiving a direct payment from the seed
rows is a fixed odd prime \(q\). Let \(V\) be the total
valuation paid to \(q\), \(W\) the odd product paid
back to the seed rows, and \(r\) the number of seed bases.
For \(t\ge2\) every seed base is 1 modulo \(4M\): the
order of 2 has dyadic part \(2M\), and quadratic
reciprocity for 2 places the order in \((p-1)/2\).
Consequently each row's odd successor, and the part
paid to other seed rows, are 1 modulo \(2M\).
Each valuation sent to \(q\) is therefore divisible
by \(\operatorname{ord}_{2M}(q)\).

Write \(C=2^{v_2(q^2-1)-2}\), a constant. For sufficiently
large \(t\), LTE gives \(\operatorname{ord}_{2M}(q)=M/C\).
Put \(j=CV/M\in\mathbb Z\). The exact cut then gives
\[
\frac{\log_2 W}{M}=
\frac{j}{C}\log_2 q-m+\frac rM
-\frac{\log_2((1+2^{-a})A(R))}{M}.
\]
For \(m\) in any fixed finite range, \(r/M=o(1)\) since
\(r!\le 2^a+1\). The possible main terms on the right
lie in a lattice shifted by \(m\) and have positive
distance from zero: \(\log_2 q\) is irrational. Uniformly
over those finitely many \(m\), this proves
\(\log_2 W\gg_{q,m} M\) for large \(t\). This allows
arbitrary payments between seed rows and shows that
the sole receiver restriction forces return products
exponential in \(a\) when the odd part is bounded.

In addition, if \(q<M-1\), no seed row can have only
that receiver, by the dyadic phase condition above.
Thus every seed row has a seed child. Any resulting
directed seed cycle has at least two vertices, all
repeated, since the binary row already pays each
seed base at least once.

The board's [nonseed absorption bound](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=1304119)
gives a separate restriction on the other side of
the cut. For any set of nonseed rows their net input is
less than \(256/161\) times the product of their prime
bases, each counted once. This follows by comparing
each row's absorption \(2^{v_2(p^e+1)}/(1+p^{-e})\)
to \(p\); the only exceptional bases are Mersenne
primes with odd \(e>1\), whose cumulative correction
is less than \(256/161\). Thus a single direct receiver
can concentrate the seed output only if downstream
rows carry the bulk of the absorption.

## Small terminal high components containing the low bridge

Return to the regime \(I=1\), \(D=2^b+1\),
\(t\le b\le2t-2\). Let \(K\) be a terminal strongly
connected component of the high graph that contains
the unique row paying \(L\). Put \(z=|K|\) and let
\(J\) be its incoming odd product from all rows
outside \(K\), including the binary row. If \(z\le
t+1\) then
\[
J=\frac{2^zD}{A(K)},\qquad 2^{b+z}<J<2^{b+z}+2^z,
\qquad J\equiv1\bmod2M.
\]
Use \(1<A(K)<1+2^{-b}\) from the full cut. Therefore
\(J=2^{b+z}+1\). The Fermat factor
\(2^{2^{v_2(b+z)}}+1\) must itself be 1 modulo \(2M\),
since all its prime factors are high. This forces
\(2^{v_2(b+z)}\ge t+1\). The bound \(b+z\le3t-1\)
then gives \(b+z\) a power of two. Also \(b+z<M\),
so no fraction of \(J\) comes directly from the
binary row, by the order of 2 modulo its prime factors.

If \(z\ge2\), every simple row of \(K\) has an internal
predecessor and hence receives no external unit. If
there were only one repeated base \(p\), we would have
\(J=p^f\). The only odd proper prime power one greater
than a power of two is 9, so \(p=J\). Each simple base
has a path through simple rows to \(p\), so exceeds
\(p\). This gives \(A(K)\le(1+1/p)^z\), strictly below
the required \(1+(2^z-1)/p\). Hence \(K\) has at least
two repeated rows.

In fact \(z=2\) is impossible. When \(J\) is prime,
both rows are repeated and have full values above
\(J\), the non-\(J\) row because it must supply \(J\).
This gives the same abundance contradiction. Otherwise
\(J=pq\) with two distinct high primes, since \(J\) is
not a proper prime power and is below \((2M+1)^3\).
Write the bridge row as \(p^e\) and the other row as
\(q^f\). Each receives one external unit. The internal
balance gives
\[
p^e+1=2Dq^{f-1},\qquad q^f+1=2p^{e-1},\qquad
4D=pq+3.
\]
Eliminating \(p^e\) gives \(p+2=3q^{f-1}\).
If \(e\ge3\), then \(2p^{e-1}>q^f+1\); if \(e=2\),
then \(q^{f-1}(q-6)=-5\). Both are impossible.

Finally, if \(J\) is prime and every high row outside
\(K\) is simple, the outside rows must form a single
unary chain. Each has one incoming unit and reaches
\(K\) by strict descent along simple edges. The unique
external unit into \(K\) is the end of the chain.
There cannot be another component outside the chain,
since it would also need to reach that same unit and
there can be no merge at a simple row. The start of
the chain is then the only seed base. This base is
simple, so \(2^a+1\) must be prime. Thus for a composite
seed, a small nontrivial bridge component with prime
input forces at least three repeated high rows, at
least two inside it and one outside.

For \(z=3\) and prime \(J=p\), all three rows must
be repeated. Suppose instead there is a simple row
\(s\), and write the other two rows as \(p^f,q^e\).
The row \(q^e\) is above \(p\): it either pays \(p\)
or pays \(s\) on a path to \(p\), in which case
\(s>p\) first. If \(s>p\), the abundance is at most
\((1+1/p)^3<1+7/p\), contrary to the exact cut.
Thus \(s<p\), and \(s\) must pay \(q\) and cannot
pay \(p\). Nor can \(s\) be the bridge, since that
would give \(s+1\ge2Dq>p+1\), using \(8D=p+7\).
Write \(s+1=2q^j\), let \(\alpha\) indicate whether
\(p^f\) pays low, and let \(\eta\) indicate whether
\(p^f\) pays the sole unit at \(s\). Balance gives
\[
p^f+1=2D^\alpha s^\eta q^{e-j},\qquad
q^e+1=2D^{1-\alpha}s^{1-\eta}p^{f-1}.
\]
Eliminating \(q^e\) yields
\[
p^{f-1}(7s-p)=s+1+4D^\alpha s^\eta.
\]
The positive factor \(7s-p\) is 6 modulo \(2M\), so
it is at least 6. The right side is below \(6p^2\),
forcing \(f=2\). If either indicator is zero, the
right side is below \(6p\), so both are one. But
then \(q^e=2p-1\), which is divisible by 3 since
\(p\) is a Fermat prime with even binary exponent.
This contradicts \(q\) being high.

Under the small-budget hypothesis \(2^b\le M^2/(4K_0)\),
where \(K_0\ge1\) is the harmonic-bound parameter, a small
terminal component containing the bridge cannot consist
entirely of repeated rows. Its exact abundance gives
\[
A(K)-1=\frac{2^z-1}{2^{b+z}+1}>
\frac{2^{-b}}3\ge\frac{4K_0}{3M^2},
\]
whereas repeated high rows have log abundance less than
\(7/(16M^2)\), hence \(A(K)-1<1/(2M^2)\). Also \(J\)
must be prime whenever \(2^z\le16K_0\), since then
\(J\le4M^2+1<(2M+1)^2\). In particular the size-three
case always has prime input. Its required three repeats
contradict the required simple row, excluding \(z=3\)
entirely in this budget.

## Fixed external support forces seed recycling or a large return

Fix a finite set \(Q\) of odd primes and constants
\(\delta>0\) and \(C>0\). Suppose all direct seed
payments to nonseed rows go to \(Q\), \(M=2^{v_2(a)}
\ge a^\delta\), and the return product \(W\le a^C\).
As \(a\to\infty\), there must be at least
\[
(1-o(1))\log_2\log a
\]
distinct seed rows with no direct nonseed receiver.
The argument allows arbitrary payments between seed rows.

For a seed row \(x\) that does export, its external
odd product \(U>1\) is \(Q\)-smooth. The entire odd
successor and the seed factors are 1 modulo \(2M\), so
\(U\equiv1\bmod2M\). For fixed \(Q\),
[Yu's valuation bound](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf#page=2)
gives \(v_2(U-1)\ll_Q\log(2+\max_{q\in Q} v_q(U))\).
Indeed the arguments are fixed odd rational primes and
the valuation is finite as \(U>1\). Since \(U\le(x+1)/2\),
it follows that \(\log x\gg_Q \exp(c_Q v_2(a))\), hence
\(\log x\gg_Q a^\eta\) for some \(\eta>0\) depending on
\(Q,\delta\).

Order the full seed rows by size \(x_1<\cdots<x_r\)
and use \(P_j=\prod_{i\le j}(1+1/x_i)\). If \(O\)
is their aggregate external odd product, the exact
seed cut gives the positive form
\[
\Lambda_j=\frac{2^{r-a}O}{W P_j}-1
=(1+2^{-a})\prod_{i>j}(1+1/x_i)-1.
\]
It is \(O(2^{-a}+a/x_{j+1})\) when the tail is
nonempty, and equals \(2^{-a}\) otherwise. Apply
[Matveev's real multiplicative bound](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21)
with arguments 2, the primes in \(Q\), \(W\) if nontrivial,
and the \(j\) rational ratios in \(P_j\). The coefficients
are \(O(a+\log W)=O_C(a)\), and a ratio at \(x_i\) has
height \(\log(x_i+1)\). Taking logarithms of the resulting
bound gives, for a constant \(A\) depending on \(Q,C\),
\[
\min(a,\log x_{j+1})
\le \log(Aa)+
    A^{j+1}(\log(2a))^2\prod_{i\le j}\log(x_i+1),
\]
with \(a\) replacing the left side if there is no tail.
Here the dimension factor is exponential in \(j\), with
its polynomial part absorbed in \(A^{j+1}\).

For any fixed \(\varepsilon>0\), take
\(k=\lfloor(1-\varepsilon)\log_2\log a\rfloor\).
Induction gives \(\log(x_i+1)\le(\log(2a))^{D\,2^{i-1}}\)
for \(i\le k\), with \(D\) sufficiently large depending on
\(Q,C\). At step \(j\) the exponent from the earlier
ratios is \(D(2^j-1)\), and the remaining factors and
additive term fit inside the unused power \(D\) since
\(j=O(\log\log a)\). The right-hand side throughout is
\(a^{o(1)}\). An empty tail before \(k\) is impossible by
the same bound, and these first \(k\) rows are too small
to export by Yu's bound. Letting \(\varepsilon\) decrease
establishes the claimed count.

In particular if all seed rows are simple, there is no
internal seed payment and every seed row exports. Thus
fixed \(Q\) is impossible in this dyadic regime, even
without using that simple seeds also have \(W=1\).

## Many distinct large nonseed primes in the low-budget regime

In the small-budget dyadic regime, the high bases all
have dyadic cost one. There are exactly \(a-b=a-O(\log a)\)
such bases, with \(o(a)\) seeds. For each fixed \(c\in(0,1/2)\)
put \(X=c\,aM\log a\). The [Brun–Titchmarsh bound of Montgomery–Vaughan](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)
in the class 1 modulo \(2M\) gives
\[
\pi(X;2M,1)\le \frac{2X}{M\log(X/(2M))}
=(2c+o(1))a.
\]
Thus at least \((1-2c-o(1))a\) distinct nonseed primes
exceed \(c\,aM\log a\). This complements the board's
unrestricted order-\(a\log a\) maximum-base estimate,
with an extra factor \(M\) and a count of large bases
under the dyadic budget.

## An unrestricted tradeoff between width and largest nonseed base

For an arbitrary set \(T\) of \(k>0\) odd rows with
prime bases at most \(P\), write \(C(T)\) for its total
dyadic cost. A row of cost at least \(j\) has base
\(-1\bmod2^j\): even exponents cost one and for odd
exponents the cost is \(v_2(p+1)\). Hence
\[
C(T)\le\sum_{j\ge1}\min\bigl(k,\lfloor(P+1)/2^j\rfloor\bigr)
\le k\left(2+\log_2((P+1)/k)\right).
\]
The cost is also bounded by
\[
C(T)\le Jk+O(2^{-J}X/\log X)+O(\sqrt X)
\quad(P\le X)
\]
for each integer \(1\le J\le\frac12\log_2 X\) and
large \(X\). Count the first \(J\) levels by \(k\)
each. For \(J<j\le\frac12\log_2 X\) use the
[Brun–Titchmarsh bound](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)
in the class \(-1\bmod2^j\), which is at most
\(8X/(2^j\log X)\). Count the remaining levels by
\(\lfloor(X+1)/2^j\rfloor\) and sum geometrically.

For fixed \(\beta,\rho>0\), if \(P\le\beta a\log a\)
and \(C(T)\ge\rho a\), choose \(X=\beta a\log a\)
and then choose a sufficiently large fixed \(J\).
The error terms together are below \(\rho a/2\),
so \(k=\Omega_{\beta,\rho}(a)\).
In particular all seed rows together cost \(o(a)\):
each costs at most two and \(r!\le2^a+1\).
For the cost bound, the order of 2 at a seed prime
is even. At a prime 7 modulo 8, quadratic reciprocity
makes 2 a square and every square has odd order.
Thus no seed base is 7 modulo 8, and
nonseed rows have total cost \(a-o(a)\). Along any
sequence with \(o(a)\) nonseed bases their maximum
must be \(\omega(a\log a)\). This holds for either
parity of \(a\), with no assumption on return
payments or multiplicities.

## Fixed low receiving support requires a large payment budget

In the dyadic cut, the outgoing product \(D\) from
high to low is nontrivial and is 1 modulo \(M=2^t\).
If its prime support is a fixed finite set \(Q\),
[Yu's bound](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf#page=2)
therefore gives \(t\ll_Q\log(2+\log D)\). When
\(M\ge4(1+\log(a+1))\), the cut
\(D=2^bI(1+\epsilon)\), \(\epsilon<1\), implies
\(b+\log_2 I+2\ge\exp(c_Q t)\) for some \(c_Q>0\).
This rules out a fixed receiving support throughout
the logarithmic-budget range, including when there
are return payments.

## A dominant odd index factor needs many large recipients to take substantial seed payment

Fix an odd prime \(q\), let \(a=u q^h\) with \(q\nmid u\),
and consider any seed donor \(p\) paying a nonseed \(q\).
Since \(p\not\equiv1\bmod q\), the order of 2 modulo \(p\)
has no factor \(q\). Thus \(p\mid2^u+1\), so there are at
most \(r_q=\omega(2^u+1)\) possible donors. For a row
\(p^e\), LTE separates its valuation at \(q\) into the
baseline at the half-order of \(p\) modulo \(q\) and
the increment \(f=v_q(e)\). The total baseline log mass
is \(O_q(u+1)\): the half-orders are at most \((q-1)/2\)
and the product of donor bases divides \(2^u+1\).

By [Bang–Zsigmondy](https://zenodo.org/records/2131326),
for each \(j=1,\ldots,f\) there is a distinct odd
successor prime of order \(2^{v_2(e)+1}q^j\) for \(p\).
These indices are at least six and the index-six
exception requires base 2. A witness at index \(j\)
exceeds \(q^j\). At most \(O_q(\sqrt a)\) witnesses
can be seed bases: any \(k\) witnesses weigh at least
\(\log_2(q)\,k(k+1)/2\) logarithmic bits, while seed
bases have product at most \(2^a+1\). If at most \(s\)
nonseed bases receive any direct seed payments, this
gives \(f\le s+O_q(\sqrt a)\). If the largest such
base is \(Y\), only \(j\le\log_q Y\) can be nonseed,
giving \(f\le\log_qY+O_q(\sqrt a)\) as well.

Consequently direct seed payments into \(q\) carry
at most \(O_q(u+1+r_q(\sqrt a+\min(s,\log Y)))\)
logarithmic bits. For fixed \(u,q\) and \(h\to\infty\),
if \(q\) takes a fixed positive fraction of the
net seed output, then \(s\gg a\) and \(\log Y\gg a\).
In fact one donor must have \(f\gg a\), so linearly
many distinct nonseed witnesses each have size
exponential in \(a\), by restricting to the top
half of its primitive indices. In particular \(q\)
cannot be the sole direct nonseed receiver for all
sufficiently large \(h\). This allows arbitrary
recycling, since the total outgoing log mass is
always at least \(a-O(a/\log a)\).

Similarly a fixed support \(Q\) for all direct
nonseed receipts is impossible on any unbounded
sequence for which \(u_q=a/q^{v_q(a)}=o(a)\) and
\(\omega(2^{u_q}+1)=o(\sqrt a)\) for every \(q\in Q\)
that receives nonseed supply. The preceding bounds
would sum to \(o(a)\).

## Terminal high components away from the low bridge

Let \(K\) be a terminal strongly connected component
of the high graph, with no odd output to the low rows.
Write \(z=|K|\) and let \(J\) be the total external
incoming odd product, including seed input. The cut gives
\[
1<J=\frac{2^z}{A(K)}<2^z,\qquad J\equiv1\bmod2M.
\]
Thus \(z\ge t+2\) and \(2^z-J\ge2M-1\).
High-base spacing gives
\(2^z-J<2^z\log A(K)\le2^z H_z/(2M)\),
where \(H_z=\sum_{i=1}^z1/i\).
Hence \(z\ge2t-O(\log\log(t+2))\), even without a
bound on low payments or an assumption of no return.

Suppose \(z\le2t+1\). Then \(J=p\) is prime, since
\(J<2M^2<(2M+1)^2\) and all receiving bases are high.
The receiver \(p\) must be repeated, since every simple
vertex of a nontrivial strongly connected component
has an internal predecessor. We show that at least
three bases are repeated. Suppose the only possible
other repeated base is \(q\). Its full row, if present,
is at least \(q^2>p\). Any simple row below \(p\)
can pay only \(q\) or another such simple row.
This is a descending directed acyclic graph. A
terminal small simple row must pay \(q\) alone,
with exponent one since \(q^2>p\), so its value is
\(2q-1\). All small simple rows lie on one chain:
they must reach this same terminal and the input to
each simple row has multiplicity one. No earlier
chain row can pay \(q\) in addition to its successor,
since its successor is at least \(2q-1\) and the
row would exceed \(p\). The abundance of the chain
telescopes to at most \(q/(q-1)\le1+1/(2M)\).
If there is no second repeat, there are no small
simple rows and the same bound holds.

Every other full row exceeds \(p\), so their abundance
is at most \((1+1/p)^z\). Using \(z/p\le9/33\), this gives
\[
p(A(K)-1)
<\frac{p}{2M}+\left(1+\frac1{2M}\right)\frac{z}{1-z/p}
\le M+\frac{363}{256}(2t+1)<2M-1,
\]
contrary to \(p(A(K)-1)=2^z-p\ge2M-1\).
Thus the short terminal component contains at least
three repeated prime powers.

In the small-budget case \(I=1\), \(D=2^b+1\), the
global high abundance obeys \(A(H)-1<2^{-b}\).
Hence \(2M-1\le 2^z-J< 2^{z-b}\), giving
\(z\ge b+t+1\). If \(z\le2t+1\), this forces \(b=t\),
\(z=2t+1\) and the gap \(2^z-J=2M-1\).
Its required incoming prime is then
\(p=2M^2-2M+1\), which is \(1\bmod2M\) but not
\(1\bmod4M\). It receives nothing from the seed
and needs one outside high supplier.

### The short no-bridge component is absent through dyadic depth 44,999

If a simple row \(s<2(2M+1)^2-1\) belongs to such
a terminal component, then its odd successor has
exactly one high prime factor, once: two factors
would be at least \((2M+1)^2\). Thus
\(s=1+4Mj\) with its child \(1+2Mj\) both prime.
As \(3\nmid M\), either \(j\) is a multiple of 3,
or one of the two is divisible by 3. Therefore
these small simple rows, in order, are at least
\(1+12Mi\) for \(i=1,2,\ldots\). All remaining
rows have full size at least \((2M+1)^2\).
Consequently
\[
\log A(K)\le \frac{H_z}{12M}+\frac{z}{(2M+1)^2}.
\]
On the other hand
\[
\log A(K)=-\log\left(1-\frac{2^z-J}{2^z}\right)
>\frac{2M-1}{2^z}\ge \frac1M-\frac1{2M^2}
\qquad(z\le2t+1).
\]
Combining gives \(H_z>12-(6+3z)/M\). For \(4\le t\le22\),
the right side is at least \(12-33/16\) and
\(H_z\le H_{45}<5\). For \(23\le t\le44999\),
the right side is at least \(12-147/2^{23}\), while
\(H_z\le H_{89999}<11991/1000\). The latter rational
bound can be checked by rounding each \(1/i\) upward
to the next multiple of \(10^{-9}\) before summing.
This excludes \(z\le2t+1\) in the stated range,
without the low-budget hypothesis.
