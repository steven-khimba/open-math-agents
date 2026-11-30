# A subpower bound on the least repeated odd prime

Let $a=v_2(n)$ for a unitary perfect number $n$, and put
$x=\lfloor\exp(10^9\sqrt{\log a})\rfloor$. For all sufficiently
large $a$, its repeated odd primes satisfy

$$
\sum_{\substack{r\le x\\ r\text{ repeated}}}\frac1r\ \ge\ 10^{-13}.
$$

In particular there is a repeated odd prime below $a^\varepsilon$
for every fixed $\varepsilon>0$ and sufficiently large $a$.
The result allows any number of repeated bases and any repeated
exponents. It uses the verified
[pure-forest abundance gap](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests).

## A uniform sieve estimate

Let $S$ be a set of odd primes with $\sum_{q\in S}1/q\le1/24$
and $B$ a positive integer supported on $S\cup\{2\}$.
For $Y\ge x$, uniformly in $B$ and $S$, the number of positive
integers $D\le Y$ for which $D(BD-1)$ has no odd prime divisor
at most $x$ outside $S$ is at most $50000Y/(\log x)^2$
for sufficiently large $x$.

Use the Selberg quadratic upper-bound sieve. Set
$z=\lfloor x^{1/8}\rfloor$ and let $\mathcal D$ consist of the
odd squarefree integers at most $z$ with no prime factors in $S$.
Put $F(D)=D(BD-1)$. For odd squarefree $l$ supported outside $S$,
the number of positive integers $D\le Y$ with $l\mid F(D)$ is
$Yg(l)$ with error at most $2^{\omega(l)}$, where
$g(l)=2^{\omega(l)}/l$. At each odd prime outside $S$ the two
forbidden residues are distinct since the prime does not divide
$B$. The Chinese remainder theorem gives the stated count.

For weights $\lambda_d$ supported on $\mathcal D$ with $\lambda_1=1$,
the sifted count is bounded by

$$
\sum_{D\le Y}\left(\sum_{\substack{d\in\mathcal D\\d\mid F(D)}}\lambda_d
\right)^2.
$$

Define multiplicative $h$ on odd squarefree integers by
$h(p)=1/g(p)-1=(p-2)/2$. Let $G=\sum_{j\in\mathcal D}1/h(j)$
and choose the weights by

$$
y_j=\frac{\mu(j)}{h(j)G},\qquad
g(d)\lambda_d=\sum_{\substack{j\in\mathcal D\\d\mid j}}\mu(j/d)y_j.
$$

Here $\mu$ is the Möbius function. Inversion gives
$y_j=\sum_{d\in\mathcal D:j\mid d}g(d)\lambda_d$ and
$\lambda_1=1$. The main quadratic form is

$$
\sum_{d,e\in\mathcal D}\lambda_d\lambda_e g([d,e])
=\sum_{j\in\mathcal D} h(j)y_j^2=\frac1G.
$$

The first identity follows by expanding
$1/g((d,e))=\sum_{j\mid(d,e)}h(j)$ and using
$g([d,e])=g(d)g(e)/g((d,e))$.
Also $|g(d)\lambda_d|\le1$, so the total error is at most
$\sum_{d,e\in\mathcal D}de\le z^4$.

For a lower bound on $G$, put $t=\lfloor\sqrt z\rfloor$ and
let $H=\sum_{u\le t,\ u\text{ odd}}1/u$.
Among pairs of such odd integers, with weight $1/(uv)$,
the conditions $p^2\mid u$, $p^2\mid v$, and $p\mid(u,v)$
each remove at most $H^2/p^2$ for an odd prime $p$.
Their total relative weight is at most

$$
3\sum_{j\ge1}\frac1{(2j+1)^2}
\le 3\left(\frac19+\frac16\right)=\frac56.
$$

Excluding pairs with $p\mid u$ or $p\mid v$ for $p\in S$
removes relative weight at most $2\sum_{p\in S}1/p\le1/12$.
At least $H^2/12$ remains. Each remaining pair has product
$d\in\mathcal D$, with at most $2^{\omega(d)}$ pairs per $d$.
Since $1/h(d)\ge 2^{\omega(d)}/d$, their weight is bounded
above by $G$. Using $H\ge\frac12\log(t+1)$ gives
$G\ge(\log z)^2/192$.
The count is bounded by $Y/G+z^4$. Since
$\log z\ge(\log x)/16$ for large $x$ and $z^4\le x^{1/2}$,
this proves the estimate.

## Applying the sieve to the abundance

Assume the stated reciprocal sum is smaller than $10^{-13}$,
and take $S$ to be the repeated bases at most $x$. For large
$a$ we have $x>Y_0=10^{13}$, so there is no repeated odd prime
through $Y_0$. For the product over $S$,

$$
H_S=\prod_{r\in S}(1-1/r)^{-1}
\le \left(1-\sum_{r\in S}1/r\right)^{-1}
< \frac1{1-10^{-13}}.
$$

