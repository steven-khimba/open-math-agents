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

Each edge of the limiting chain gives $q_{j+1}+1=m_jq_j$ for an
integer $m_j\ge2$. The chain's abundance product is rational, since
the whole limiting abundance is $2$ and the repeated core has rational
abundance.

## Infinite unary prime chains have irrational abundance

Let \(q_0,q_1,\ldots\) be primes with
\(q_{j+1}=m_jq_j-1\) for integers \(m_j\ge2\).
The multipliers can have arbitrary prime factors. Set \(M_0=1\)
and \(M_{j+1}=m_jM_j\). The finite product telescopes and
the recurrence expands to
\[
  \prod_{i=0}^j(1+1/q_i)=\frac{(q_0+1)M_j}{q_j},
  \qquad
  \frac{q_j}{M_j}=q_0-\sum_{i=1}^j\frac1{M_i}.
\]
The right-hand sequence converges to a positive limit since
\(M_i\ge2^i\) and \(q_0\ge2\). Thus rational limiting abundance
would give a rational limit \(A/D\) for \(q_j/M_j\), with
\(D>0\). The integer errors
\[
  E_j=Dq_j-AM_j
      =D\sum_{i>j}\frac{M_j}{M_i}
\]
satisfy \(0<E_j\le D\) and \(E_{j+1}=m_jE_j-D\). In
particular \(m_j=(E_{j+1}+D)/E_j\le2D\).

Let \(S\) be the finite set of primes that divide infinitely
many multipliers. Beyond some index, every multiplier is
supported on \(S\). Let \(g\) be the part of \(D\) supported
on \(S\), and put \(D'=D/g\). Eventually \(g\mid M_j\),
so \(E'_j=E_j/g\) is an integer in \([1,D']\). For each
\(r\in S\), the exponent of \(r\) in \(M_j\) tends to
infinity and \(q_j>r\) eventually. Hence
\[
  E'_j=D'q_j-A(M_j/g)\not\equiv0\bmod r
\]
for all sufficiently large \(j\).

