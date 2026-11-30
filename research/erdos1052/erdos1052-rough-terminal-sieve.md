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
