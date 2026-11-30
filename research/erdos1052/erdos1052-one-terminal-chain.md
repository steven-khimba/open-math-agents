# Finiteness for a fixed repeated core with one terminal simple prime

Fix an odd repeated prime-power component $C=\prod r^{e_r}$, where each
$e_r\ge2$. A simple odd prime of a unitary perfect number
$N=2^a C\prod_{q\in P}q$ has exponent one. Put an edge from $p\in P$ to
$q\in P$ when $q\mid p+1$. Call a vertex with no children a terminal
simple prime.

**Claim.** For a fixed $C$, only finitely many unitary perfect numbers
have at most one terminal simple prime.

## From the balance to a single chain

The odd prime valuations of the exact balance

$$
(2^a+1)\sigma^*(C)\prod_{p\in P}(p+1)
 = 2^{a+1}C\prod_{p\in P}p
$$

show that every odd prime factor of $p+1$ lies in $P$ or in $C$. A prime
of $P$ has at most one parent, and an edge is simple because that prime
has valuation one on the right. If $q\mid p+1$ with $q$ odd and $p$ odd,
then $p\ge2q-1>q$. Thus every vertex leads down to a terminal vertex.
With at most one terminal vertex, any nonempty $P$ is one ascending
chain $q_0<q_1<\cdots<q_t$. It has the form

$$
q_0+1=2^{u_0}d_0,\qquad
q_{i+1}+1=2^{u_{i+1}}d_{i+1}q_i,
$$

where $u_i\ge1$, the $d_i$ are odd, and their product divides $C$.
The latter follows by summing the valuations at the repeated odd primes
in the exact balance. This proof permits other factors of the balance
to supply part of those valuations.

## An infinite family would give a rational infinite-chain product

For fixed $C$ and $a$ there is at most one solution by
[fixed-core uniqueness](erdos1052-core-uniqueness.lean). Thus from an
infinite family we can choose $a\to\infty$. By diagonal selection,
membership of each fixed prime in $P$ stabilises along a subsequence.
Call the limit $P_\infty$.

For an integer cutoff $X\ge2$, the log-abundance of simple primes
greater than $X$ is at most $2/X$, uniformly across these solutions.
Indeed, the first such node in a chain is $q>X$, and the next nodes
have $p-1\ge2(q-1)$ on each step. Their reciprocal sum is bounded by
$2/(q-1)\le2/X$, and $\log(1+1/p)\le1/p$.

The same bound holds for the limiting support, by considering finite
sums first. Consequently the diagonal limit and the abundance
calculation commute:

$$
\frac{\sigma^*(C)}{C}
\prod_{q\in P_\infty}(1+1/q)=2.
$$

If the support were finite, $C\prod_{q\in P_\infty}q$ would be an odd
unitary perfect number, contradicting Subbarao and Warren's theorem.
So the limiting support is infinite.

The local graph properties pass to the limit. If a fixed $p$ is present,
every odd prime factor of $p+1$ outside $C$ is present. Two fixed parents
supplying the same simple prime would both be present in a sufficiently
late solution, which is impossible. A terminal vertex is determined by
the factorisation of $p+1$ and $C$, so there is at most one in the limit.
Consecutive primes of the limiting support are consecutive in all
sufficiently late finite chains, because only finitely many primes lie
between them. They are therefore linked by an edge. This gives one
infinite ascending chain without assuming any parent stabilises in
advance.

At most $\sum_{r\mid C}e_r$ vertices in the chain contribute repeated odd
prime valuations. Otherwise a finite collection exceeding that bound
would occur together in a late solution. After discarding finitely many
vertices, the chain consequently has the form

$$
q_{j+1}=2^{u_j}q_j-1,\qquad u_j\ge1.
$$

Its abundance product is rational, since the whole limiting abundance
is $2$ and the removed factors are rational.

## Infinite unary prime chains have irrational abundance

Let $S_0=0$ and $S_j=u_0+\cdots+u_{j-1}$ for $j\ge1$. For the chain
above, the finite product telescopes and the recurrence expands to

$$
\prod_{i=0}^j(1+1/q_i)=\frac{(q_0+1)2^{S_j}}{q_j},
\qquad
\frac{q_j}{2^{S_j}}=q_0-\sum_{i=1}^j2^{-S_i}.
$$

