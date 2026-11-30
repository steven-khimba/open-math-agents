# A sieve using bounds on incoming valuations

Write $a=v_2(n)$ and $e_q=v_q(n)$ for a unitary perfect
number $n$. Let $r$ be its least repeated odd prime.
For $B\ge1$, define
$$
V_B=\{q\text{ odd prime}:e_q>q^B\},\qquad
V_{B,s}=\{q\in V_B:2^{s+1}\mid e_q\}.
$$
For a set of primes $U$, write $M_U(z)=\sum_{q\in U,\ q\le z}1/q$.

Fix $s\ge0$ and $0<\theta<1/2$. Take
$B=\lfloor(\log r)^\theta\rfloor$ and
$Z=a^{1/(2(B+4))}$. For all sufficiently large $a$ and $r$,
$$
M_{V_{B,s}}(Z)
\ge \frac{1-2\theta}{1+2^s}\log\log r-O_s(1).
\tag{1}
$$
The threshold for $r$ may depend on $\theta$. Hence, if
the least repeated prime tends to infinity, reciprocal mass
diverges even among primes whose exponents exceed
$q^{\lfloor(\log r)^\theta\rfloor}$ and are divisible by
any prescribed power of two. In particular, the same holds
with $q^B$ for any fixed $B$. This allows an arbitrary
number of repeated primes and places no prior upper bound
on any exponent.

## Counting exceptions by their received valuations

For a prime $p$ dividing $n$ with $v_2(e_p)=j$, the number
$p^{2^j}+1$ divides $p^{e_p}+1$. For every odd prime $q$,
the exact balance gives
$$
\sum_{\substack{p\mid n\\p\text{ odd prime}}}
v_q(p^{e_p}+1)\le e_q.
\tag{2}
$$
Thus at most $e_q$ distinct bases in this class have
$q\mid p^{2^j}+1$. This permits us to keep a sieve prime
$q$ whose exponent is small even when it is repeated:
remove the exceptional bases containing it in their
successor and charge each such base against (2).