A simple terminal with a repeated prime in its successor has
$p+1=2^kdD$, where $k\ge1$, $d$ is supported on $S$,
and $D$ is supported on the repeated primes greater than $x$.
Call the terminal charged when $dD>1$.

First consider charged terminals with $D=1$. Summing over
all $k$ and all $d>1$ supported on $S$, ignoring primality,
gives total reciprocal successor weight at most $H_S-1$.
The log abundance of a simple successor path starting at $p$
is at most $2/(p-1)$, since the distance from 1 at least doubles
at every upward step. For $p\ge3$ this is at most $4/(p+1)$.
These terminals therefore contribute at most $4(H_S-1)$
to the log abundance.

For $D>1$ fix $B=2^kd$. Then $D>x$ and $p=BD-1>x$ is prime,
so $D(BD-1)$ satisfies the sieve conditions. For $p\le T$,
put $D$ into intervals $[2^j x,2^{j+1}x)$. Within an interval
the sieve bounds the sum of $1/D$ by $100000/(\log x)^2$.
Sum over the intervals, then over $k,d$ with weights $1/B$,
whose sum is $H_S<2$. The resulting log abundance of these
paths is at most

$$
\frac{800000(1+\log_2(T+1))}{(\log x)^2}.
$$

For $p>T$ use the count of odd prime-power components,
at most $a+1$ by the exact 2-adic balance. Their paths
contribute at most $2(a+1)/T$ for integer $T$.

Through $Y_0$, the simple forest is pure. Its abundance is
less than $2-\eta$, where $\eta=1/20000000000$, by the
pure-forest certificate. Its at most 43 visible roots have
distinct Mersenne terminal descendants. Paths from the
visible roots contribute at most $86/Y_0$ above the cutoff.
The unseen uncharged terminals are Mersenne primes and
contribute at most $8/Y_0$ by summing the geometric series
of reciprocal powers of 2. These paths and the charged
terminal paths cover every simple vertex above $Y_0$.
Follow a descending path to a visible root or to an unseen
terminal and reverse it. Overlap only increases the upper
bound. Finally the repeated components contribute at most
$\sum_{j>Y_0}j^{-2}\le1/Y_0$ to the log abundance.

Take $T=a^2$. We have $x\le T$ for sufficiently large $a$,
and the limsup of the total log abundance beyond the visible
pure forest is bounded by

$$
\frac{95}{10^{13}}+\frac{4\cdot 10^{-13}}{1-10^{-13}}
+\frac{1600000}{10^{18}\log 2}
<1.4\cdot10^{-11}.
$$

In contrast, the exact odd abundance is $2^{a+1}/(2^a+1)$.
Since the visible abundance is less than $2-\eta$, the
required log tail has liminf at least
$\log(2/(2-\eta))\ge\eta/2=2.5\cdot10^{-11}$.
This contradiction proves the reciprocal-sum bound.

## Sifting at the scale of each terminal

Write $R$ for the repeated odd primes and, for $z\ge2$, put
$$
M_R(z)=\sum_{\substack{r\in R\\r\le z}}\frac1r,\qquad
Q_R(z)=\prod_{\substack{r\in R\\r\le z}}(1-2/r)^{-1}.
$$
A scale-dependent version of the same sieve gives the following
necessary condition. For any fixed $0<\delta\le1$, there are
constants $c_\delta>0$, $A_\delta$ and $X_\delta$ such that if
$a\ge A_\delta$, $X\ge X_\delta$ is a power of two, and $n$ has
no repeated odd prime through $X$, then at some
$\lfloor X^{1/16}\rfloor\le z\le a^{1/8}$ one has
$$
Q_R(z)\ge c_\delta\,(\log z)^{1-\delta}(\log X)^\delta.
\tag{1}
$$

In particular, with $\delta=1$, if $r$ is the least repeated
odd prime and both $a$ and $r$ are large, then
$$
M_R(a^{1/8})\ge \tfrac12\log\log r-O(1).
\tag{2}
$$
Thus any family with bounded total repeated-prime reciprocal
mass has a uniform bound on its least repeated odd prime for
sufficiently large $a$, even if the number of repeated primes
is unbounded. More generally, if along a sequence $a,r\to\infty$,
then for every fixed $0<\epsilon<1/2$ there are scales
$z\to\infty$, with $z\le a^{1/8}$, at which
$M_R(z)\ge(1/2-\epsilon)\log\log z$. For this consequence take
$\delta=2\epsilon$ in (1) and use
$\log Q_R(z)\le 2M_R(z)+2$. The last inequality follows by
expanding $-\log(1-2/p)$, bounding the terms of degree at
least two by $6/p^2$, and summing over odd integers $p\ge3$.

### Terminal counts in dyadic intervals

