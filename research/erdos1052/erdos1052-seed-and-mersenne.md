# Seed reachability and Mersenne primes in comparable solutions

Let $n=2^a\prod_{p\text{ odd}}p^{e_p}$ be unitary perfect,
with $a\ge1$. Its binary seed is $2^a+1$. An odd prime
$p$ in the support supplies $q$ when $q\mid p^{e_p}+1$.
The seed supplies its own prime divisors.

## Every odd prime is reachable from the seed

For a nonempty subset $T$ of the odd support, let $I_T$ be
the product of all factors supported on $T$ in the seed and
in the successors of odd primes outside $T$, with
multiplicity. Let $O_T$ be the product of the odd factors
outside $T$ in successors of primes in $T$, again with
multiplicity, and let $w_T=\sum_{p\in T}v_2(p^{e_p}+1)$.
Prime valuations in the exact balance give
$$
\prod_{p\in T}(1+p^{-e_p})=\frac{2^{w_T}O_T}{I_T}.
$$
The product on the left lies strictly between 1 and 2:
it is bounded above by the full odd abundance
$2^{a+1}/(2^a+1)<2$. Thus
$$
2^{w_T-1}O_T < I_T < 2^{w_T}O_T.
$$
In particular $I_T>1$. Taking $T$ to be the unreachable
primes would give $I_T=1$, since neither the seed nor any
reachable prime supplies one of them. So every odd prime
is reachable. Also, any source strongly connected component
of the graph on the odd primes receives seed factors whose
product exceeds $2^{w_T-1}O_T$. These seed factors are
disjoint between distinct source components.

## An odd multiple of the binary exponent forces a Mersenne terminal

Suppose two distinct unitary perfect numbers $n,m$ have the
same odd prime powers of exponent at least two. Let their
binary exponents be $a$ and $b=ak$, with $a\ge3$ and $k>1$
odd. Then $a$ is even and the Mersenne prime $2^{a+1}-1$
divides $m/n$. If $a\equiv2\pmod4$, then $2^{a+3}-1$ is
also prime and divides $m/n$, and $a\equiv10\pmod{12}$.

To prove this, the
[odd-multiple inclusion theorem](erdos1052-core-uniqueness.lean)
puts all prime factors of $n$ in $m$. Alternatively, start
from the factors of $2^a+1$, which divide $2^b+1$, and use
reachability. Every shared odd component has the same
exponent in both numbers, so every successor step survives.

Write $P$ for the new odd primes. They are all simple.
Dividing the two balance equations gives
$$
2^{b-a}\prod_{p\in P}p =
\frac{2^b+1}{2^a+1}\prod_{p\in P}(p+1).
\tag{1}
$$
Every odd factor on the right of (1) must lie in $P$ and
can occur only once. In particular the seed quotient is
squarefree, is coprime to $n$, and each of its prime factors
is a root in the pure forest on $P$. In fact
$\gcd(k,2^b+1)=1$. If an odd prime $\ell$ divided both,
the order of 2 modulo $\ell$ would divide $2b$ but
not $b$. The order also divides $\ell-1$, so it would
divide $2b/\ell$ but not $b/\ell$. Thus
$\ell\mid2^{b/\ell}+1$ and lifting the exponent would
give $v_\ell(2^b+1)\ge2$. If $\ell\nmid2^a+1$, this
contradicts squarefreeness of the quotient. If
$\ell\mid2^a+1$, lifting the exponent with multiplier
$k$ puts $\ell$ in the quotient and in $n$, contradicting
coprimality. The terminal primes in $P$ are all Mersenne
primes.

Write $x=2^a$ and $A_P=\prod_{p\in P}(1+1/p)$.
The required abundance is
$$
A_P=\frac{1+2^{-a}}{1+2^{-b}},\qquad
\log A_P\ge\frac{2^{-a}-2^{-b}}{1+2^{-a}}
          \ge\frac{1-x^{-1}}{x},
\tag{2}
$$
using $b\ge3a$. Since $A_P<1+1/x$, every new prime is
strictly greater than $x$. At an edge upwards from a
terminal towards its ancestors, the prime minus one at
least doubles. The log abundance of a whole path starting
at $q$ is therefore at most $2/(q-1)$. These paths cover the
forest even when paths from distinct terminals merge.

If $2^{a+1}-1$ were not a terminal, the remaining terminals
would have exponents $j\ge a+2$, all odd since a prime
$2^j-1$ requires prime $j$ and $a\ge3$. Their total
contribution is at most
$$
\sum_{\substack{j\ge a+2\\j\text{ odd}}}\frac{2}{2^j-2}
\le\frac1x\frac{2}{3(1-1/(2x))}<\frac{1-x^{-1}}x.
$$
The strict inequality holds for $x\ge8$, by checking $x=8$
and monotonicity after multiplying by $x$. This contradicts
(2) and forces the first terminal. Its exponent $a+1>2$
is odd, so $a$ is even.

Suppose next $a\equiv2\pmod4$, so $a\ge6$. Write
$M=2^{a+1}-1$. If the first parent of $M$ is missing or is
larger than $2M-1$, its path contributes at most
$1/(M-1)+1/(2(M-1))$. Indeed any larger parent has
successor divisible by $2M$ and is at least $4M-1$.
If the first parent is $2M-1$, its own parent cannot be
$4M-3$, since $M\equiv2\pmod5$ and $4M-3>5$ is divisible
by 5. A second parent, if present, is at least
$4(2M-1)-1$. The bound in both cases is at most
$$
\frac{1}{M-1}+\frac{1}{2(M-1)}+\frac{1}{4(M-1)}
=\frac1x\frac{7}{8(1-1/x)}.
$$
If $2^{a+3}-1$ were not a terminal, all other terminals
would have odd exponent at least $a+5$. Summing their path
bounds adds at most $1/(12x(1-1/(16x)))$. Thus the total
log abundance, multiplied by $x$, is at most
$$
\frac{7}{8(1-1/x)}+\frac{1}{12(1-1/(16x))}
 <1-1/x \qquad (x\ge64).
$$
The inequality follows at $x=64$ by rational arithmetic and
persists because the left side decreases while the right
side increases. This contradicts (2). Both $a+1$ and $a+3$
are therefore primes exceeding 3, which forces
$a\equiv1\pmod3$. Together with $a\equiv2\pmod4$ this gives
$a\equiv10\pmod{12}$.

This comparison excludes odd-multiple extensions in the
stated classes for any fixed repeated core. It leaves
incomparable binary exponents and changing cores open.