In a dyadic block $p\in[P,2P)$ with $P$ a power of two,
use the valuation-stratified sieve for
$u(u^{2^j}+1)$, with
$$
z=\lfloor P^{1/(4(B+4))}\rfloor.
$$
There are $\nu_j(q)=1+2^j\mathbf1_{q\equiv1\bmod 2^{j+1}}$
roots modulo an odd prime $q$. Omit exactly the sieve
primes in $V_B$. For those outside $V_B$, there are at
most $\sum_{q\le z,\ q\notin V_B}e_q\le z^{B+1}$ exceptional
bases in the block by (2). For the remaining bases $p$,
the factor $p$ itself has no prime divisor through $z$,
since $p\ge P>z$. They therefore pass the sieve for the
polynomial. From the
[quadratic sieve and denominator estimate](erdos1052-rough-terminal-sieve.md#arbitrarily-high-divisibility-of-the-repeated-exponents),
the number of bases of this class in the block is at most
$$
O_j\!\left(\frac{P}{(\log z)^2}
        \exp\!\left(\sum_{\substack{q\in V_B\\q\le z}}
                        \frac{\nu_j(q)}q\right)\right)
       +z^4+z^{B+1}.
$$
Here the bound with the exponential comes from removing
sieve primes in $V_B$ from the denominator and using
$-\log(1-\nu_j(q)/q)=\nu_j(q)/q+O_j(q^{-2})$.
For $P$ large with $\log P\ge8(B+4)\log 2$, we have
$\log z\ge\log P/(8(B+4))$. Both $z^4$ and $z^{B+1}$ are
at most $P^{1/4}$ for $B\ge1$. Dividing by $P$ and
absorbing the error gives the bound on reciprocal mass
in this class in the block
$$
C_j\frac{(B+4)^2}{(\log P)^2}
        \exp\!\left(\sum_{\substack{q\in V_B\\q\le z}}
                        \frac{\nu_j(q)}q\right).
\tag{3}
$$
The constants in (3) can be taken independent of $B$ when
$z$ exceeds the fixed threshold for the $j$-sieve. All
these thresholds hold in the application below as
$r\to\infty$.

## Applying the count before a first crossing

Let $X$ be the greatest power of two strictly below $r$.
Use the blocks $X\le P\le a^2$, whose sieve scales
satisfy $z\le Z$. Partition $V_B$ into $V_{B,s}$ and
$L=V_B\setminus V_{B,s}$. The primes in $L$ belong to
one of the sender classes $j\le s$. Set
$$
W=\max_{0\le j\le s}
     \sum_{\substack{q\in V_{B,s}\\q\le Z}}\frac{\nu_j(q)}q.
$$
For any block whose sieve scale has $M_L(z)\le1$,
the exponential factor in (3) is at most
$\exp(W+1+2^s)$ for every $j\le s$. The sum of the bounds
(3) for these blocks and classes is therefore at most
$$
C_s\,\frac{(B+4)^2 e^W}{\log X}.
\tag{4}
$$
The constant here includes the sum over the fixed
number of sender classes and the integral estimate for
$\sum_{P\ge X}(\log P)^{-2}$ over powers of two.

Suppose (4) is less than $\eta/8$, where
$\eta=1/20000000000$ is the
[pure-forest gap](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests).
Since $M_L(X)=0$, a first prime $t\le a^2$ where
$M_L(t)>1$ would have every block up to and including its
block at sieve scale $z<P\le t$. All of those blocks
would satisfy $M_L(z)\le1$. Their total reciprocal
mass for classes $j\le s$ would bound $M_L(t)$ by
(4), contradicting $M_L(t)>1$.

Consequently (4) bounds all sender classes $j\le s$
through $a^2$ above $X$. This covers all simple primes in
that range. Simple primes above $a^2$ contribute at most
$(a+1)/a^2$ in log abundance by the 2-adic balance, and
all repeated prime powers above $X$ contribute at most
$1/X$. The odd prefix through $X$ is pure, so for
sufficiently large $a$ it needs at least $\eta/4$ in log
abundance above $X$. This contradicts the bound
$\eta/8+(a+1)/a^2+1/X$ for large $a,X$. If $X>a^2$ the
block range is empty, and the same contradiction uses
only the two errors.

We have proved the weighted estimate
$$
W\ge\log\log r-2\log(B+4)-O_s(1).
\tag{5}
$$
Here $\log\log X=\log\log r+O(1)$.
Since $B=\lfloor(\log r)^\theta\rfloor$ and
$\nu_j(q)\le1+2^s$, inequality (5) gives (1).
The proof of (5) also applies uniformly to
$1\le B\le\sqrt{\log r}$ for sufficiently large $r$,
since every block then has $z$ tending to infinity with
$r$. Thus $B=\lfloor\sqrt{\log r}/\log\log r\rfloor$
still forces diverging reciprocal mass, with a lower
bound of $2\log\log\log r/(1+2^s)-O_s(1)$.
Taking $B=\lfloor c_s\sqrt{\log r}\rfloor$ for a small
enough fixed $c_s>0$ gives $W>0$, and therefore at least
one prime with $2^{s+1}\mid e_q$ and
$e_q>q^{\lfloor c_s\sqrt{\log r}\rfloor}$.

## Uniform abundance tails when very large exponents have bounded mass

Take instead a fixed integer $B\ge1$ and suppose throughout
a family that $\sum_{q\in V_B}1/q$ is bounded. Apply (3)
with $j=0$, without the pure-prefix assumption or the
first-crossing argument. The exponential factor is then
bounded uniformly, since $\nu_0(q)=2$. It follows that
the simple primes above $X$ contribute $O(1/\log X)$
to the log abundance, with a constant depending only on
$B$ and the bound on $M_{V_B}(\infty)$. The repeated
components above $X$ add at most $1/X$.

This supplies a uniform abundance tail even if the
reciprocal mass of all repeated primes is unbounded, and
even if the family retains small repeated primes. In an
infinite family with this property, choose a sequence
$a\to\infty$ using the
[bounded-binary-exponent finiteness theorem](https://github.com/lefttosolve2/open-math-agents/pull/41143).
Along a diagonal subsequence, the exponent at each prime
stabilises or tends to infinity. The uniform tail allows
the odd abundance to pass to this limit, where it is 2.
There must be infinitely many nontrivial factors in the
limiting product. A finite product of such factors has one or
more positive contributions to its 2-adic valuation.
It can have valuation one only with a single factor,
which is strictly smaller than 2. This still permits
the infinite support to include infinitely many repeated
primes with stabilised exponents.

The same conclusion holds along a sequence $a\to\infty$
if the bound on $M_{V_B}$ holds only through
$a^{1/(2(B+4))}$. Apply (3) through $a^2$ and add
$(a+1)/a^2$ for the simple primes beyond that cutoff.
In particular, suppose a diagonal sequence has limiting
odd abundance strictly below 2 when computed from its
limiting prime exponents. Then for every fixed $B$,
$M_{V_B}(a^{1/(2(B+4))})$ tends to infinity along that
sequence. Otherwise a subsequence with bounded values
would pass its full odd abundance to the same diagonal
limit and force it to equal 2. This alternative applies
also when small repeated primes persist.