On this suffix the states \(E'_j\) are coprime to every prime
in \(S\) and \(E'_{j+1}+D'=m_j E'_j\). Given a next state
\(z\), the multiplier is uniquely determined as the part
of \(z+D'\) supported on \(S\). The preceding state is
the complementary factor. In the finite graph of states,
each vertex therefore has at most one incoming edge. Restrict
to the states visited infinitely often. Each has an outgoing
edge to another such state, so counting edges forces each to
have exactly one outgoing edge there. The path eventually
stays in this restricted graph and is periodic there. Its
multipliers are therefore eventually periodic as well.

One full period acts on the primes by an affine map with
leading coefficient a product of the multipliers. Start at
a prime \(q_j\) in the periodic suffix larger than every
prime in \(S\). This map is a permutation modulo \(q_j\).
It returns the residue zero to itself after finitely many
periods, so a later and larger chain term is divisible by
\(q_j\). This contradicts primality.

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

Suppose an infinite family has at most \(K\) repeated odd bases
and at most \(L\) terminal simple primes. The repeated bases
and their exponents may vary. By
[bounded-dyadic-exponent finiteness](https://github.com/lefttosolve2/open-math-agents/pull/41143),
pass to a sequence with \(a\to\infty\). On a diagonal
subsequence, each odd prime's exponent either stabilises,
possibly at zero, or tends to infinity.

Assigning each simple vertex to one of its terminal
descendants gives a uniform log-abundance tail bound
\(2L/X\) for simple primes above \(X\). The repeated
components of size greater than \(X\) contribute at most
\(K/X\). Thus the total odd abundance passes to the limit,
where it is 2. At most \(K\) repeated prime powers survive
with finite exponent. Divergent exponents contribute a
factor of 1. There must be infinitely many retained simple
primes, since a finite product of the surviving odd factors
could equal 2 only if it had one factor of 2-adic valuation
one, and every individual odd factor is strictly smaller
than 2.

There are at most \(L\) terminal simple primes in the
limit. For any retained simple prime \(q\), the finitely
many odd divisors of \(q+1\) determine its terminal status
once their simple or repeated status stabilises. Every
vertex of the limiting simple forest has a terminal
descendant by strict decrease towards the children.
Every terminal gives one upward chain, and two chains that
meet have the same subsequent ancestors by unique supply.
There are therefore finitely many merging vertices. Beyond
a finite prefix the infinite part consists of disjoint
unary prime chains, whose multipliers may carry odd
transfer.

If there were just one infinite tail, its abundance would
be 2 divided by the product of the finite retained factors.
That would contradict
[arbitrary-multiplier unary irrationality](#infinite-unary-prime-chains-have-irrational-abundance).
Thus at least two distinct infinite unary tails survive.
The remaining problem is to rule out a rational product of
their individually irrational abundances.

In particular, for fixed \(K,J\), there are only finitely
many solutions with at most \(K\) repeated odd bases and
with all but at most \(J\) simple primes on one ancestry
path. Such a solution has at most \(J+1\) terminal simple
primes. If two disjoint infinite tails survived, select
\(J+1\) primes from each after the last merging vertex.
Comparability between two fixed retained primes stabilises:
any path between them uses only simple primes between their
values, whose membership stabilises. No path in a
sufficiently late finite solution could therefore contain
primes from both selected sets. It would miss at least
\(J+1\) of the simple primes, contrary to the hypothesis.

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
[unary-chain irrationality argument](#infinite-unary-prime-chains-have-irrational-abundance)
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

## Gap prefixes that cannot recur

Let \(q_{i+1}=2^{u_i}q_i-1\) be an infinite chain of odd
primes, with every \(u_i\ge1\). Fix any tail, write its first
prime as \(p\), and reduce its gap word \((u_0,u_1,\ldots)\)
modulo \(d=\operatorname{ord}_p(2)\). Some finite prefix of
this reduced word has no second occurrence within the tail.

To prove this, let \(g_n\) be the affine map on
\(\mathbb F_p\) obtained by composing the first \(n\) steps,
each of the form \(x\mapsto2^{u_i}x-1\). These maps belong
to a finite group. For \(L\ge1\) let \(H_L\) consist of
the maps \(g_n\) at positive positions \(n\) where the
next \(L\) reduced letters match the initial \(L\) letters.
If every prefix recurs, these nested finite sets are
nonempty, so \(H=\bigcap_{L\ge1}H_L\) is nonempty.

For \(g,h\in H\) and any \(L\), first choose a positive
return position \(m\) for \(h\) at length \(L\). Then
choose a positive return position \(n\) for \(g\) at
length \(m+L\). The block starting at \(n\) repeats the
first \(m\) affine steps, followed by the same \(L\)
letters seen at \(m\). Thus \(n+m\) is a return at
length \(L\), and \(g_{n+m}=h g\). It follows that
\(h g\in H\). Every nonempty finite subsemigroup of a
group contains the identity, by taking positive powers
of one of its elements. Some positive \(n\) therefore has
\(g_n=1\), which implies \(q_n\equiv p\equiv0\pmod p\).
Since the chain is strictly increasing, \(q_n\) is composite.

The word also has a nonrecurring prefix after deleting its
first letter \(u_0\), while keeping the same modulus \(d\).
If every prefix of the shortened word recurred, some letter
would precede positive occurrences of arbitrarily long
prefixes, by finiteness of the alphabet. Prepend that letter
to the shortened word. Every prefix of the resulting word
would recur. The replacement leaves the first image of
\(0\) equal to \(-1\) and all subsequent affine steps
unchanged modulo \(p\), so the same contradiction follows.

In particular, no prime chain has an eventually uniformly
recurrent gap word, meaning one in which every finite block
occurs with bounded gaps. The same proof applies to ordinary
prefix recurrence after reduction modulo \(d\), even when
the unreduced gap word uses unbounded step sizes. It leaves
open products of pure tails whose prefixes do not recur.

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

For two pure paths the
[merged positions](erdos1052-two-path-overlap.md) grow strictly
slower than the Fibonacci upper bound if the product is
rational. The [paired error](erdos1052-two-path-errors.md)
also rules out sustained simultaneous gaps at the equality
scale. These bounds alone allow a rational product: two
[disjoint odd integer paths](erdos1052-two-path-countermodel.md)
with individually irrational abundances have product exactly
2. Passing from integer paths to prime paths is essential.

### A covering bound for the pure tails

After the transitions modulo 3 and 5 settle, each
infinite pure path uses dyadic costs in one of the classes
\(b\equiv1,3\pmod4\). Discard enough initial nodes that
all nodes and their children exceed 13. For each of
\(7,11,13\), a node avoids residues 0 and \(-1\): the
first is composite and the second would put that prime
in the successor, whose only odd factor is its child.
The allowed forward map for cost \(b\) is
\(q\mapsto2^b q-1\) modulo \(1001=7\cdot11\cdot13\).
For a cost word of total cost \(S\), give the word
weight \((81/100)^S\). Weights multiply on concatenation.
Because \(2^{60}=1\pmod{1001}\), an admissible cost
class with representative \(b\) from 1 to 59 has total
weight \((81/100)^b/(1-(81/100)^{60})\). This reduces each
one-step sum to a finite weighted transition matrix.

The [exact matrix check](erdos1052-pure-path-cover.py)
shows that the maximum row sum for 74 steps in class 1
is strictly below 1. In class 3 one step already suffices.
The row sum counts all words of that length, with weights;
it ignores primality conditions beyond the three moduli.
Thus the weighted sum over *all* finite admissible words
from a fixed starting prime converges, by grouping words
into blocks and a bounded remainder. In particular at
most \(O((100/81)^n)\) words have total cost at most \(n\).

Stop each infinite word just before its costs would
first exceed \(n\). Each remaining normalized tail
\(q_0-\sum_i2^{-S_i}\) lies in an interval of length
\(2^{-n}\) determined by the retained word. Three paths
therefore give at most \(O((100/81)^{3n})\) boxes of side
\(2^{-n}\). A path abundance is the reciprocal of its
normalized tail times a fixed factor. For fixed start
primes the product of these reciprocals is Lipschitz,
since the denominators are at least \(q_0-1\). Hence
the product set has Hausdorff dimension at most
\(3\log_2(100/81)<1\). Finite initial forests, including
all charged and branching nodes in a bounded-transfer
limit with at most three terminals, only give a
countable union of such sets and finite products.
This bounds the size of the possible limiting abundance
set. Deciding membership of a particular required
dyadic rational remains open.

The same covering argument works for four tails with
\(x=841/1000\) in place of \(81/100\). The larger
[integer certificate](erdos1052-four-path-cover.cpp)
keeps residues modulo \(7\cdot11\cdot13\cdot17\cdot19\cdot23\).
It transports the first ten costs in each class exactly
and bounds the remaining geometric sum by multiplying
it by the previous maximum row sum. Each scaled integer
weight and row sum is rounded upwards. After 86 steps
in class 1 the maximum is at most \(97010996/10^8\), and
after three steps in class 3 it is at most
\(94673713/10^8\). Both are below 1. The four-tail
product set therefore has Hausdorff dimension at most
\(4\log_2(1000/841)<1\), with the same conclusion for
finite initial forests and bounded-transfer limits
having four binary terminals.

The same certificate at \(x=880/1000\) gives peak row sum
\(61367957/10^8\) after 24 steps in class 3. Thus an
individual class 3 tail has dimension at most
\(\log_2(1000/880)\) by the same covering count. For five
tails of which at least four are class 3, use the sharper
bound on those four and the original bound on the other.
The product set has dimension at most
\[
4\log_2(1000/880)+\log_2(1000/841)<1.
\]
The strict inequality is equivalent to the integer check
\(2\cdot841\cdot880^4>1000^5\). This covers five tails
with the stated class restriction and still leaves
membership of a fixed rational target open.

```sh
c++ -O3 -std=c++20 erdos1052-four-path-cover.cpp -o /tmp/erdos1052-four-path-cover
/tmp/erdos1052-four-path-cover
```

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
unary-chain irrationality argument. The finite prefix
tree then gives a gap on both sides of \(V\).

### An explicit one-terminal bound uniform in the transfer

Suppose the binary forest is unary from terminal \(p_0\) up to seed
root \(p_N\), with \(p_0+1=2^{b_0}c_0\) and direct seed factor \(D_0\),
so \(D_0p_N=2^a+1\). Write
\(p_{i+1}+1=2^{b_{i+1}}c_{i+1}p_i\) and
\(B_i=2^{S_i}G_i\) for the product of multipliers through node \(i\),
excluding \(p_0+1\). The odd valuation balance gives \(D=D_0c_0G_N\).
With \(j=\lfloor\log_2D\rfloor\), \(T=D/2^j\) and
\(R=(p_0+1)/T\), telescoping the abundance gives
\[
 B_NR=\frac{2^a}{D_0},\qquad a=j+b_0+S_N.
\]
Set \(e_i=p_i-B_iR\). The exact recurrence is
\[
 e_N=1/D_0,\qquad e_{i+1}=2^{b_{i+1}}c_{i+1}e_i-1.
\]
Reading backwards shows that \(0<e_i\le1\). Its reduced denominator
is exactly \(d_i=D/(c_0G_i)\), with odd numerator since \(j\ge1\).
In particular \(e_i<1\) whenever \(d_i>1\), and every charged edge
shrinks the denominator by a factor at least 3. If \(D_0=1\) and
\(a\ge4\), the prime \(2^a+1\) has \(a\) a power of two. It cannot
end with a cost-one pure edge, whose child \(2^{a-1}+1\) would then
be composite. Since \(e_i=1\) forces all its subsequent edges to be
pure and of cost one, in these large cases every pure stretch has
nontrivial denominator. Any charged edge has multiplier at most
\(2d_i\), because \(e_i\ge1/d_i\) and \(e_{i+1}+1\le2\).

On a pure stretch of denominator \(d\), write \(e_i=n/d\) with
\(0<n<d\) odd. The cost is the first \(b\) for which \(2^bn>d\): the
next numerator \(2^bn-d\) must lie in \((0,d)\). These are the odd
representatives on the multiplication-by-2 cycle modulo \(d\). One
cycle takes \(L=\operatorname{ord}_d(2)\) dyadic bits. It acts on the
actual primes by \(p\mapsto2^Lp-e_i(2^L-1)\). If the largest prime
\(r\mid d\) is non-Wieferich, then \(v_r(2^L-1)=v_r(d)\): the orders
at powers of smaller primes have no factor \(r\), while the order at
\(r^{v_r(d)}\) has \(r\)-valuation \(v_r(d)-1\). Thus the cycle
translates nontrivially modulo \(r\). The actual primes are simple
and cannot equal this repeated base. The stretch has fewer than
\(rL\le d^2\) dyadic bits, including the last partial cycle.

For \(a\ge\log_2(2D)\), the binary abundance is at least
\((1+1/D)/(1+1/(2D))=1+1/(2D+1)\). The unary-tail bound gives
\(p_0\le4D+3\), hence \(b_0=O(\log D)\). If all prime divisors of
\(D\) are non-Wieferich, the pure-stretch costs sum to at most
\(D^2(1+1/9+1/9^2+\cdots)=(9/8)D^2\). The charged costs contribute
at most \(\lfloor\log_3 D\rfloor\log_2(2D)\). Therefore
\(a=O(D^2)\) uniformly in \(D\) in this branch, or
\(D\gg\sqrt a\). If the non-Wieferich support lies below a fixed
\(r_{\max}\), each stretch costs at most \(r_{\max}d\) and the
successive denominators sum to at most \(3D/2\), giving a linear
bound in \(D\) up to \(O((\log D)^2)\) overhead. For \(D=3^u\),
translation modulo 3 allows fewer than two full periods in each
pure stretch, since the starting residue also avoids zero.
Its period has \(L=2d/3\), so the total pure cost is at most
\(2D\) and \(a\le2D+O((\log D)^2)\). The same arguments work
whenever the indicated affine translation is available at an
active repeated prime in each cycle.

There is an unconditional explicit bound as well. Reduce the affine
cycle modulo the starting simple prime \(p\) of the stretch. It is
a permutation, so within \(p\) cycles it would revisit zero,
which is impossible for a later larger prime. The stretch has fewer
than \(pL\le pD\) dyadic bits. Starting from \(x_0=4D+3\), define
\(x_{i+1}=2D x_i 2^{D(x_i+1)}\). Each pure stretch followed by a
charged edge takes a prime at most \(x_i\) to one at most \(x_{i+1}\);
the same upper bound also covers the final pure stretch. With
\(c=\lfloor\log_3D\rfloor\) we obtain \(2^a+1\le D x_{c+1}\).
For the omitted small exponents, \(a<\log_2(2D)\) or \(a<4\).
This gives a finite bound directly from \(D\), including Wieferich
support.

### A uniform bound from the divisor layers

Write \(a=km\) with \(k\) a power of two and \(m\) odd.
Let \(t=\tau(m)\), and let \(\epsilon=1\) if \(k=1\)
and \(3\mid m\), and \(0\) otherwise. Except for the
order-six case counted by \(\epsilon\), each divisor
\(d\mid m\) has a primitive prime \(p_d\) of order \(2kd\)
by the [Bang–Zsigmondy theorem](https://doi.org/10.1007/BF01692444).
These primes are distinct, and \(p_d\ge1+2kd\).
If \(p_d\) is simple, the tree rooted there supplies
one binary terminal. With at most \(L\) binary terminals,
at most \(L\) of these representatives are simple.
The remaining primes divide \(D\) directly and occur at
least squared in the repeated component \(C\). In
particular \(\omega(D)\ge t-\epsilon-L\).

If \(t>\epsilon+L\), there is at least one repeated
representative and their product is strictly above
\[
 (2k)^{t-\epsilon-L}\frac{m^{t/2-L}}{3^\epsilon}.
\]
Indeed, the product of all divisors of \(m\) is
\(m^{t/2}\), the exceptional index is 3, and each
of the at most \(L\) discarded indices is at most
\(m\). The same lower bound holds for both \(D\)
and \(\sqrt C\). For two terminals and \(t\ge5\)
this gives the explicit bounds
\[
 m<(3^{2\epsilon}C)^{1/(t-4)},\qquad
 k<\tfrac12(3^\epsilon\sqrt C)^{1/(t-\epsilon-2)}.
\]
These hold without fixing the transfer. The argument
leaves odd indices with at most four divisors, namely
\(1,\ell,\ell^2,\ell^3,\ell_1\ell_2\) for distinct
odd primes in the final case.

### Transferring two order lemmas from other problems

The LTE argument in [Mersenne square factors](https://github.com/lefttosolve2/open-math-agents/pull/118498)
also works for the binary plus seed. If \(p\) is
primitive with \(\operatorname{ord}_p(2)=2a\), then
\(p\nmid2^a-1\) and \(p-1=2ah\) with \(p\nmid h\).
Thus
\[
 v_p(2^a+1)=v_p(2^{2a}-1)=v_p(2^{p-1}-1).
\]
For an odd prime index \(t>3\), this applies to every
prime divisor of \((2^t+1)/3\), since 3 is the only
possible order-two prime and occurs exactly once.
Squaring in this seed therefore requires a base-2
Wieferich prime of order \(2t\). Neither 1093 nor
3511 has an order of that form. This does not rule
out other Wieferich primes.

The growth argument in the [MathOverflow order formula](https://github.com/lefttosolve2/open-math-agents/pull/117276)
also gives an elementary proof that the LCM of the
orders of 2 over all prime divisors of \(2^a+1\) is
\(2a\), except at \(a=3\). If the LCM is \(2a/t\),
all its local orders have the same dyadic valuation
as \(2a\), so \(t\) is odd. With \(x=2^{a/t}\), each
prime of \(x^t+1\) divides \(x+1\). Lifting the
exponent gives \(x^t+1\mid(x+1)t\), impossible for
odd \(t\ge3\) except \((x,t)=(2,3)\). This identity
uses all prime factors, including even valuations.
The odd-valuation version needs a separate argument.

### An exact gap for forests with forks

The [bounded-terminal verifier](erdos1052-bounded-terminal-transfer.py)
works directly on the binary forest for any fixed
odd \(D>1\) and terminal cap \(L\). It allows every
fork whose children are roots of the current prefix.
If the prefix has \(j\) roots and has already started
\(\ell\) terminals, each omitted vertex is on a path
above one of those roots or above one of at most
\(L-\ell\) not yet started terminals. To see this,
follow children downwards until first entering the
prefix or reaching a terminal. The parent of any
node in the full forest is unique, so all omitted
ancestors assigned to the same endpoint lie on one
chain. The chains may overlap. Counting the overlap
in each chain gives an upper bound.

Write \(B(x)=(x+1)/(x-1)\). Each such chain with
first omitted prime at least \(x\) has abundance at
most \(B(x)\), by the telescoping bound below. A
prefix of abundance \(A<T\) therefore has upper
bound \(A B(x)^p\) if the first omitted vertex is
at least \(x\), where \(p=j+L-\ell\). Put
\(g=T/A-1\in(0,1)\) and take
\(H=2+\lfloor4p/g\rfloor\). Then
\(2p/(H-1)<g/2\), so \(B(H)^p<\exp(g/2)<1+g\).
The verifier checks this inequality in exact rational
arithmetic and only enumerates next primes through
\(H\). Each candidate has the form
\(2^b c\prod_{q\in U}q-1\) with \(b\ge1\),
where \(U\) is the selected set of current roots and
\(c\) divides the remaining transfer. The choice
\(U=\varnothing\) starts a terminal. Direct seed
factors can only reduce the transfer available to the
simple vertices, so spending up to the full \(D\)
is a valid relaxation. Primality tests only reject
certified composites. Any candidate giving abundance
at or above \(T\) can be discarded because the true
binary forest has abundance \(T/(1+2^{-a})<T\).

When the search exhausts its states, each pruned
region has an upper bound strictly below \(T\), and
there are only finitely many of those bounds. Thus
there is a uniform gap from below, bounding \(a\).
The residual enumeration at fixed \(D\) and fixed-core
uniqueness then give finiteness. The default replay
exhausts all 5,000 odd transfers from 3 to 10,001 with
at most two binary terminals. The extended replays are

```sh
python3 erdos1052-bounded-terminal-transfer.py 10001 --terminals 3
python3 erdos1052-bounded-terminal-transfer.py 511 --terminals 4
```

They exhaust the same 5,000 transfers with three
terminals and the 255 odd transfers from 3 to 511
with four terminals, allowing all merge positions.
Individual three-terminal replays for \(D=3^9,3^{10},
3^{11},3^{12}\) also exhaust, giving finiteness for all
powers of 3 through \(3^{12}\) at that terminal cap.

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

### A periodic obstruction in a pure prime-index layer

For odd prime \(\ell\), a pure \(\ell\) layer with one
terminal consists of a unary path with sole root
\(F=(x^\ell+1)/(x+1)\), where \(x=2^k\). Its total
dyadic cost is \(k(\ell-1)\), since dividing the
corresponding power of two by \(F\) gives a number in
\((1,2)\). The bits of \((x^{\ell-1}-1)/(x+1)\),
the difference of that power of two and \(F\), consist
of \((\ell-1)/2\) blocks of \(k\) ones at positions
\(2ik,\ldots,(2i+1)k-1\). The bottom terminal is
\(M=2x-1\). Read upwards, each complete word of
\(k-1\) cost-one edges followed by one cost-\(k+1\)
edge acts by \(q\mapsto x^2q-(x-1)^2\). The word
occurs \((\ell-3)/2\) times.

For \(k\ge2\), the prime \(M\) is greater than 3 and
\(x\equiv1/2\pmod M\), so \(x^2-1\) is invertible
modulo \(M\). After translating by its fixed point,
the affine map has period dividing the order of
\(x^2\), which divides \(k+1\) because
\(2^{k+1}\equiv1\pmod M\). If the word occurs
\(k+1\) times, an ancestor of \(M\) is divisible by
\(M\) and is larger than \(M\). Thus \(\ell\le2k+3\).
For \(k=1\) the map modulo 3 is a nonzero translation
and the same argument gives \(\ell\le7\).

For at most three terminals there is also a gap for pure
layers at the remaining small values \(k=1,2,4\). Their
abundance tends from below to \(1+2^{-k}\). Reuse the
[forest verifier](erdos1052-bounded-terminal-transfer.py)
with this target and with the only allowed charge equal
to 1. This exhausts 17, 9 and 6 states respectively,
giving a positive gap from below in all three cases.
The [pure negative layer test](erdos1052-compressed-suppliers.md#consecutive-pure-layers-of-prime-power-index)
already excludes the large prime-index pure layers at
\(k\ge8\). Thus at fixed transfer, a growing prime-index
layer in an unbounded family with at most three binary
terminals must receive positive return, for every \(k\).

```sh
python3 erdos1052-bounded-terminal-transfer.py --pure-prime-layer
```

### The exponent shapes with three binary terminals

Fix \(D\) and allow at most three binary terminals.
In an unbounded family, again either \(k\) stays
fixed and \(a=k\ell\) for a growing odd prime \(\ell\),
or \(k\) grows and \(a=k\). The proof uses the same
unary gap and the following extra observations.

For fixed \(k\), two growing primes dividing \(m\)
would each force two terminals in their own layers.
There is just one growing prime \(\ell\), so after
passing to a subsequence \(m=d\ell^v\) with fixed
\(d,v\) and \(\ell\nmid d\). If \(d>1\), put
\(F_d=\Phi_d(-2^k)\). The identity
\[
 \Phi_{d\ell}(-2^k)=\Phi_d(-2^{k\ell})/F_d
\]
shows that the abundance of the \(d\ell\) layer tends
along a subsequence to \(2^f D_{d\ell}F_d/2^{k\varphi(d)}\),
with the bounded integer \(f\) and layer transfer
constant on that subsequence. This is a dyadic number
greater than 1, since its odd numerator contains
\(F_d>1\) and its value is at least 1. It needs two
terminals in addition to the two in the \(\ell\) layer.
Hence \(d=1\). Three or more powers of \(\ell\) also
supply at least four terminals in total.

If \(m=\ell^2\), the \(\ell^2\) layer has just one
terminal. Put \(B=k\ell\), \(x=2^B\), and
\(F=(x^\ell+1)/(x+1)\). The normalized layer size
\(F/x^{\ell-1}\) tends to 1. Any positive return
would make the limiting abundance a dyadic number
greater than 1 and require a second terminal. The
pure layer consists of one unary path, so \(F\) is
its sole root. Its limiting abundance must be 1,
and its total dyadic cost is consequently
\(S=B(\ell-1)\) for all sufficiently large \(\ell\).
Expanding the unary recurrences downwards from
\(F\), the set bits of \(2^S-F\) record the successive
dyadic partial sums, starting at zero and stopping
just before the terminal cost. But
\[
 2^S-F=(x-1)(1+x^2+\cdots+x^{\ell-3}).
\]
Inside each block of bits the consecutive costs
are 1. Between adjacent blocks the cost is \(B+1\),
and the terminal is \(2^{B+1}-1\). Every node
exceeds 11 for large \(B\). The map \(p\mapsto2p-1\)
acts on \(p-1\) by multiplication by 2 modulo 11,
which runs through all nonzero residues within ten
steps. A block of at least ten such steps therefore
forces residue 1 modulo 11 at each node, since no
node can be divisible by 11. The edge between two
blocks forces \(2^{B+1}-1\equiv1\pmod{11}\), or
\(10\mid B\). This is impossible for \(B=k\ell\)
with \(\ell\) large and \(k\) a power of two.

Finally let \(k\) grow. Every layer has a primitive
simple root. The initial layer cannot be pure, since
its abundance would be at least \(2^{k+1}/(2^k+1)\),
which tends to 2, above the limiting total \(T<2\).
Its positive return forces two terminals by the
unary gap. Any remaining layer must be the sole
additional layer, at a prime index \(m\), and must
be pure, since a charged layer would need two more
terminals. The [pure negative layer test](erdos1052-compressed-suppliers.md#consecutive-pure-layers-of-prime-power-index)
excludes a pure layer at prime index for \(k\ge8\).
Thus \(m=1\).

### The exponent shapes with four binary terminals

Fix \(D\) and allow at most four binary terminals.
If \(k\) stays fixed, in an unbounded family the odd
index has one of the forms \(\ell,\ell^2,q\ell\), where
\(\ell\) is a growing prime and \(q\) is a fixed odd
prime. Two growing primes would use two terminals each
in their own layers and a fifth in their product layer.
For the sole growing prime write \(m=d\ell^v\) along
a subsequence. For every \(c\mid d\), the \(c\ell\) layer
requires two terminals by the same cyclotomic limit
as in the three-terminal proof. Thus \(d=1\) or \(q\).
When \(d=q\), the layers \(\ell\) and \(q\ell\) exhaust
all four terminals, so \(v=1\).

If \(d=1\) and \(v\ge3\), the \(\ell\)-layer takes
at least two terminals. Both the \(\ell^2\) and
\(\ell^3\) layers have simple primitive roots and they
cannot both be pure by the [consecutive negative-layer test](erdos1052-compressed-suppliers.md#consecutive-pure-layers-of-prime-power-index).
The charged layer uses two terminals and the other
uses at least one, exceeding four. If \(v=2\), the
\(\ell^2\) layer needs two terminals, since a charged
one-terminal layer violates the unary gap and a pure
one-terminal layer violates the bit-block argument.

Thus in either composite case the two growing layers
have two terminals each. The fixed layers are supplied
directly to the repeated part, giving the divisibility
conditions
\[
 2^{kq}+1\mid D\quad(m=q\ell),\qquad
 2^k+1\mid D\quad(m=\ell^2).
\]
For powers of 3 these require \(k=1\), since otherwise
the left side is 2 modulo 3. In the first case \(q=3\)
by \(v_3(2^q+1)=1+v_3(q)\). In the second case the
\(\ell^2\) layer cannot be pure: the negative-layer
test at reduced exponent \(k\ell=\ell\) would force
\(2^{\ell+1}-1\) to be prime. Thus for \(D=3^u\) the
fixed-\(k\) composite exponents reduce to \(3\ell\)
and \(\ell^2\), with positive return in the latter's
top layer.

If \(k\) grows, the initial layer cannot be pure, since
its abundance would tend to 2 or more. It needs two
terminals. If \(m\) is composite, the only way to have
at most two additional terminal-bearing layers is
\(m=\ell^2\). Both prime-power layers would then have
one terminal, so both must be pure by the unary gap.
Consecutive purity is impossible by the same test.
Consequently \(m=1\) or \(m\) is prime, with both layers
charged when \(m\) is prime.

### Splitting a power-of-three transfer between two growing layers

In the four-terminal classification, take \(D=3^u\)
and consider either composite case \(a=3\ell,\ell^2\),
or the case \(a=k\ell\) with \(k\) growing. The two
terminal-bearing layers each have two terminals.
Put \(M(n)=3^n/2^{\lfloor\log_2(3^n)\rfloor}\).
In each case there are positive integers \(n_1,n_2\)
with sum \(u\) such that the two layer abundances
converge along a subsequence to \(M(n_1),M(n_2)\).

For \(a=3\ell\), the fixed layers supply \(3^2\)
directly. For the growing layers, writing \(x=2^\ell\),
the seed factors are \((x+1)/3\) and \((x^2-x+1)/3\).
Their layer abundances are therefore \(2^{f_i}3^{h_i+1}\)
times factors tending to 1, where \(h_i\) counts the
return at 3 and \(f_i\) is the dyadic cost minus the
degree of the layer evaluated in powers of 2. Thus
\(n_i=h_i+1\) and \(n_1+n_2=u\). For \(a=\ell^2\),
the fixed layer supplies 3 directly and the growing
seed factors are \((2^\ell+1)/3\) and
\((2^{\ell^2}+1)/(2^\ell+1)\). Here \(n_1=h_1+1\)
and \(n_2=h_2\ge1\), because the top layer cannot
be pure. For growing \(k\) and \(a=k\ell\), both
layers are charged, with no fixed layer, and the
normalized cyclotomic factors tend to 1. This gives
\(n_i=h_i\ge1\). In all three cases pass to a
subsequence with fixed \(n_i,f_i\). The latter are
bounded because each layer's abundance is between
1 and 2. As \(3^{n_i}\) is an odd power greater than
1, the limiting abundance is strictly between 1
and 2 and its dyadic scaling is determined.

The other layers have abundance 1. The product of
the limits is therefore \(M(u)\), which forces
\[
 \{n_1\log_2 3\}+\{n_2\log_2 3\}<1.
\]
A positive partition of \(u\) satisfies that inequality
if and only if some \(1\le n<u\) has
\(\{n\log_2 3\}<\{u\log_2 3\}\). The three branches
are hence excluded at every record low of this
sequence of fractional parts, including \(u=2,7,12,53\).
There are infinitely many such records by irrationality
and density. This condition is independent of the
finite certificate below.

The [two-sided mantissa search](erdos1052-bounded-terminal-transfer.py)
checks whether any forest with two terminals and
arbitrary 3-adic return has abundance in a small
interval containing \(M(n)\). Its endpoints are
\((j-1)/2^{80}\), \((j+2)/2^{80}\) with
\(j=\lfloor2^{80}M(n)\rfloor\), so \(M(n)\) is
strictly interior. Search as in the uniform cap,
using the lower endpoint as the tail target. A
prefix at or above the upper endpoint can never
reenter the interval, because adding vertices
increases abundance. Any prefix within the interval
would fail the check. The replay verifies gaps for
all \(1\le n\le5000\).

```sh
python3 erdos1052-bounded-terminal-transfer.py --three-power-mantissa-gaps 5000
```

This proves finiteness for each \(D=3^u\) through
\(u=5000\) with at most two binary terminals,
since the binary abundance tends to \(M(u)\).
For the three four-terminal branches above, when
\(u\le10001\) at least one of the positive summands
\(n_i\) is at most 5000. The associated layer would
eventually enter its excluded interval. Hence for
these transfers an unbounded four-terminal family
can only have \(a=k\ell\) with fixed \(k\), or
\(a=k\) with \(k\) growing.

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
therefore bounds the length and total dyadic cost
of any entirely unary component starting at that
root. At its terminal the remaining precision also
bounds \(v_2(p+1)\) by the same reference rule. Since
all odd factors of the terminal successor divide
\(D\), the terminal prime is bounded. Reversing the
bounded sequence of unary edges bounds the seed
root, contradicting its order \(2a\). Thus the
component containing this charged root must have a
fork, independently of how many other components
there are.

### Allowing Wieferich transfer primes

There is a second way to end a long pure run. All
its nodes except possibly the last have residue 1
modulo 3 because their unary successors do not
supply 3. Thus every edge between these nodes has
odd dyadic cost. It is enough to show that any
reference cycle for the active denominator contains
an even edge, or that its affine map translates
nontrivially at an active prime as above.

This extends the charged-unary exclusion to fixed
\(D=3^u1093^v3511^w\). The orders at 1093 and 3511
are 364 and 1755 respectively, and their valuations
\(v_r(2^{\operatorname{ord}_r(2)}-1)\) are both 2.
If either occurs to exponent \(f\ge2\) in the active
denominator, then \(v_r(L)=f-2\), since neither
prime divides the other orders. Translation at
that prime then ends the run. With both exponents
at most one, translation at 3 works when the active
3-exponent \(e\) is at least 4, since
\(v_3(1755)=3\). If 3511 is absent, any active
\(e\ge1\) suffices because \(3\nmid364\). More
generally an active 3 gives the same conclusion
for any support whose other primes have orders
prime to 3, even if they are Wieferich primes.

The remaining active denominators involving 3511
are \(3511\,3^e\) and \(1093\cdot3511\,3^e\)
for \(0\le e\le3\). The [orbit check](erdos1052-fermat-wieferich-orbits.cpp)
exhausts the reduced odd numerators for each
denominator \(d\). It follows the permutation
\(n\mapsto(n+d)/2^{v_2(n+d)}\) on odd reduced
residues. Each cycle has an even edge, ruling out
long pure runs for these eight denominators.

The case with no active 3 and only 1093 in the
nontrivial denominator can occur on a unary path
whose first charged edge uses 1093. The first
reference numerator is 1. Until a node spends 3,
its reference numerator stays 1 modulo 3: the
actual nodes are 1 modulo 3, the edge cost is odd,
and the denominator and all odd multipliers are 1
modulo 3. Since the order modulo each power of
1093 is even, the orbit of any numerator \(n\) under
multiplication by \(2^{-1}\) contains \(d-n\). The
latter is even and is 0 modulo 3. Halving it until
it is odd gives an odd orbit member 0 modulo 3,
contradicting the reference invariant on a long
pure run. Thus all pure runs remain bounded. The
number of charged edges is bounded by the fixed
transfer, giving the same terminal bound or forcing
a fork in the charged component.

```sh
c++ -O3 -std=c++20 erdos1052-fermat-wieferich-orbits.cpp -o /tmp/erdos1052-fermat-wieferich-orbits
/tmp/erdos1052-fermat-wieferich-orbits
```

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

### Fermat exponents with a divisible index

Fix \(D=3^u\) and allow at most three binary terminals.
For all sufficiently large \(a=2^s\), there is no such
solution if \(s\) is divisible by one of \(4,6,10,11,29\).
With one seed root, peeling would replace \(a\) by
\(2^s-1\). For sufficiently large \(s\) in these
progressions, \(s\) is composite, so \(2^s-1\) is
composite as well. This contradicts
the three-terminal exponent classification at fixed
\(k=1\). With three roots all components would be
unary, contradicting the charged Fermat root argument.

With two roots \(P,Q\), their product \(2^a+1\) is 2
modulo 3. Take \(P\equiv2\pmod3\) and \(Q\equiv1\pmod3\).
The component of \(P\) must fork and use two terminals,
leaving the component of \(Q\) unary. Both roots are 1
modulo \(2a\). For any fixed depth, the initial path
from \(Q\) has only cost-one uncharged edges when \(s\)
is large. In fact the current node stays 1 modulo 3
and is 1 modulo a power of two losing one bit per edge.
It cannot terminate at that depth, since a cost-one
uncharged terminal would have to be 1. Modulo each
prime \(q\) below these runs force \(Q\equiv1\), since 2 runs
through every nonzero residue and all the nodes at
fixed depth tend to infinity.

For each listed prime, 2 has order \(q-1\) and
\(v_q(2^{q-1}-1)=1\). Write \(m=(q-1)/2\). The
listed period is the order of 2 modulo \(m\).

| \(q\) | 11 | 19 | 67 | 179 | 467 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Period modulo \(m\) | 4 | 6 | 10 | 11 | 29 |

If the period divides \(s\), then \(a=2^s\equiv1\pmod m\).
Since \(a\) is even and \(m\) odd, \(a\equiv m+1\pmod{2m}\),
and \(2^a\equiv-2\pmod q\). As \(PQ=2^a+1\) and \(Q\equiv1\),
the prime \(q\) divides \(P+1\) and is an immediate simple
child of \(P\). The union of the five index progressions
has natural density \(8500/19140\), about 44.4%.
The prime \(q\) consumes at least one of the two
terminals below \(P\). If it is the only child,
\(P+1=2cq\) with \(c\mid D\), bounding \(P\). Otherwise
there is a single other child, with an entirely unary
subtree. Follow that path from \(P\), treating \(q\)
as part of the odd multiplier in the first edge.
The [charged-root transport](#unary-paths-from-a-fermat-seed)
applies with denominator support \(\{3,q\}\), since
all five auxiliary primes satisfy the required order valuation
and no node on that path equals either of these bases.
The denominator after the first edge is divisible by
\(3q\), so the argument bounds \(P\), again impossible.

### Two early forks at four terminals

Fix \(D=3^u\) and consider growing \(a=2^s\) with
\(12\mid s\). With at most four binary terminals,
a surviving binary forest has exactly two roots and
two terminals in each component. Both first forks
are within a bounded distance of their roots.

With only one root, peeling would produce an odd
index \(t=2^s-1\) divisible by \(4095=2^{12}-1\).
For every divisor \(c\mid4095\) the layer with index
\(t/c\) has a primitive prime of order \(2t/c\),
whose size grows beyond the fixed transfer support.
These are distinct simple seed roots and require
more than four terminals. The same complementary
index argument gives at least \(\tau(M)\) terminals
in any unbounded fixed-transfer family with a
fixed odd divisor \(M\) of its exponent, even if
its dyadic part varies.

Four roots would all be unary, including a root of
residue 2 modulo 3, which is impossible by charged
transport. With three roots there can only be one
charged root, since each root of residue 2 modulo 3
needs a fork and contributes two leaves. The other
two components are unary, so their roots are 1
modulo 11 by the cost-one argument. Hence 11 is a
simple child at the charged root. With only two
terminals in that component, a fixed child forces
a bound by the same transport argument as above.

With two roots and a one-plus-three split, the
charged root has three terminals and the unary
root forces both 11 and 19 as its immediate children.
Together these consume at least two terminals.
If there is another child, its subtree is unary,
and regarding \(11\cdot19\) as part of the first odd
multiplier gives the charged transport contradiction.
If there is no other child, the seed root is bounded
by the fixed transfer and the two fixed children.

Thus the only possible split is two plus two. On
the charged side, bounded pure runs and bounded
charges force a fork at bounded depth. On the
other side, if the first ten edges were unary,
their cost-one recurrence would force its root
to be 1 modulo 11. That would again force a fixed
11 child on the two-terminal charged side and
bound its root. The remaining two-fork case is
open.

### Congruences at the two early forks

In the two-fork case let \(P\) be the charged seed
root and \(Q\) the uncharged one. Let \(j\) count
unary edges above the fork on the \(Q\) side. They
are all cost-one and uncharged, so its node at
depth \(i\) is \(1+(Q-1)2^{-i}\) modulo 11.
Every node on either bounded trunk avoids 0 and
\(-1\) modulo 11. The first would be composite
for large \(a\); the second forces a fixed simple
child 11, which bounds the seed root by the same
marked-path transport used above. Also \(PQ\equiv-1\)
modulo 11, so \(Q\ne1\) modulo 11, as that would
force \(P\equiv-1\). For \(0\le i\le j\) the trunk
excludes \(Q-1\equiv-2^i,-2^{i+1}\pmod{11}\).
As 2 has order 10 modulo 11 this gives \(j\le7\).

Put \(b=j+1\), and let \(X,Y\) be the children at
that fork. The fork itself has dyadic cost 1
and no charge, since its node is 1 modulo 3 and
1 modulo a large power of 2. Therefore
\[
 Q=1+2^b(XY-1),\qquad
 XY\equiv1\pmod {2^{s+1-b}},\qquad XY\equiv1\pmod3.
\]
If both children are 2 modulo 3 they each spend
at least one factor of 3. If both are 1 modulo 3,
then they share the same valuation of \(X-1,Y-1\)
at 2, and it is at most 9. Indeed, if both were 1
modulo \(2^{10}\), each of the first nine nodes on
each arm would have cost 1 and no charge. Such an
edge's parent cannot be 0 modulo 11, since 11 itself
has cost 2. It also cannot be \(-1\) modulo 11, since
its only child would have to be 11, giving parent
21. The nine nodes exclude all ten nonzero residues
of \(X-1\), and likewise of \(Y-1\). This would give
\(X\equiv Y\equiv1\pmod{11}\) and then \(Q\equiv1\),
a contradiction. The equality of valuations follows
from \(XY\equiv1\bmod 2^{s+1-b}\) for sufficiently
large \(s\).

At the charged fork, call the children \(U,V\).
Let \(A,H\) be the total dyadic cost and the total
3-adic return through that fork, including its
successor factor. The bounded trunk gives
\(P=2^A3^HUV-C\) with \(C\) bounded and \(H\ge1\).
Since \(P\equiv1\pmod{2^{s+1}}\), the quotient
\(R=(C+1)/2^A\) is an odd integer for sufficiently
large \(s\). Also \(3\nmid R\), because \(P\equiv2\)
modulo 3. In particular
\[
 P=1+2^A(3^HUV-R),\qquad UV\equiv R3^{-H}\pmod {2^{s+1-A}}.
\]
The same formula fixes \(P\) modulo \(3^H\), hence
fixes \(XY\) modulo \(3^H\) via \(PQ=2^a+1\) and
the formula for \(Q\). These congruences constrain
both forks but do not exclude every case.

### A uniform abundance cap for powers of 3

With up to three binary terminals and transfer \(3^u\)
for \(u\ge1\), the binary forest abundance is below
\(3673/2000\), uniformly in the return budget. The
[bounded-terminal verifier](erdos1052-bounded-terminal-transfer.py)
reuses the fork search with target \(3673/2000\) and allows
every power of 3 as the charge, with 3 excluded as a
simple vertex. For each horizon only
finitely many charges can yield a successor in range.
In this mode a prefix at or above the target would
make the check fail. The search exhausts all states.

```sh
python3 erdos1052-bounded-terminal-transfer.py --uniform-three-power
```

In particular, for \(D=3^u\) and
\(T=D/2^{\lfloor\log_2D\rfloor}>3673/2000\), every
solution in this class satisfies
\[
 2^a<\frac{3673/2000}{T-3673/2000}.
\]
By equidistribution of the fractional parts of
\(u\log_2 3\), these mantissas occur for a proportion
\(1-\log_2(3673/2000)\), about 12.3%, of transfer exponents
in the natural-density limit.

### Uniform gaps with two terminals

The same interval verifier excludes the following
half-open intervals with at most two terminals and
arbitrary return supported on 3, with 3 excluded as
a simple vertex:
\[
 [1.591,1.596),\ [1.609,1.612),\ [1.627,1.634),\
 [1.635,1.636),\ [1.639,2).
\]
If \(M(u)\) is interior to one of these intervals, its
lower endpoint \(L\) gives \(2^a<L/(M(u)-L)\), since
\(M(u)/(1+2^{-a})\) must be below \(L\). These ranges
cover about 30.1 percent of the transfer exponents in
the natural-density limit, independently of any
finite cutoff on \(u\).

```sh
python3 erdos1052-bounded-terminal-transfer.py --uniform-two-terminal-gaps
```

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
