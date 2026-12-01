# A subpower bound on the least repeated odd prime

A [later full-ledger argument](erdos1052-receiving-columns.md#repeated-primes-below-a-power-of-the-logarithm)
strengthens the cutoff below to \((\log(3+a))^C\) for an
absolute \(C\).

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

## The reciprocal mass must come from even exponents

The even-exponent repeated bases already satisfy a version of
(1). Write $E$ for the odd primes with positive even exponent
in $n$ and $U$ for the repeated odd primes with odd exponent,
so $R=E\sqcup U$. Use $M_E,Q_E$ and $M_U,Q_U$ with the same
definitions as for $R$. For every fixed $0<\delta\le1$ there
are constants $b_\delta>0$, $A'_\delta$ and $X'_\delta$ such
that, if $a\ge A'_\delta$, $X\ge X'_\delta$ is a power of two
and there are no repeated odd primes through $X$, some
$\lfloor X^{1/16}\rfloor\le z\le a^{1/8}$ satisfies
$$
Q_E(z)\ge b_\delta(\log z)^{1-\delta}(\log X)^\delta.
\tag{5}
$$
In particular, as $a$ and the least repeated odd prime $r$
grow,
$$
\sum_{\substack{p\le a^{1/8}\\p\text{ odd}\\
                 v_p(n)>0\text{ even}}}\frac1p
\ge \tfrac12\log\log r-O(1).
\tag{6}
$$
For an escaping sequence $a,r\to\infty$, any fixed
$0<\epsilon<1/2$ also gives scales $z\to\infty$ with
$z\le a^{1/8}$ and $M_E(z)\ge(1/2-\epsilon)\log\log z$,
by taking $\delta=2\epsilon$ in (5). In every family with
bounded reciprocal mass of the even-exponent repeated bases,
the least repeated odd prime is bounded for sufficiently
large $a$. The reciprocal mass of the odd-exponent repeated
bases may be unbounded in this hypothesis.

### Sifting all bases with odd exponent

Let $P$ be a large power of two and
$z=\lfloor P^{1/16}\rfloor$. Consider odd primes $p\in[P,2P)$
with odd exponent $e_p$ in $n$, including the simple primes.
The exact balance implies that each odd prime $q\le z$ outside
$R$ divides at most one of the odd-component successors
$p^{e_p}+1$. Indeed its exponent in $n$ is either zero or one.
Since $p+1\mid p^{e_p}+1$, at most $z$ primes in the block
are exceptions to the condition that $p+1$ avoid all $q\le z$
outside $R$. Also $p>z$. Thus, apart from those exceptions,
$D=p+1$ satisfies the sieve condition for $D(D-1)$.
The sieve with two distinct residues, now with $B=1$ and
$Y=2P$, gives a reciprocal sum over the entire block bounded by
$$
\frac{393216 Q_R(z)}{(\log P)^2}+\frac{z^4+z}{P}
\le \frac{500000 Q_R(z)}{(\log P)^2}
\tag{7}
$$
for large $P$. As in (3), the threshold is absolute.

### Preventing growth from odd exponents alone

Suppose for every power of two $X\le P\le a^2$ the value
$Q_E(\lfloor P^{1/16}\rfloor)$ is smaller than
$b_\delta(\log P)^{1-\delta}(\log X)^\delta$.
Choose $b_\delta$ small enough that
$$
500000e^4 b_\delta
\left(\frac1{\log X}+\frac1{\delta\log 2}\right)<\eta/8
\qquad(X\ge2).
\tag{8}
$$
Whenever $M_U(z)\le 1$ at the sieve scale $z$,
$Q_R(z)=Q_E(z)Q_U(z)\le e^4 Q_E(z)$. By (7) and the
same geometric-scale summation as in (4), any collection of
blocks from $X$ through $a^2$ with $M_U(z)\le1$ in each
has total odd-exponent reciprocal sum less than $\eta/8$.

Now $M_U(X)=0$. If there were a first prime $t\le a^2$ with
$M_U(t)>1$, every block from $X$ up to and including the one
containing $t$ would have sieve scale $z<P\le t$. Thus its
sieve scale precedes the first crossing, and $M_U(z)\le1$.
The block sum would then give $M_U(t)<\eta/8$, a contradiction.
So all the blocks meet this hypothesis, and odd-exponent
bases in $(X,a^2]$ contribute less than $\eta/8$ in log
abundance.

Above $a^2$ the odd-exponent bases contribute at most
$(a+1)/a^2$ by the 2-adic balance. The even-exponent bases
above $X$ contribute at most $1/X$ from their squared
denominators. These two terms sum to less than $\eta/8$ for
large $a,X$. There are no repeated bases through $X$, so the
visible pure forest again requires a tail of at least
$\eta/4$. This is impossible under the assumed bounds on
$Q_E$. Taking $\log P\ge\log z$ at a violating scale proves
(5). If $X>a^2$, the block sum is empty and the same abundance
contradiction applies. The greatest power of two below $r$
gives (6) from $\delta=1$ and $\log Q_E\le2M_E+2$.

## Arbitrarily high divisibility of the repeated exponents

Fix $s\ge0$ and let $H_s$ consist of the odd primes whose
positive exponents in $n$ are divisible by $2^{s+1}$.
Let $L_s=R\setminus H_s$. For large $a$ and large least
repeated odd prime $r$,
$$
M_{H_s}(a^{1/8})\ge
\frac{\log\log r}{1+2^s}-O_s(1).
\tag{9}
$$
In particular, in a sequence where the least repeated odd
prime tends to infinity, the reciprocal mass carried by
exponents divisible by any prescribed power of two must
tend to infinity. A family in which the positive exponents at odd primes
have bounded $2$-adic valuations therefore has
a uniform bound on the least repeated odd prime for large
$a$.

For $0\le j\le s$, let $d=2^j$ and consider a base $p$ with
$v_2(e_p)=j$. Its successor $p^{e_p}+1$ is divisible by
$p^d+1$. Apply the sieve to $F(u)=u(u^d+1)$. At each odd
prime $q$ the number of roots is
$$
\nu_j(q)=1+d\,\mathbf{1}_{q\equiv1\pmod{2d}}.
$$
Indeed, in the cyclic group of order $q-1$, the equation
$u^d=-1$ has $d$ roots if $2d\mid q-1$ and none otherwise.
The additional root is zero. With $g_j(q)=\nu_j(q)/q$, one
has $g_j(q)\le2/3$ for every odd $q$. The quadratic sieve
proof carries over with this density: the Chinese
remainder theorem gives multiplicative root counts,
the diagonal form is unchanged with $h_j(q)=1/g_j(q)-1$,
and the error is still at most $z^4$ since
$\nu_j([u,v])\le\nu_j(u)\nu_j(v)$ for the squarefree moduli.

For clarity, the sieve denominator with no exclusions
satisfies $G_{j,\varnothing}(z)\gg_j(\log z)^2$.
Choose independently each odd prime $q\le w=z^\kappa$
with probability $g_j(q)$, and let $D$ be their product.
Its probability at a squarefree $D$ is
$\prod_{q\le w,\ q\text{ odd}}(1-g_j(q))/h_j(D)$.
By the prime estimate
$\sum_{q\le w}(\log q)/q=O(\log w)$, the expected value
of $\log D$ is $O_j(\log w)$. Choose a fixed
$\kappa=\kappa_j>0$ small enough that this is at most
$\frac12\log z$. Markov's inequality puts probability at
least $1/2$ on $D\le z$. Meanwhile
$$
\sum_{\substack{q\le w\\q\text{ odd}}} g_j(q)
=\sum_{\substack{q\le w\\q\text{ odd}}}\frac1q
 +d\sum_{\substack{q\le w\\q\equiv1\pmod{2d}}}\frac1q
=2\log\log w+O_j(1)
$$
by [Mertens' theorem for arithmetic progressions](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf)
and $\varphi(2d)=d$. The reciprocal of the normalising
product is at least $\exp(\sum g_j(q))\gg_j(\log z)^2$.
Summing the probabilities on $D\le z$ proves the claim.

Splitting the moduli into their parts inside and outside
$R$ gives, just as before,
$$
G_{j,R}(z)\ge G_{j,\varnothing}(z)
 \prod_{\substack{q\le z\\q\in R}}(1-g_j(q)).
$$
The logarithm of the reciprocal product is at most
$(1+2^s) M_R(z)+O_s(1)$, by $g_j(q)\le(1+2^s)/q$,
$g_j(q)\le2/3$, and the convergence of $\sum_q q^{-2}$.
For primes $p\in[P,2P)$ at $z=\lfloor P^{1/16}\rfloor$,
the condition that $p^d+1$ avoid the odd primes at most $z$
outside $R$ fails for at most $z$ such bases: each such
divisor uses the unique available valuation at a simple
prime. The sieve, including these exceptions, bounds the
reciprocal sum of bases with $v_2(e_p)=j$ in the block.
Summing over $0\le j\le s$, the bound is
$$
C_s\,\frac{\exp((1+2^s)M_R(z))}{(\log P)^2},
\tag{10}
$$
for a constant $C_s$ and sufficiently large $P$.

Now take $X$ to be the greatest power of two below $r$,
and write $B=M_{H_s}(a^{1/8})$. For blocks
$X\le P\le a^2$, one has $M_{H_s}(z)\le B$. For any such
blocks with $M_{L_s}(z)\le1$, summing (10) bounds their
total reciprocal mass in classes $j\le s$ by
$$
C'_s\frac{\exp((1+2^s)B)}{\log X}
$$
for a constant $C'_s$. If this is smaller than $\eta/8$,
there is no first prime at most $a^2$ where $M_{L_s}$
crosses 1. Every block through a putative crossing has
sieve scale below it and their sum contradicts the
crossing. So the bound applies to all blocks through
$a^2$. Bases above $a^2$ cost at most $(a+1)/a^2$ in log
abundance, and the bases in $H_s$ above $X$ cost at most
$1/X$. Since the pure prefix through $X$ requires at
least $\eta/4$ in log tail for large $a$, this proves that
$C'_s\exp((1+2^s)B)/\log X\ge\eta/8$. This gives (9).

### A bound retaining the supplier residue classes

In (10), instead of the bound $(1+2^s)M_R(z)$ in the
exponential, keep the sharper weight
$\log\prod_{q\in R,\ q\le z}(1-g_j(q))^{-1}
=\sum_{q\in R,\ q\le z}\nu_j(q)/q+O_s(1)$
for each class $j\le s$. The first-crossing argument then
implies that for some $j\le s$ and $z\le a^{1/8}$,
$$
\sum_{\substack{q\in H_s\\q\le z}}\frac{\nu_j(q)}q
\ge \log\log r-O_s(1).
\tag{11}
$$
Indeed, if every sum on the left at the sieve scales were
less than $\log\log X-K_s$, the contribution of $H_s$
to the exponential in each class would be at most
$e^{-K_s}\log X$. Before the first crossing of
$M_{L_s}>1$, the contribution of $L_s$ is at most
$e^{1+2^s}$. Summing $(\log P)^{-2}$ over the blocks
$X\le P\le a^2$ costs $O(1/\log X)$, so choosing $K_s$
large makes the sum at most $\eta/8$. The same argument
then prevents the crossing and contradicts the required
odd abundance. Since $\log\log X=\log\log r+O(1)$, this
gives (11).

For an aggregate consequence put $t_q=v_2(e_q)$ and
$u_q=v_2(q-1)$ and define
$$
F(t,u)=\sum_{i=0}^{t-1}\sum_{j=0}^{i}
       (1+2^j\mathbf{1}_{u\ge j+1}).
$$
In any sequence with $a,r\to\infty$,
$$
\frac{1}{\log\log r}
\sum_{\substack{q\ \mathrm{odd},\ q\mid n\\q\le a^{1/8}}}
  \frac{F(t_q,u_q)}q \ \longrightarrow\ \infty.
$$
For each fixed $S$, apply (11) for $s=0,\ldots,S$. In each
inequality extend to $a^{1/8}$ and add the other nonnegative
weights with $0\le j\le s$. Their sum is bounded above by
the sum with weight $F$, and gives a lower bound of
$(S+1)\log\log r-O_S(1)$. Taking the liminf and then
letting $S$ grow proves the assertion.