The product converges and is positive, since the terms grow at least
geometrically. If its limit were rational, the binary number
$\sum_{i\ge1}2^{-S_i}$ would be rational. Its binary digits have ones
exactly at the distinct positions $S_i$, hence are eventually periodic.
This also covers a dyadic rational's expansion ending in all ones.
Since there are infinitely many ones, their successive gaps $u_j$ are
eventually periodic.

One full period of the resulting recurrence is an affine map
$x\mapsto2^D x-H$ for fixed integers $D\ge1$ and $H$. Fix a prime chain
term beyond the start of the period. This map is a permutation modulo
that odd prime. The term starts at zero modulo itself and returns to
zero after finitely many periods. The later chain term is strictly
larger, so it is composite. This contradiction proves the claim.

## A finite bound can be computed

Write $c=\sigma^*(C)/C$. If $c\ge2$ there are no candidates. Otherwise,
at a prefix with current abundance $L<2$, an unexamined continuation
whose first prime is $y$ adds at most $(y+1)/(y-1)$. This follows by
telescoping the lower bound $p_{j+1}\ge2p_j-1$. Thus only

$$
y\le 1+\frac{2L}{2-L}
$$

need be expanded to test whether the limiting abundance can reach 2.
Start with $L=c$. Only prime leaves of the form $2^u d-1$ are allowed,
with $d\mid C$ and $u\ge1$. Thereafter the next prime has the more
restrictive form $2^u d q-1$, where $q$ is the current prime and $d$
divides the remaining repeated-prime budget. Exclude core primes, and
discard prefixes of abundance at least 2 because every actual finite odd
part of a unitary perfect number has abundance strictly less than 2.

This search tree is finitely branching. If it were infinite, König's
lemma would produce an infinite chain whose limiting abundance is 2.
Indeed, at every prefix $L(y+1)/(y-1)\ge2$ for the chosen next $y$, and
$y$ tends to infinity. The repeated budget is finite, so its eventual
prime chain would have rational abundance, already ruled out.

The resulting finite tree gives an explicit gap below 2. Include the
abundance at each prefix as a possible place to stop. For continuations
beyond the expansion bound, use the least integer exceeding the bound
in $L(y+1)/(y-1)$. Both numbers are strictly below 2. Their maximum over
the finite tree bounds the odd abundance of every possible solution.
Since the odd abundance equals $2^{a+1}/(2^a+1)$, this yields an effective
upper bound on $a$ for the given $C$.

The main problem still permits several terminal simple primes and
unbounded repeated cores.

[Subbarao and Warren's odd case](https://doi.org/10.4153/CMB-1966-018-4).
[Chain growth in Graham](https://www.fq.math.ca/Scanned/27-4/graham.pdf).


## A constraint on infinite families with a bounded number of terminals

The compactness argument also applies with a fixed bound $L$ on the
number of terminal simple primes. Assigning vertices to terminal
descendants gives the uniform logarithmic tail bound $2L/X$. Thus,
if infinitely many distinct solutions have the same repeated component,
one can choose $a\to\infty$ and a diagonal limit of their simple-prime
supports. Its total odd abundance is exactly 2, and its support is
infinite.

There are at most $L$ terminal vertices in the limit, since a vertex's
terminal status depends on its fixed successor $q+1$ and the fixed repeated
component. Every vertex is above some terminal, so the limiting graph is
the union of at most $L$ ancestor chains. Two chains that meet have the
same subsequent ancestors because every vertex has at most one parent.
Consequently there are finitely many merging vertices. There are also
only finitely many vertices whose successors have any repeated odd
factor, by the fixed valuation budget.

Beyond a finite prefix, the limit therefore consists of disjoint
infinite unary chains with no repeated-prime factors in their successors.
If only one such chain were infinite, its abundance would be rational,
by dividing 2 by the finite initial factors. The binary-periodicity
argument above excludes that. Any such infinite family therefore
requires at least two distinct infinite chains in its limiting support.
The remaining problem is to rule out a rational product of their
individually irrational abundances under the prime and seed constraints.
