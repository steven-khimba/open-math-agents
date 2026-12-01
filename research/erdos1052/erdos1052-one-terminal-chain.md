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

## Finiteness after removing forced trees

Fix the full repeated odd component $C$, and optionally
a fixed divisor $D$ of the seed $2^a+1$ in the class under
consideration. Start at the odd prime factors of
$D\prod_{r^e\parallel C}(r^e+1)$ and close under odd prime
divisors of the successors of simple primes. This gives
a finite set $F$ of simple primes, since the successors
only give smaller odd primes and each repeated component
was already included at the beginning. Reject a closure
if a simple prime is forced twice or if it spends more
of a repeated valuation than the exponent in $C$.

Every simple prime in $F$ has its supplier accounted for.
A successor from outside $F$ cannot supply any of them;
a successor from a simple prime in $F$ cannot supply a
simple prime outside $F$, by closure. Thus $F$ is a union
of entire trees of the simple forest. Its terminal count
$t_F$ is determined without knowing $a$ or any other odd
components.

**Claim.** For this $C$ and $D$, unitary perfect numbers
with at most $t_F+1$ terminal simple primes can be
effectively enumerated. This applies even when $t_F$ is
large.

The residual forest is empty or consists of one chain.
Let $A$ be the abundance of $C$, $F$ and the current
prefix of that chain. Discard $A\ge2$. If the next prime
is $y$ then all residual factors from $y$ upwards
contribute at most $(y+1)/(y-1)$. Enumerate the next
prime only through $H=\lfloor1+2A/(2-A)\rfloor$. It has
successor $2^u d$ for the first prime and $2^u d p$ after
a previous prime $p$, where $d$ divides the unspent
repeated component and $u\ge1$. For $y>H$ the total
abundance is bounded above by $A(H+2)/H<2$, which also
covers stopping at the prefix.

