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

## Reciprocal weight of the binary seed

Write \(a=km\) with \(k\) a power of two and \(m\) odd,
and set \(w=\omega(m)\). For all positive \(a\),
\[
 \sum_{p\mid 2^a+1}\frac1p
 \le \frac1{2k}\sum_{d\mid m}\frac{1+\log(kd)}d
 \ll \frac{\log(2+w)\,\log(2k(2+w))}{k},
\]
where the sum on the left is over distinct primes.

The order of 2 at every prime in the seed has the
form \(2kd\) for a unique \(d\mid m\), since it
divides \(2a\) and does not divide \(a\). The primes
of order \(2kd\) all divide \(2^{kd}+1\le3^{kd}\),
so there are at most \(kd\) of them. In increasing
order the \(i\)-th is at least \(2kdi+1\), since
all are 1 modulo \(2kd\). The harmonic sum over
that progression proves the first inequality.

Write \(S=\sum_{d\mid m}1/d\). A truncated geometric
sum at each prime \(\ell\mid m\) gives
\[
 \sum_{d\mid m}\frac{\log d}{d}
 \le S\sum_{\ell\mid m}\frac{\log\ell}{\ell-1}.
\]
Split the prime divisors at \(X=(w+2)^2\). The at most
\(w\) larger primes contribute bounded factors to
\(S\le\prod_{\ell\mid m}(1-1/\ell)^{-1}\) and a bounded
sum to the right-hand logarithmic moment. For the
smaller primes, the Euler product through \(X\)
is \(O(\log X)\), and the sum of
\(\log\ell/(\ell-1)\) is \(O(\log X)\) by Chebyshev.
For the Euler product bound one can compare with
\(\zeta(1+1/\log X)\), since the ratio of the two
products is bounded by the exponential of
\(O((\log X)^{-1}\sum_{p\le X}\log p/(p-1))\).
This proves the second inequality.

The merged [overlap bound in PR 104809](https://github.com/lefttosolve2/open-math-agents/pull/104809)
gives weight at least \(1/36\) at \(a\ge4\) from the
odd components away from base 3 whose half-successor
shares a prime with its complementary divisor in
\(n\). Their weight uses denominators \(p^{e_p}+1\).
Removing seed primes costs at most the sum above.
Thus, along any sequence with
\(k/(\log(2+\omega(m)))^2\to\infty\), the exterior
overlapping components alone eventually contribute
at least \(1/72\). This applies with arbitrary
repeated-prime support in that regime. At fixed
support, the [binary factorisation bound](erdos1052-compressed-suppliers.md#bounds-on-the-odd-parts-of-the-source-exponents)
also relates \(\omega(m)\) to the transfer from
the binary origin.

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

## The multiplier in a comparable pair is prime

Suppose two solutions have the same repeated odd prime
powers and binary exponents \(a=km\) and \(a'=km'\),
with \(k\) a power of two, \(m,m'\) odd,
\(m\mid m'\), and \(a' > a\ge8\). Then
\[
   m=\ell^v,\qquad m'=\ell^{v+1},
   \qquad v\ge1
\]
for an odd prime \(\ell\). In particular there are at
most two comparable solutions with \(a\ge8\) in any
one divisibility chain at a fixed repeated core.

In the quotient identity (1), the new seed factors are
\(\Phi_d(-2^k)\) with \(d\mid m'\) and \(d\nmid m\).
Their forests are disjoint and pure. Write
\(\Phi_d(-2^k)=2^{k\varphi(d)}\exp(g_d)\).
A layer with \(g_d>0\) has abundance at least \(4/3\)
by the [layer abundance formula](erdos1052-compressed-suppliers.md#the-budget-of-a-layer).
This exceeds the total added abundance, which is less
than \(1+2^{-a}\).

For a negative layer put \(b=d/\operatorname{rad}(d)\)
and \(x=2^{kb}\). The leading term and geometric tail
give
\[
 \log A_d\ge\log(1+1/x)-2/x^3>1/(4x).
\]
The last inequality follows from
\(\log(1+t)>t-t^2/2\) for \(t>0\) and \(x\ge2\).
If \(b<m\), both are odd, so \(a-kb\ge2\) and
\(1/(4x)\ge2^{-a}\), larger than the log abundance
of the entire added forest. Thus every new layer has
\(b\ge m\).

If \(m>1\), choose a prime \(\ell\) whose exponent
increases from \(v=v_\ell(m)\). The new layer
\(d=\ell^{v+1}\) has \(b=\ell^v\le m\), forcing
\(m=\ell^v\) and \(v\ge1\). Any other prime whose
exponent increased would give \(b=1<m\).
If \(m=1\), a new prime gives a negative layer with
\(b=1\), which is impossible for \(k=a\ge8\) by the
[pure-layer congruences](erdos1052-compressed-suppliers.md#consecutive-pure-layers-of-prime-power-index).
Finally, the next layer \(d=\ell^{v+2}\) would have
to be pure alongside \(d=\ell^{v+1}\) with
\(k\ell^v=a\ge8\). The same congruences rule out two
consecutive pure prime-power layers.

### Keeping only the layers that supply repeated primes

For a solution with a nonempty repeated odd core, let
\(L\) be the least common multiple of its charged
binary-layer indices, where a direct repeated factor
of a layer also counts as a charge. Replacing \(a=km\)
by \(kL\) gives another solution with the same repeated
core and binary transfer, allowing equality with the
original solution.

Indeed, retain precisely the binary layers with
\(d\mid L\), together with all residual groups.
Their seed factors multiply to \(2^{kL}+1\).
Every simple successor remains inside its group
until it reaches a repeated base, and the retained
layers supply all the original repeated valuations.
Thus each odd valuation balances exactly. The new
abundance is a power of two. It is greater than 1
and less than 3 because the retained odd abundance
is less than 2 and the binary abundance is at most
\(3/2\). Hence it equals 2. If \(kL\ge8\) and
\(L<m\), the comparison theorem gives \(m=\ell L\)
with both indices powers of the same odd prime.

If \(kL<8\), the
[small-exponent check](erdos1052-compressed-suppliers.md#exact-searches-on-the-binary-forest)
forces the reduced solution to be 90, with transfer 3.
The same certificate shows that 90 is the only
solution with repeated odd part at transfer 3, so
the original solution is also 90 in this case.