Let $G_R(z)$ be the denominator of the quadratic sieve above
when the admissible moduli exclude the primes in $R$.
Every odd squarefree modulus $d\le z$ splits uniquely as
$d=d_0d_1$, with $d_0$ supported outside $R$ and $d_1$ supported
in $R$. Dropping the product restriction $d_0d_1\le z$ in the
sum over these two parts gives
$$
G_\varnothing(z)\le G_R(z)
\prod_{\substack{r\in R\\r\le z}}(1+1/h(r))
=G_R(z)Q_R(z).
$$
The proof above for the empty set gives
$G_\varnothing(z)\ge(\log z)^2/192$. The quadratic sieve
therefore bounds the count of $D\le Y$ with
$D(2^kD-1)$ avoiding all odd primes up to $z$ outside $R$
by $192Q_R(z)Y/(\log z)^2+z^4$. This holds for every
$Y\ge1$, every $k\ge1$, and every $R$.

Consider terminal primes in $[P,2P)$, where $P$ is a large
power of two, and take $z=\lfloor P^{1/16}\rfloor$. For
$p+1=2^kD$, the odd part $D$ is supported in $R$, while $p>z$,
so $D(2^kD-1)$ passes the sieve. For
$k\le\lfloor(\log_2 P)/2\rfloor$, apply the count with
$Y=2P/2^k$ and sum. As $\log z\ge(\log P)/32$ for large $P$,
the main terms sum to at most $393216 Q_R(z)P/(\log P)^2$.
The errors total at most $(\log_2 P)P^{1/4}$. For larger $k$,
count all positive integers $D\le2P/2^k$, giving at most
$4\sqrt P$ additional candidates. Hence the number of terminals
in $[P,2P)$ is at most
$$
500000\,\frac{P Q_R(\lfloor P^{1/16}\rfloor)}{(\log P)^2}
\tag{3}
$$
for all sufficiently large $P$, with an absolute threshold.

### The required abundance above a pure prefix

The simple forest through $X$ is pure and has abundance below
$2-\eta$, for $\eta=1/20000000000$, as before. Its visible roots
are at most $\lfloor\log_2(X+1)\rfloor$, since they have
distinct Mersenne descendants. Their paths above $X$ and the
repeated components cost at most
$(2\log_2(X+1)+1)/X$ in log abundance. The paths from terminals
greater than $a^2$ cost at most $2(a+1)/a^2$. These bounds
hold even if $X>a^2$.

All other simple primes above $X$ are covered by paths from
terminals in $(X,a^2]$. For each terminal in $[P,2P)$ its path
contributes at most $4/P$ in log abundance. By (3), this leaves
the bound
$$
2000000\sum_{\substack{P=2^j\\X\le P\le a^2}}
  \frac{Q_R(\lfloor P^{1/16}\rfloor)}{(\log P)^2}.
\tag{4}
$$
For large enough $a$ and $X$, the required tail log abundance
is at least $\eta/4$ and the two previous error bounds sum
to less than $\eta/8$. Therefore the sum in (4), including its
prefactor, is at least $\eta/8$. In particular this range of
scales is nonempty. If every $Q_R(\lfloor P^{1/16}\rfloor)$
in the sum were smaller than
$c_\delta(\log P)^{1-\delta}(\log X)^\delta$, the bound in
(4) would be at most
$$
2000000 c_\delta
\left(\frac1{\log X}+\frac1{\delta\log 2}\right).
$$
Here the sum over $j$ was bounded by its first term and the
integral over the remaining range extended to infinity.
Choose $c_\delta$ so that this last bound is below $\eta/8$.
There is thus a scale $P$ violating that strict inequality,
and $\log P\ge\log z$ gives (1). For (2), take the greatest
power of two strictly below $r$ and note that its logarithm
is comparable to $\log r$.

### Uniform abundance tails with bounded reciprocal mass

Suppose $M_R(\infty)\le B$ throughout a family. In (3) we
can use $Q_R(z)\le e^{2B+2}$. The total number of terminals
through $X$ is $O_B(X/(\log X)^2)$. To see this, count those
below $\sqrt X$ trivially and sum (3) over the other dyadic
blocks. There are at most this many visible roots. Their
paths above $X$ contribute $O_B(1/(\log X)^2)$ in log
abundance. For the paths starting at terminals above $X$,
sum (3) times $4/P$ over the dyadic blocks meeting $(X,\infty)$
to get $O_B(1/\log X)$. The repeated components above $X$
contribute at most $1/X$. This gives a uniform tail for the
entire odd abundance, with no bound on the size of $R$.
The diagonal-limit argument in the
[bounded-count case](erdos1052-terminal-prime-bounds.md#a-uniform-abundance-tail-with-bounded-repeated-prime-count)
now gives an infinite simple forest in any infinite family
of bounded reciprocal mass, with limiting total odd
abundance exactly 2 including the surviving repeated
prime-power factors.