This expanded tree is finite. Otherwise an infinite
path exists and its abundance tends to 2: every
successive choice obeys $y\le1+2A/(2-A)$, and the next
primes $y$ tend to infinity. After a finite prefix, no
repeated valuations remain in use, since their total
budget is finite. The resulting infinite unary prime
chain would therefore have rational abundance, namely
2 divided by the finite rational factors. The
[binary-periodicity argument](#infinite-unary-prime-chains-have-irrational-abundance)
excludes this. The maximum of the finitely many bounds
$A(H+2)/H$ is strictly less than 2, and bounds $a$
effectively. For every remaining $a$, close under the
full seed $2^a+1$, then check the two valuation balances
and the terminal cap. The full closure includes every
simple prime in a solution, since following its unique
supplier upwards must eventually reach a repeated
component or the seed.

### A certificate when more residual terminals are allowed

For a particular core it is possible to certify a gap
below 2 with several residual terminals, when the
following explicit search terminates. Let $L$ be the cap
on residual terminals, and keep the number $t$ already
seen and the set of current roots of the explored
residual forest. If there are $b$ roots, any extension
whose first new prime exceeds $H$ has log tail at most
$c/H$ for $c=2(b+L-t)$. Each visible root has at most one
path upwards, and otherwise an omitted prime has a new
terminal descendant. The paths above $H$ contribute at
most $2/H$ each. With $H=\lfloor2c/(1-A/2)\rfloor+1$
when $c>0$, the upper bound $A/(1-c/H)$ is strictly
below 2 and covers extensions beginning beyond $H$.
When $c=0$ there can be no extension. The next prime
through $H$ must have successor $2^u d$ times the
product of a subset of the current roots. An empty
subset adds a terminal and is allowed only below the
cap. A nonempty subset consumes precisely those roots.
The repeated part $d$ spends the corresponding
valuation budget. This enumeration covers all possible
next primes, while permitting extra candidates. Once
every state is exhausted, the maximum of the rational
upper bounds again gives a finite bound on $a$.

The [certificate](erdos1052-two-core-terminal-cap.py)
applies this search with at most six total terminals, exactly
two repeated odd prime bases at most 1500 and both
exponents in $\{2,3,4\}$. It checks 253,827 cores, of which
111 need the adaptive search. That search exhausts 82,355 states,
with greatest horizon 15,654,080,607,183 and greatest upper bound
on $a$ equal to 40. Exact closure on the 304 full seeds that remain
leaves no unitary perfect numbers in the box.

Combining the certificate with the
[two-terminal cutoff](erdos1052-terminal-prime-bounds.md#a-second-repeated-odd-prime-at-most-1500)
also removes the bound on the bases when $a\ge10$ and there
are exactly two terminals: if there are exactly two repeated
odd primes, both are forced at most 1500.

## Restrictions on the infinite chains

In an infinite unary prime chain $q_{i+1}=2^{u_i}q_i-1$,
once all primes exceed 5, reduction modulo 3 gives
$q_i\equiv1\pmod3$ and odd $u_i$ after at most one step.
Indeed, a term of residue 2 requires even $u_i$ and then
moves to residue 1. Residue 1 requires odd $u_i$ and is
preserved.

For odd $u_i$, the remaining transitions modulo 5 are
$$
\begin{array}{c|cc}
q_i\bmod5 & u_i\equiv1\pmod4 & u_i\equiv3\pmod4\\\hline
1&1&2\\
2&3&0\\
3&0&3\\
4&2&1
\end{array}
$$
The transitions to zero are impossible. Thus eventually
either $q_i\equiv1\pmod{15}$ and $u_i\equiv1\pmod4$ throughout,
or $q_i\equiv13\pmod{15}$ and $u_i\equiv3\pmod4$ throughout.
These conditions constrain the infinite chains in the
diagonal limit.

Rationality of the combined abundance imposes a further
constraint on gaps across different chains. Write
$S_{\ell,n}=\sum_{i=0}^{n-1}u_{\ell,i}$ for chain $\ell$,
and let $x_\ell=\lim_n q_{\ell,n}/2^{S_{\ell,n}}$.
Suppose the product of these limits over $h$ chains is
$J/E$ with $E$ a positive integer, as would be required
if their combined abundance were rational. At arbitrary
truncation indices $n_\ell$, put
$T=\sum_\ell S_{\ell,n_\ell}$. The product of the
truncations lies strictly above $J/E$. Its denominator
divides $2^T$, so the error is at least $1/(E2^T)$.
On the other hand, each individual error is at most
$2^{1-S_{\ell,n_\ell+1}}$, since the subsequent exponents
increase by at least one. Telescoping the difference of
the two products yields
$$
\min_\ell S_{\ell,n_\ell+1}\le
T+\log_2\!\left(2E\sum_\ell\prod_{j\ne\ell} q_{j,0}\right).
$$
In particular the chains cannot simultaneously have gaps
whose next positions all exceed the sum of the current
positions by more than this fixed constant. This leaves
the rational-product question open for nonperiodic chains
with smaller gaps.

## Large exponents at fixed transfer with two binary terminals

Fix a binary transfer \(D>1\) and count only the
terminals in the forest supplied by \(2^a+1\).
The [residual enumeration](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite)
gives finitely many possible repeated cores. Put
\(T=D/2^{\lfloor\log_2D\rfloor}\). The simple abundance
of the binary forest is always \(T/(1+2^{-a})\).

Two consequences of the unary-chain argument will
be used. A family with a path containing all but a
bounded number of binary vertices has bounded \(a\).
The finite-prefix argument for
[prime-index layers](erdos1052-r257-binary-transfer.md#prime-index-layers-with-bounded-branching-off-a-path)
applies with target \(T\), since the multipliers
along the marked path can use an odd factor only
from the bounded transfer or an off-path simple
child. In particular, if there are two arms, neither
can have bounded length in an unbounded family.

Also, finite unary paths with bounded transfer stay
a positive distance from any fixed dyadic rational
target \(V>1\). Their finite abundances have an odd
prime in the reduced denominator, namely the root,
since the numerator after cancellation is supported
on 2 and the repeated bases. Thus equality cannot
occur. From each prefix of abundance \(A<V\) retain
only next vertices whose remaining path could reach
\((A+V)/2\). The path ceiling gives a finite range
at every step. Record the positive gap of each
first prefix above \(V\) and the gap of every pruned
continuation below \(V\). An infinite retained path
would have rational abundance \(V\) and would be
eventually pure, which is impossible by the
binary-periodicity argument. The finite prefix
tree then gives a gap on both sides of \(V\).

### Prime indices and powers of two

Write \(a=km\) with \(k\) a power of two and \(m\) odd.
With at most two binary terminals, any unbounded
sequence at fixed \(D\) has one of the following
forms after passage to a subsequence.

- If \(k\) is fixed, then \(m=\ell\) is a prime
  tending to infinity and \(2^k+1\mid D\). Both
  terminals are in the \(\ell\) layer.
- If \(k\) tends to infinity, then \(m=1\).

For the first assertion the
[elementary factorisation bound](erdos1052-compressed-suppliers.md#elementary-bounds-in-terms-of-binary-transfer-multiplicity)
forces a prime \(\ell\mid m\) to tend to infinity.
For large \(\ell\) the layer \(\ell\) has a primitive
root of order \(2k\ell\) by the
[Bang–Zsigmondy theorem](https://doi.org/10.1007/BF01692444).
The root is simple because its size exceeds every
repeated base. The layer abundance tends along a
subsequence to
\(2^f D_\ell(1+2^{-k})\) by the cyclotomic formula,
where \(D_\ell\mid D\) and \(f\) is a bounded integer.
This rational is greater than 1. It is at least 1 as
an abundance limit and has \(2^k+1>1\) as a factor
of its odd numerator. The unary-path gap excludes
a single terminal in this layer. If \(m\ne\ell\),
the distinct index \(m\) also tends to infinity and
has its own primitive simple root and terminal.
Thus \(m=\ell\), and the initial layer can have
no simple root. Its entire factor \(2^k+1\) is
therefore supplied directly to the repeated part.
For large \(\ell\), the \(\ell\) layer has no repeated
seed factors: all its prime factors are primitive
apart from a possible \(\ell\) dividing \(2^k+1\).
It is consequently prime or the product of two
distinct simple seed primes, according to whether the
two terminal paths merge or are disjoint.

If \(k\) tends to infinity, every layer has a primitive
simple root for sufficiently large \(k\). Some layer
with positive return has abundance tending along
a subsequence to a dyadic number \(2^fD_d>1\),
since the cyclotomic logarithmic error is
\(O(2^{-k})\) uniformly in \(d\). Its abundance again
requires both terminals for large \(k\). There is no
other layer, so \(m=1\).

### Unary paths from a Fermat seed

Suppose \(a=k\) is a large power of two.
Each seed prime has order \(2a\), so all seed roots
are simple and congruent to 1 modulo \(2a\).
Since \(2^a+1\equiv2\pmod3\), one root has residue
2 modulo 3 and supplies 3. If \(3\nmid D\),
the 3 is a binary simple terminal and is an
immediate child of that root. Whether the two
paths merge at this root or are disjoint, this
gives a bounded off-path count, so \(a\) is bounded.

Suppose instead that \(3\mid D\), and each prime
\(r\mid D\) satisfies
\[
 v_r(2^{\operatorname{ord}_r(2)}-1)=1.
\]
Then for large Fermat exponents there cannot be
two disjoint paths. On the root that supplies 3,
compare the initial value with the rational
reference 1 modulo \(2a\). Its first unary cost
is 1, and its odd multiplier is some \(c>1\)
divisible by 3. The next reference is \(1/c\).
Along a unary edge with dyadic cost \(b\) and
odd multiplier \(c'\mid D\), update the reference
by \(x\mapsto(x+1)/(2^b c')\).
The reduced reference is \(n/d\in(0,1)\) with
odd numerator and denominator, \(d\mid D\).
The denominator stays nontrivial because negative
valuation at 3 persists through every update.
The predicted cost \(v_2(n+d)\) is at most
\(1+\lfloor\log_2D\rfloor\), and equals the actual
cost as long as that much dyadic precision remains,
with at least one further bit.

In a run with no odd multipliers, the reduced
denominator \(d\) is fixed. The successive numerators
are the odd representatives in the orbit of
multiplication by \(2^{-1}\) modulo \(d\).
One cycle takes \(L=\operatorname{ord}_d(2)\) dyadic
steps. On actual primes its affine map is
\((p+C)/2^L\), where \(C=n(2^L-1)/d\).
Let \(r\) be the largest prime dividing \(d\).
The orders at smaller prime powers have no factor
\(r\), while the order at \(r^{v_r(d)}\) has
\(r\)-valuation \(v_r(d)-1\) by the assumed
valuation of \(2^{\operatorname{ord}_r(2)}-1\).
Thus \(v_r(2^L-1)=v_r(d)\) and \(r\nmid C\).
Modulo \(r\) each cycle translates by a nonzero
residue, and within \(r\) cycles a simple prime
would be divisible by the repeated base \(r\).
Hence a pure segment cannot contain \(rL\) edges.
There are at most \(\Omega(D)\) charged edges.
At sufficiently large \(a\) the initial precision
therefore bounds the length of the entire charged
root's unary path independently of \(a\).
The bounded off-path count rules out two disjoint
paths in this case.

### Removing a simple seed root

Suppose the binary seed is \(dP\) with \(P\) its
sole simple root and \(d=2^b-1\). If \(a>b\),
delete \(P\) and replace \(2^a\) by \(2^{a-b}\).
The resulting number is unitary perfect, since
\[
 d(P+1)=2^b(2^{a-b}+1).
\]
Equivalently the binary factor and the removed
simple factor have product of abundances
\(1+2^{-(a-b)}\). The repeated core stays fixed,
and with it the residual groups and the binary
transfer. If \(P\) has a simple child, deletion
preserves the binary terminal count and makes its
simple children the new seed roots.

This gives an additional restriction for Fermat
exponents with one root, since \(d=1\), \(b=1\).
The new exponent is \(2^s-1\) if \(a=2^s\). The
fixed-\(k\) result at \(k=1\) forces this to be prime
for all sufficiently large such solutions.
Thus both \(2^s-1\) and \(2^{2^s}+1\) must be prime.

### Prime transfers

For any fixed prime \(D\), there are only finitely
many solutions with at most two binary terminals.
In the fixed-\(k\) case, \(2^k+1\mid D\) forces
equality. The \(\ell\) layer has no repeat return
left and is a negative layer with reduced index 1.
The [pure-layer congruences](erdos1052-compressed-suppliers.md#consecutive-pure-layers-of-prime-power-index)
exclude this when \(k\ge8\). For \(k<8\) the
possible transfers \(3,5,17\) are covered by the
[small-transfer certificate](erdos1052-small-binary-transfer.py).
If \(k\) grows, the Fermat seed forces \(3\mid D\)
by the bounded off-path argument. This leaves
\(D=3\), covered by the same certificate.

### Transfers that are powers of 3

Assume \(D=3^u\). In the fixed-\(k\) case above,
\(2^k+1\mid 3^u\) forces \(k=1\), since this
factor is 2 modulo 3 for even \(k\). Hence all
sufficiently large odd exponents in this case
are primes \(t\). For \(t>3\), the direct repeated
factor in the seed is 3 exactly once, by lifting
the exponent. The simple root product is
\((2^t+1)/3\).

If there is just one simple root, it has a simple
child in a tree with two terminals. Apply the
deletion with \(b=2\). If the new solution still
has a single simple root, a second deletion gives
three large prime exponents \(t,t-2,t-4\), one of
which is divisible by 3. Thus there are two
disjoint seed paths after at most one deletion.
The Fermat case reduces to this odd case by the
first deletion, since 3 satisfies the order
valuation above and the Fermat seed must have
one root. In particular the only Fermat merge
positions for sufficiently large exponents are
the root or its first child.

For the disjoint paths at an odd prime exponent
\(t\), the two roots have product \((2^t+1)/3\).
The direct seed factor 3 leaves at most \(u-1\)
units of return in the paths. Both paths must
be arbitrarily long above any fixed cutoff in an
unbounded sequence. Otherwise one supplies only
boundedly many vertices off the other path, since
vertices below the cutoff are bounded in number.
The [modular verifier](erdos1052-prime-two-terminal.cpp)
excludes all four classes of odd prime exponents
modulo 12 when this budget is at most eight. A
separate real abundance argument covers larger
transfers.

### Real abundance bounds for the two disjoint paths

List each path upwards from its terminal. If a node
is \(p\), its parent is at least \(2p-1\). The function
\(B(p)=(p+1)/(p-1)\) satisfies
\[
 \frac{B(p)}{B(2p-1)}=1+\frac1p.
\]
Thus a path starting at \(p\) has abundance at most
\(B(p)\), including all larger nodes on the same path.

The two terminals are distinct primes at least 5.
If they are a pair other than 5 and 7, their combined
bound is at most \(8/5\). For the pair 5 and 7, the
least possible parent of 5 is 19, so its path has
abundance at most \((6/5)B(19)=4/3\). The first parent
of 7 is 13 or at least 41, since the only eligible
forms are \(2^b3^h\cdot7-1\) and 27 is composite.
If the parent is 13, its own parent is at least 103,
since 25, 51 and 77 are composite. These bounds give
the 7 path abundance at most
\((8/7)(14/13)B(103)=832/663\). It follows that
\[
 \frac{3^u}{2^{\lfloor\log_2(3^u)\rfloor}}>\frac{3328}{1989}
\]
excludes unbounded families at that fixed transfer.
This holds for infinitely many \(u\) by density of
the fractional parts of \(u\log_2 3\).

The [real abundance certificate](erdos1052-two-arm-abundance.py)
checks the other small transfers by building the two
paths upwards in increasing prime order. A state has
current partial abundance \(A<T\), where
\(T=3^u/2^{\lfloor\log_2(3^u)\rfloor}\). It records
the highest included node on each started path, the
last included prime and the remaining budget for the
3-adic factors. The next node on a started path is
\(2^b3^h p-1\), where \(p\) is its recorded node.
An unstarted path uses \(p=1\) for this same rule.
All candidates have \(b\ge1\), exceed the last prime,
and pass necessary tests for primality.

Write \(g=T/A-1>0\). If both paths have their next
node beyond \(H=2+\lfloor8/g\rfloor\), their combined
tail has abundance at most \(B(H)^2<1+g\). Otherwise
the verifier enumerates the first new node through
\(H\). It can prune an extension earlier when the
product of the upper bounds from the least candidate
next nodes, multiplied by \(A\), is strictly below
\(T\). A continuation at or above \(T\) cannot belong
to the original family, whose abundance is always
less than \(T\). The finite exhausted search therefore
gives a positive gap from below: every pruned part
of the search has an explicit upper bound below
\(T\), and a path pair that stops at an included
prefix has that prefix's abundance.

The default replay exhausts \(1\le u\le1000\). For
each of these transfers, at most two binary terminals
give only finitely many solutions.

### The paired-prefix certificate

The product of the two arm roots is \(1/3\)
modulo \(2^N\), for \(N\) up to the exponent of two
in the numerator's power of two. Each root divides
\(2^j+1\) for an odd \(j\), so its order for 2 is
twice an odd number. Euler's criterion shows that
\((2/P)=(-1)^{(P-1)/2}\) for a root \(P\), and the
supplementary law for 2 then gives \(P\equiv1,3\pmod8\).
The other root is determined by inversion once the
first root is lifted modulo \(2^N\).

On each unary prefix the verifier maintains the
exact affine relation \(P=2^S3^H x-C\) between the
root \(P\) and current node \(x\). When an edge
first becomes visible its dyadic cost is
\(v_2(x+1)\). A node of residue 2 modulo 3 must
spend positive return. If the residue is 1, the
return is zero and the child's residue is determined
by the dyadic cost. Modulo 5 the next allowed
residue is determined by the entire multiplier.
For each of 7, 11 and 13 the verifier keeps all
possible current residues. An edge transports these
by \(x=2^b3^h y-1\), retaining the allowable child
residues. Zero and minus one are excluded modulo
these primes and modulo 5, since the current node
and its simple child exceed 13 and the only odd
return base is 3. At an unseen edge the decoder
only charges the minimum forced by its residue
modulo 3.

Project the possible residues back to both roots
using their affine relations and compare their
product with the exact seed target. The same index
class must work at all auxiliary moduli. The
possible classes are the units modulo 60, split by
their residue modulo 12 to fix the product modulo
3 and 5. The verifier stores affine offsets modulo
\(2^{128}\), which suffices at the tested precisions,
and separately stores exact offsets modulo each
odd auxiliary prime. Every actual pair with long
enough unary arms survives the lifting until the
tested precision. The sets are empty by 126, 126,
119 and 118 bits for the four classes
\(1,5,7,11\pmod{12}\), respectively.
