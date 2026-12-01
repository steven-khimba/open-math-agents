# Terminal prime bounds for Erdős 1052

A terminal simple odd prime of a unitary perfect number is an odd prime
with exponent one whose successor has no simple odd prime divisor.
Use the [prime-factor forest](erdos1052-one-terminal-chain.md#from-the-balance-to-a-single-chain),
where an edge points from a supplier to a simple odd divisor of its
successor. Each vertex has at most one parent and the prime decreases
along each edge. If there is only one terminal vertex then the graph is
a single chain. More generally, assigning each vertex to one of its
descendant terminals partitions the simple-prime factors into subsets
of ascending chains.

A chain starting at $q$ contributes at most $(q+1)/(q-1)$ to abundance.
This follows by telescoping along the lower bound $q_j\ge2^j(q-1)+1$.
If the first parent is at least $p$, the upper bound sharpens to
$(1+1/q)(p+1)/(p-1)$. The same reasoning applies to any prescribed finite
prefix.

## Classification with at most one terminal

For every finite set of odd primes, the product of $1+1/p^2$ is less
than $61/50$. An elementary rational certificate uses the product over
the odd primes through 100 and bounds the tail over every odd integer
$n\ge101$. The tail's sum of $1/n^2$ is at most

$$
\sum_{n=101,103,\ldots}\frac1{n(n-2)}=\frac1{198}.
$$

For a finite set of nonnegative $x_i$ with sum less than one,
$\prod_i(1+x_i)\le1/(1-\sum_i x_i)$, by expanding the lower bound
$\prod_i(1-x_i)\ge1-\sum_i x_i$. Thus the tail product is at most
$198/197$. Multiplying the finite head by that factor gives a rational
number less than $61/50$. This bounds the abundance of all repeated odd
prime powers. If one or more specified primes are simple, the bound
can be divided by $1+1/p^2$ for each such prime, since none can be in the
repeated component.

If the exponent of 2 is $a\ge4$, the odd abundance is at least $32/17$.
No simple primes would give abundance less than $61/50$. With a single
terminal simple prime $q\ge5$, the chain gives at most $3/2$, and the
product is below $183/100<32/17$.

The remaining terminal candidate is 3. If its parent is absent or
differs from 5, an existing parent is at least 11. The simple-prime
chain then gives at most $(4/3)(12/10)=8/5$. The repeated part excludes
3, so the odd abundance is less than $(8/5)(61/50)(9/10)=1098/625$,
again below $32/17$.

If the parent is 5, its parent, when present, is at least 19 because
the first possibility 9 is composite. The chain contributes at most
$(4/3)(6/5)(20/18)=16/9$. The repeated part excludes both 3 and 5, and
the odd abundance is less than $(16/9)(61/50)(9/10)(25/26)=122/65$,
which is strictly below $32/17$.

Therefore every unitary perfect number of exponent $a\ge4$ has at
least two terminal simple odd primes. The known classification at
$a\le3$ leaves precisely 6, 60 and 90, each of which has one terminal.
[Lean classification for the small exponents](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/Erdos1052.erdos_1052.R8.H1.lean)

## A finite list when there are two terminals

For a solution with $a\ge4$ and terminal primes $q<r$, define
$H(x)=x^2(x+1)/[(x^2+1)(x-1)]$. Apply the chain bound to both
terminals and exclude both primes from the repeated component.
This gives an upper bound $(61/50)H(q)H(r)$ for odd abundance.
The function $H$ decreases for $x>1$, since its logarithmic derivative
is $2/[x(x^2+1)]-2/(x^2-1)<0$.

If $q\ge5$, the upper bound at $q=5$ and $r=1000$ is below $32/17$.
Checking primes below 1000 by the exact rational bound, and excluding
$r+1$ divisible by the other terminal $q$, leaves only

$$
(5,7),\ (5,11),\ (5,13),\ (5,17),\ (5,23),\ (7,11).
$$

If $q=3$, use the beginning of its chain to bound just that chain.
A parent of 3 other than 5 is either 11 or at least 23, since 17
would supply too many factors of 3. If the chain starts with 3 and
5, a parent of 5 other than 19 is at least 79. The smaller candidates
are composite or would supply 3 again. Write $T$ for the known
simple primes on this chain, and $J$ for its abundance ceiling.
The total odd abundance is less than

$$
\frac{61}{50}\frac{J H(r)}{\prod_{p\in T}(1+1/p^2)}.
$$

For each row below the upper bound at $r=1000$ is below $32/17$.
Testing the smaller primes $r$, with $r\notin T$ and no $p\in T$
dividing $r+1$, gives the remaining possibilities.

| Start of the chain from 3 | $T$ | $J$ | Possible second terminal $r$ |
| --- | --- | --- | --- |
| No parent of 3 | $3$ | $4/3$ | 7 |
| Parent 11 | $3,11$ | $8/5$ | 7, 13, 19 |
| Parent at least 23 | $3$ | $(4/3)(12/11)$ | 7 |
| Parent 5 with no further parent | $3,5$ | $8/5$ | 7, 13 |
| Parents 5, then 19 | $3,5,19$ | $16/9$ | 7, 13, 31, 43, 61, 67, 73, 97, 103, 127, 157, 163, 181, 193, 211, 223, 241, 271, 277, 283, 307, 313, 331, 337 |
| Parent 5, then a prime at least 79 | $3,5$ | $(8/5)(40/39)$ | 7, 13 |

In particular both terminal primes are at most 337 in any two-terminal
solution with $a\ge4$. This controls their starting primes, while the
lengths of their ancestor chains can still vary.

At $a\ge10$, the minimum odd abundance increases to $2048/1025$.
The same comparisons leave only terminal pairs
$(3,7),(3,13),(5,7),(5,11),(5,13)$, and a terminal 3 must have a
simple parent.

The last three pairs can be excluded by improving the path bound for
the second terminal. A chain from 5 contributes at most $4/3$.
From 7 the first parent is either 13 or at least 41, because 27 is
composite. After 13, the first three parent candidates 25, 51 and 77
are composite, so a further parent is at least 103. The resulting
bound for the chain from 7 is the larger of
$(8/7)(42/40)$ and $(8/7)(14/13)(104/102)$.
From 11 the first parent is at least 43, giving
$(12/11)(44/42)$. From 13 it is at least 103, giving
$(14/13)(104/102)$.

Combining these bounds with $4/3$ and the repeated-component bound,
with both terminals removed from that bound, gives ceilings
$95648/49725$, $484/273$ and $22204/13005$, respectively.
All three fall below $2048/1025$. Thus with two terminals and
$a\ge10$ the only pairs are $(3,7)$ and $(3,13)$, with a simple parent
for 3. The exponent $a$ is even: for odd $a$ the binary seed supplies
3, which prevents any simple parent from supplying it again.
In the $(3,13)$ case, 7 is repeated since $7\mid13+1$ and 13 is terminal.

### Excluding the pair $(3,13)$

Use the tighter global ceiling $M=3801/3125$ for the product of
$1+1/p^2$ over odd primes. The exact product over primes through 1000
times $1998/1997$ is below $M$. The tail estimate is the same
telescoping comparison used above, starting at 1001.

For a simple prime use the corrected factor
$F(p)=(1+1/p)/(1+1/p^2)=p(p+1)/(p^2+1)$. The odd abundance is at most
$M$ times the product of these factors. A path starting at $p$ has
corrected product at most $H(p)=F(p)p/(p-1)$ by the chain bound,
retaining the correction at $p$ and dropping those higher up the path.
Every simple prime belongs to at least one path to a terminal. If two
paths share vertices, multiplying their separate bounds is still an
upper bound because $F(p)>1$.

The path from 3 has corrected product at most
$C_3=F(3)F(5)F(19)F(37)F(73)H(1021)$. With a known prefix ending in
$p$, successive parent candidates have the form $2kp-1$ for $k\ge1$.
The lines in the table give the first deviation from the prefix used
in $C_3$. An absent parent gives a smaller product than the same
row's bound. The final line checks all candidates through 1021.

| Known prefix from 3 | Lower bound for a deviating parent | Corrected upper bound |
| --- | --- | --- |
| $3$ | $11$ | $F(3)H(11)$ |
| $3,5$ | $29$ | $F(3)F(5)H(29)$ |
| $3,5,19$ | $75$ | $F(3)F(5)F(19)H(75)$ |
| $3,5,19,37$ | $147$ | $F(3)F(5)F(19)F(37)H(147)$ |
| $3,5,19,37,73$ | $1021$ for any parent | $C_3$ |

For 13 the first prime candidate is 103 and the next is 181. After
103 the first prime candidate is 617. This bounds the corrected path
product by the larger of $F(13)H(181)$ and
$C_{13}=F(13)F(103)H(617)$, which is $C_{13}$. The exact rational
comparisons give $MC_3C_{13}<2048/1025$.

Thus whenever $a\ge10$ and there are exactly two terminal simple odd
primes, they must be 3 and 7, $a$ must be even, and 3 must have a
simple parent.

### A repeated odd prime at most 250

Suppose $a\ge14$ and all repeated odd primes exceed 250. Inspect the
simple forest at primes up to $X=100000$. Keep a vertex if its successor
and the successors of all its simple descendants are free of repeated
odd prime divisors. Call these the visible primes. A visible prime has
a successor whose odd part is the product of its distinct simple
children, each occurring once by the exact valuation identity.

The graph on the visible primes contains both terminals and all
descendants of every visible vertex. Since every vertex has at most
one upward supplier, the two paths either remain disjoint below $X$
or meet at one vertex and share the rest of their path. A unary
parent of $p$ is of the form $2^k p-1$. A common parent of the tips
$p,q$ is of the form $2^k pq-1$. The certificate recursively lists
the unary prefixes rooted at 3 and 7 and pairs those with disjoint
vertex sets. It also lists every possible common parent of the two
tip primes and every visible unary continuation above that parent.
For a given number, take the entry containing every visible vertex,
so the next prime above any tip in that entry is the first omitted
one. Shorter enumerated prefixes only add extra comparisons.

Write $A$ for the exact product of the visible abundance factors.
There are at most two tails if the paths have yet to join, and at
most one otherwise. Let $p$ be the last visible prime on a path and
$q$ its next prime. If $q\le X$, its own successor or that of a
descendant contains a repeated prime $r\ge251$. In the first case
$q+1\ge2pr$. In the second case the offending descendant lies in a
different child subtree, since $p$ and its descendants are visible.
The other child is at least as large as the offending descendant,
which is greater than $r$ since its even successor is divisible by
$r$. Then $q+1$ is at least twice the product of $p$ and that other
child. Either way, $q\ge 2\cdot251 p-1$. Therefore each tail contributes
at most $(y+1)/(y-1)$ for $y=\min(X+1,2\cdot251p-1)$ by geometric
growth. If unjoined tails later meet, counting their common factors
twice preserves the upper bound.

The repeated component contributes less than $100063/100000$, checked
by the exact product over odd primes in $(250,30000]$ times $59998/59997$.
The latter factor follows by telescoping over odd integers starting
at 30001. The upper bound for the odd abundance is $A$ times the
corrected tail ceilings for the tips and this repeated-component ceiling.

The [exact Python certificate](erdos1052-two-terminal-cutoff.py)
checks 540 unjoined shapes and 145 joined shapes. For every shape,
the upper bound is below $32768/16385$ or its lower bound exceeds 2.
The largest upper bound below $32768/16385$ is less than $1.99986$.
The smallest lower bound above 2 is $1024/511$. The true odd abundance
lies in $[32768/16385,2)$ when $a\ge14$, a contradiction.

For $a=10$, the factor $2^{10}+1=5^2\cdot41$ forces 5 to be repeated.
For $a=12$, the seed contains 17, and 17 must be repeated since
$17+1$ is divisible by $3^2$ but 3 is simple. The odd exponents are
already excluded. It follows that every
unitary perfect number with $a\ge10$ and exactly two terminal simple
odd primes has a repeated odd prime at most 250.

### A second repeated odd prime at most 1500

Suppose $a\ge14$ and there is only one repeated prime at most 1500.
By the preceding result it is a prime $r\le250$. Inspect the forest
through $X=100000$ again, now declaring a vertex visible if neither
its successor nor the successor of any simple descendant has a
repeated prime divisor greater than 1500. Thus $r$ may occur in the
odd part of any visible successor. Visible unary parents now have
the form $2^j r^k p-1$ for $j\ge1$, $k\ge0$, and a visible join has
the form $2^j r^k pq-1$. The same first-omitted-parent argument gives
the lower bound $y=\min(X+1,3002p-1)$ above a visible tip $p$, and
$(y+1)/(y-1)$ is the associated abundance ceiling. A later join may
only make the product of separate tail ceilings larger than needed.

All repeated primes other than $r$ together contribute less than
$250021/250000$. The certificate checks this by multiplying the
exact factors $1+1/p^2$ for primes in $(1500,100000]$ and using the
same telescoping tail bound $199998/199997$ above that interval.
For each visible shape, let $A$ be its visible simple abundance and
$U$ be the product of $A$, the geometric simple tail ceilings and
the bound on the large repeated component. Set $L=32768/16385$.
The exact enumeration verifies $U<L$ for every shape with $A<2$.
For such a shape, writing $x=r^{e_r}$, the abundance identity requires

$$
A(1+1/x)<2,\qquad x\le U/(L-U).
$$

These tests leave 41 pairs of a shape and a repeated power. Every
odd prime $p\le1500$ dividing $x+1$ must be simple, since it cannot
be $r$. It is necessarily visible because its successor and all
descendant successors are too small to contain a repeated prime
greater than 1500. It must occur to exponent one in $x+1$, and must
be a tip of the visible forest, since its unique supplier is $x$.
All 41 pairs fail at least one of these two tests. The
[exact Python certificate](erdos1052-two-small-repeats.py) checks
the prime enumeration, interval comparisons and root conditions.

For $a=10$, 5 is repeated. If 41 is repeated there are two small
repeated primes. If 41 is simple, the seed supplies it and its
successor supplies terminals 3 and 7. Hence the displayed three
primes exhaust the simple forest. The odd abundance is then less
than $(4/3)(8/7)(42/41)(61/50)<2048/1025$, a contradiction.
For $a=12$, 17 is repeated and $241\mid 2^{12}+1$. Either 241 is
repeated or it is simple and its successor $242=2\cdot11^2$ forces
11 to be repeated. These cases complete the claim for $a\ge10$.

## Six terminals for the 3 to the eleventh branch

Suppose $3^{11}$ is the entire repeated odd component and
$a\equiv8\pmod{16}$. Then $257\mid 2^a+1$ and
$3^{11}+1=4\cdot67\cdot661$. The three roots force these chains, with
the arrows here excluding factors of 3:

- $257\to43\to11$.
- $67\to17$.
- $661\to331\to83\to7$.

Let $F=\{7,11,17,43,67,83,257,331,661\}$. All the simple primes in $F$
already have their unique source, and their successors have no odd
simple factors outside $F$. Consequently the graph on the remaining
simple primes is disjoint from these chains. Its terminals have
successors of the form $2^s3^e$. The product of the core abundance and
the fixed simple abundances is $262144/187353$.

The fixed contribution to the valuation of 2 on the product side of
the balance is 18, including the contribution from $3^{11}+1$. This
forces $a+1\ge18$ and hence $a\ge24$. The remaining simple primes
supply six factors of 3 counted with multiplicity. Their abundance is
at least

$$
\frac{187353}{131072}\frac{2^{24}}{2^{24}+1},
$$

which is greater than $729/512$.

The first possible extra terminals are 5, 23 and 31. A chain assigned
to 5 has contribution at most $(6/5)(20/18)=4/3$, since 9 is composite
and the first possible parent is 19. A chain assigned to 23 has
contribution at most $(24/23)(138/136)=18/17$, since 45 and 91 are
composite. A terminal at least 31 contributes at most $16/15$. Without
5, two chains give at most $(24/22)(32/30)$. With 5 and a terminal at
least 31, the bound is $(4/3)(16/15)$. With 5 and 23 the bound is
$(4/3)(18/17)$. Each is below $729/512$. Thus the remaining graph must
have at least three terminals, and the full graph at least six.

### The case of exactly six terminals

The [exact cutoff certificate](erdos1052-three-v11-terminal-bound.py)
verifies that if there are exactly three terminals outside $F$, they
are $5,23,31$. It also forces the additional simple primes 19 and 37,
so the chain $37\to19\to5$ occurs. The contributions from
$5,19,37,23,31$ sum to 12 powers of 2, giving $a+1\ge30$ and hence
$a\ge40$ in this case. After the contributions from terminals 5 and
23, four factors of 3 must still come from nonterminal vertices
outside $F$.

To reproduce the certificate, run
`python3 erdos1052-three-v11-terminal-bound.py --limit 1000`.
It uses exact rational comparisons. The path calculation enumerates
eligible prime parents through 1000, then bounds any ancestor chain
above that cutoff by the elementary chain ceiling. It tests triples
of distinct candidate terminals, with an extra allowance for unseen
large terminals and a conservative budget using the terminal
contributions to the valuation of 3. The final cutoff computation
charges the full descendant subtrees and combines only disjoint
terminal sets. Excluding either 19 or 37 gives an abundance ceiling
below the required minimum.

Controlling six or more terminals across the full branch still
requires restrictions that connect the actual binary seed to the
remaining prime trees.

### Inherited seed restrictions without a terminal-count bound

Write $a=8m$ with $m$ odd. For each odd divisor $d$ of $m$, the seed
contains $2^{8d}+1$. A single certified prime factor of that partial
seed can therefore exclude every such $m$. The
[seed certificate](erdos1052-three-v11-seed.py) applies this test
through forced closure and along particular successor paths. For
example, $97\mid2^{24}+1$ forces a second valuation at simple 7, and
the displayed prime chain for $d=13$ supplies 11 again. The chain's
primality claims are checked by Lucas certificates. Some larger seed
factors were located in the [Cunningham tables, base 2 plus, $n=4k$](https://homes.cerias.purdue.edu/~ssw/cun/pmain1126.txt).
The certificate checks their primality and seed divisibility directly.

For $d=17$ and $d=53$, the initial closures remain viable. Each
closure enforces additional simple primes and spends part of the
remaining 3-adic budget. The adaptive abundance search with that
closure and $a\ge8d$ excludes these branches in 67 and 51,180 states,
respectively.

In total, $m$ has none of the divisors

$$
\begin{gathered}
3,5,7,11,13,17,19,23,25,29,31,37,41,43,47,53,59,61,67,71,\
73,79,83,89,97,101,103,107,109,113,115,127,131,137,139,149,\
151,157,163,167,173,179,181,191,193,197,211,223,227,233,239,257.
\end{gathered}
$$

The first prime in the chain for $d=149$ is
$255373980342366346612993$. Two successor steps give the prime
$4911038083507045127173$, whose successor is divisible by $29^2$.
The chain is from [upstream PR #98913](https://github.com/lefttosolve2/open-math-agents/pull/98913).
It only uses the simple-prime valuation at 29, so applies throughout the
sole-$3^{11}$ case when $149\mid m$. The chain in
[upstream PR #98911](https://github.com/lefttosolve2/open-math-agents/pull/98911)
similarly applies whenever $197\mid m$, since the final successor
$199+1$ contains $5^2$. If $257\mid m$, the seed would contain
$257^2$, as $2^{8\cdot257}\equiv-1\pmod{257^2}$. The fixed
closure rules out $m=1$ by its 2-adic cost. The least remaining odd
$m$ is 199, so $a\ge1592$ independently of the number of simple
terminals.

### Further seed restrictions when 19 is present

Whenever 19 occurs, its successor supplies the full valuation at 5.
The seed certificate gives seven additional forbidden divisors of $m$,
namely $229,317,359,373,457,587,991$. Each forces a seed prime with a
successor path to another supplier of 5. For example,
$11489\mid 2^{8\cdot359}+1$ and $5\mid11490$, so $359\mid m$ would
supply 5 twice.

There is also a constraint on each component rooted at a prime $q$ of
$2^a+1$ other than 257. Let $W$ and $J$ be the sums of the valuations
at 2 and 3 of the successors in this component. All simple primes
apart from $q$ cancel in the component product, giving

$$
q\prod_{p\text{ in the component}}\frac{p+1}{p}=2^W3^J.
$$

In particular, $q<2^{W+2J}$. The multiplicative order of 2 modulo
$q$ is $16d$ for some $d\mid m$. Since $q\equiv1\pmod{16}$, the
quadratic character of 2 is positive, so the order divides $(q-1)/2$
and $q\equiv1\pmod{32}$. In the finite check for $W+2J\le s$,
let $u$ be the odd part of $q-1$ with all forbidden prime factors of
$m$ removed. Then $d\mid u$, so $2^{8u}\equiv-1\pmod q$. Taking
$s=15$ leaves only $q=11489$ with $W+2J=15$. When 19 is present
that root is excluded by the double supply of 5. Taking $s=16$
with 19 present leaves only $q=27617$ with $W+2J=16$. These checks
are necessary conditions on individual components.

If $R$ is the number of seed primes other than 257, the available
sums of the two valuations are $a+1-18$ and 6. Therefore
$a\ge5+15R$, or $a\ge5+16R$ when 19 is present. In particular,
$R\ge\tau(m)-1$ by the primitive seed divisor bound below.

### All additional seed primes exceed $10^9$

The [small-seed certificate](erdos1052-three-v11-small-seed-roots.py)
starts from the independently checked divisors above. It considers
each prime $q\le10^9$ with $q\equiv1\pmod{32}$ other than 257.
The sieve marks the index class $k\equiv-32^{-1}\pmod p$ for
every odd prime $p\le\sqrt{10^9}$, leaving $32k+1=p$ unmarked
at that step. Every composite in the progression has one of
these prime divisors.

Let $u$ be the odd part of $q-1$. To divide $2^{8m}+1$, the prime
has to pass $2^{8u}\equiv-1\pmod q$. Successively remove prime
factors from $u$ while preserving this congruence. The result is
the odd factor $d$ of $\operatorname{ord}_q(2)=16d$. Any odd
multiple of $d$ then forces the same $q$ into the seed.

If $d$ is a multiple of a forbidden divisor, the congruence class
is already impossible. Otherwise follow the complete successor
closure of the core and seeds 257 and $q$. If it violates a simple
prime valuation or uses too many copies of 3, exclude $d$ directly.
For every other closure, apply the exact adaptive abundance
search with $a\ge128$. Its targets and horizon are as in the
sole-core certificate. Every closure is excluded. For example, this
rules out $739\mid m$ via 47297 in 143 states and $863\mid m$
via 27617 in 18,694 states. The check for $4521971\mid m$,
via 144703073, takes 107,077 states. These exclusions hold
independently of which small primes occur in the residual set.
The earlier restrictions conditional on 19 now hold throughout
this sole-core branch.

The scan excludes 147,424 new divisors of $m$ directly and 536
more by adaptive abundance, with 157,128 adaptive states in total.
Combining the exclusion of $229\mid m$ with the earlier list and
one further seed witness gives $a\ge1928$. In the extra check,
$199\mid m$ forces the prime $1835550529$, whose successor would
supply 11 again. That witness was found in
[FactorDB's entry for the exponent 1592](https://factordb.com/index.php?id=1100000000001260193)
and is verified by trial division and modular exponentiation.
The least odd $m>1$ allowed by these particular exclusions is 241.

In particular, every prime factor of $(2^a+1)/257$ exceeds $10^9$.
For each corresponding tree the relation $q<2^{W+2J}$ then gives
$W+2J\ge30$. If there are $R$ additional seed roots, summing the
available valuations sharpens the earlier estimate to
$a\ge5+30R$.

### Stripped minimum 31 forces 37

In [upstream PR #98647](https://github.com/lefttosolve2/open-math-agents/pull/98647),
the stripped residual set $Q$ satisfies

$$
(2^a+1)2^{21}\prod_{q\in Q}(q+1)
=2^{a+1}(3^5\cdot19\cdot257)\prod_{q\in Q}q,
\qquad a\ge128,\quad a\equiv8\pmod{16}.
$$

The excluded primes are those stated in the upstream reduction.
If $\min Q=31$, remove 31 and its successor 32. The remaining
abundance must lie between $U\,2^{128}/(2^{128}+1)$ and $U$, with
the upper endpoint strict, where $U=2\cdot1186569\cdot31/(2^{21}\cdot32)$.
The seed consumes the factor 257 on the right. The available odd
factors for the remaining successors are five copies of 3, one of
19, one of 31, and one per new simple prime. The search begins with
available primes $(19,31)$ and no further primes seen.

If the current product is $A$ and the largest prime seen is $x$,
any next prime at or below $\lfloor A/(U-A)\rfloor$ would reach or
exceed $U$. Put $c=\max(x,\lfloor A/(U-A)\rfloor)$. At a horizon
$h\ge c$, if every further prime exceeds $h$, the remaining log
abundance is bounded by $2(r+b)/h$ plus the Mersenne terminal tail.
Here $r$ is the number of available simple primes and $b$ is the
remaining number of copies of 3. Indeed, each chain can start by
consuming an available prime or a copy of 3, or at a Mersenne prime.
The first two kinds start above $h$ and each contributes at most
$2/h$. The Mersenne tail uses the same exact upper bound as the
[$5^4$ certificate](erdos1052-fifth-core.py).

Once that tail bound is below $1-A/L$, where
$L=U\,2^{128}/(2^{128}+1)$, every possible completion must have a
next prime in $(c,h]$. This follows from $\log(L/A)\ge1-A/L$. The
[exact certificate](erdos1052-stripped-minimum31.py) enumerates
those successors, spends each available odd factor at most once,
and excludes 37 from the search. The stack is exhausted in 1,299
states, with maximum horizon 3,004. Thus 37 must be the second
prime in $Q$ whenever the first is 31.

Now remove 37 as well. Its successor $38=2\cdot19$ spends the
available 19 and leaves the available primes $(31,37)$ with
the same five copies of 3. The certificate repeats the search
with 47, 53 and 61 all excluded. It exhausts 130 states, with
maximum horizon 1,532. At least one of these three primes must
occur. Among the other candidates below 61, the upstream
hypotheses exclude 43, and the successors of 41 and 59 use
the unavailable primes 7 and 5. Thus the first three primes
of $Q$ are one of $(31,37,47)$, $(31,37,53)$ or $(31,37,61)$.
### A sharper tail bound for the two stripped minima

Fix a horizon $h$ and consider only completions with all their
unseen primes above $h$. Choose a single smaller unseen child for
each unseen prime with such a child. A simple prime has at most
one parent, so this gives disjoint paths. A path starts at a prime
$p$ whose successor has no unseen odd prime factor other than 3.
If its successor has no available simple child and uses no copy
of 3, it starts at a Mersenne prime. Charge these paths to the
Mersenne tail as before.

Otherwise, count one unit for each available simple child of $p$
and one unit for each copy of 3 in $p+1$. Across all path starts,
each available simple prime is charged at most once and the sum
of charges to 3 is at most the remaining number of copies.
For a path starting at $p>4h$, each of its units can be priced at
$2/(4h)$, which alone covers the path's log abundance.
For $h<p\le4h$, enumerate the possible starts from the available
odd factors. Bound the log abundance of each path by $2/(p-1)$,
or improve this by using $1/p$ for the first prime and considering
its possible next parent. The next parent is $2p-1$ or at least
$4p-1$. The former contributes at most its own path bound if it
is a possible prime. The latter contributes at most $2/(4p-2)$.
Repeat the improvement twice.

Divide each enumerated path bound by the number of units it uses.
Price each available simple prime at the maximum of its resulting
per-unit bounds and $2/(4h)$, and do the same with one common price
for a copy of 3. The sum of these prices, counting each available
copy of 3, bounds all charged paths. Add the Mersenne tail to obtain
a bound for the entire unseen set. This argument applies regardless
of which path starts actually occur.

The [exact certificate](erdos1052-stripped-tail.py) uses this
bound to exclude both $(31,37,53)$ and $(31,37,61)$ in 46,318 and
79,005 states. Thus the minimum-31 branch starts $(31,37,47)$.
The certificate also excludes fourth prime 53 in 51,675 states.
If 61 is the fourth prime, at least one of 71 and 73 must occur.
If 61 is absent, both 71 and 73 occur. Indeed, absence of 61
then also means absence of 53, and the two omission tests in the
certificate force 71 and 73. No other eligible prime precedes
these primes. In particular, 59 needs 5 and 67 is forbidden.

After the prefix $(31,37,47,71,73)$, the certificate also forces
127. The available prime factors are 31, 47, 71 and 73, and the
remaining number of copies of 3 is two. A number between 73 and
127 whose successor uses any of those available primes can only
be 93 or 123, both composite. For a successor with no such
factor, the form $2^k3^j$ with $0\le j\le2$ leaves only
$96$ strictly between 74 and 128, and 95 is composite. Thus
127 immediately follows 73 in this case. The minimum-31 branch
has three surviving prefixes.

- $(31,37,47,61,71)$
- $(31,37,47,61,73)$
- $(31,37,47,71,73,127)$

The same certificate excludes minimum 23 with 31 absent in
58,220 states. Since 29 requires the unavailable factor 5
in its successor, the minimum-23 branch starts $(23,31)$.
The two live branches of the upstream H4 now have prefixes
$(23,31)$ and $(31,37,47)$.

## Lower bound from primitive seed divisors

Write $a=2^s m$ with $m$ odd, let $R$ be the set of repeated odd primes,
and let $B$ be the number of distinct odd prime divisors of
$\sigma^*(C)$ outside $R$. Put

$$
R_s=\{r\in R:\operatorname{ord}_r(2)=2^{s+1}d
                       \text{ for some } d\mid m\},
\qquad
\epsilon=\begin{cases}1&s=0,\ 3\mid m,\\0&\text{otherwise}.\end{cases}
$$

The total number $L$ of terminal simple primes satisfies

$$
L\ge B+\tau(m)-\epsilon-|R_s|.
$$

For each $d\mid m$, Bang's theorem supplies a prime of order
$2^{s+1}d$ for 2, with the sole exception where this order is 6.
The order-two case uses 3 directly. Distinct $d$ give distinct primes.
Each divides $2^{2^s d}+1$, hence $2^a+1$ because $m/d$ is odd.
At most $|R_s|$ of them are repeated primes. All the others are
simple seed roots. They are disjoint from the $B$ simple roots
supplied by $\sigma^*(C)$, by the exact valuation-one identity.
Every root has a terminal descendant, and two roots cannot share
one because every vertex has at most one parent. This proves the bound.

For example, if 3 is the sole repeated odd prime, $a$ is even and there
are at most two terminal simple primes, then $a$ is itself a power of
two. Here $R_s$ is empty and $\epsilon=0$. The integer $3^e+1$
has at least one odd prime divisor for $e\ge2$: when $e$ is even it has
valuation one at 2 and exceeds 2, and when $e$ is odd the quotient
$(3^e+1)/4$ is odd and exceeds one. Its odd prime divisors are all
outside the repeated component. Therefore $B\ge1$, forcing
$\tau(m)\le1$.

[Bang's theorem in Motose, Theorem 2](https://citeseerx.ist.psu.edu/document?doi=05248db1a8347c809a611b56d4827000f630856d&repid=rep1&type=pdf).

### Combining the layer count with the dyadic budget

Let \(K\) be the number of disjoint nonempty simple
forests identified by primitive or other factors. Set
\(A=a+1\). Each forest has a distinct terminal, so
\(K\le A\). Let \(U\) be the total number of units of
odd repeated valuation supplied by simple terminals.
If \(M\) of all simple terminals are Mersenne primes
with successor a power of two, their dyadic costs are
distinct prime exponents. The other terminals each
spend at least one dyadic unit and each supply at
least one unit of repeated valuation.

Write \(S(t)\) for the sum of the first \(t\) primes,
with \(S(0)=0\), and let \(\mu(x)\) be the largest
integer \(t\ge0\) with \(S(t)-t\le x\).
Then \(A\ge S(M)+K-M\), so \(M\le\mu(A-K)\).
In particular
\[
 U\ge K-\mu(A-K)
 \ge K-\left\lfloor
        \frac{\sqrt{1+8(A-K)}-1}{2}
        \right\rfloor.
\]
For the second inequality use that the \(i\)-th
prime is at least \(i+1\). The same proof applies
inside a single origin's forest with its own
dyadic cost in place of \(A\).

### Primitive factors of repeated components

Suppose the repeated odd support is nonempty and let
$Q=\max R$. For each $q^{e_q}$ in that support, define

$$
 b_q=\#\{d\mid e_q:e_q/d\text{ is odd and }2d\ge Q\}.
$$

Then $B\ge\sum_{q\in R}b_q$, so the preceding lower bound
on $L$ can use this sum in place of $B$. For each counted
$d$, the [Bang–Zsigmondy theorem](https://doi.org/10.1007/BF01692444)
gives a prime $p$ of order $2d$ for $q$, since $q$ is odd
and $2d\ge4$. Then
$p\mid q^d+1\mid q^{e_q}+1$ and $p\ge2d+1>Q$, so it is
a simple root. Distinct $d$ for a fixed $q$ give distinct
orders. Different repeated components cannot supply the
same simple prime. In particular, if
$2^{v_2(e_q)+1}\ge Q$, the component supplies at least
$\tau(e_q/2^{v_2(e_q)})$ distinct simple roots.

There is a complementary restriction even when $Q$ is
large. From each repeated $q$, choose one prime of order
$2e_q$ for $q$. A chosen factor that is repeated gives
an edge $q\to p$ on the repeated bases. A directed cycle
$q_1\to\cdots\to q_j\to q_1$ satisfies

$$
 \prod_{i=1}^{j}\frac{e_{q_i}}{q_i}<2^{-j},
$$

by multiplying the inequalities $q_{i+1}>2e_{q_i}$.
In particular, following these edges from a vertex with
$e_q\ge q/2$ eventually reaches a simple factor or a
repeated vertex with $e_q<q/2$. This applies to every
vertex with $e_q>q^\beta$ for $\beta\ge1$. Other factors of the
repeated components may still supply edges within that
set, and a repeated exit may receive several chosen
factors up to its available valuation.

For $\beta\ge2$, the contribution from all order-$2e_q$
factors of sources with $e_q>q^\beta$ to a fixed target
$p$ is at most
$$
 \pi(p^{1/\beta})\left(\frac{p}{2\beta}+1\right).
$$
Indeed $2e_q\mid p-1$ gives $e_q<p/2$ and
$q<p^{1/\beta}$. Each source contributes at most
$(e_q\log q+\log 2)/\log p<p/(2\beta)+1$ units.
Thus if $p$ itself has $e_p>p^\beta$, these factors
account for less than a $p^{-1/2}$ fraction of its
required valuation. Its other suppliers must provide
the rest.

## A uniform abundance tail with bounded repeated-prime count

Write $R$ for the repeated prime bases, without bounding their
exponents or the number of terminals. For $0<s<1$ set

$$
S_R(s)=\frac1{2^s-1}\prod_{r\in R}\frac1{1-r^{-s}}.
$$

Each terminal $q$ has $q+1=2^k\prod_{r\in R}r^{h_r}$ with $k\ge1$
and $h_r\ge0$. Summing $(q+1)^{-s}$ over all terms of this form,
including those for which $q$ is composite, gives $S_R(s)$. For
$X\ge2$, the number of terminals at most $X$ is at most
$(X+1)^s S_R(s)$. Each such terminal's path contributes at most
$2/X$ to the logarithm of the simple abundance from primes above $X$.
Each terminal $q>X$ contributes at most $2/(q-1)$ along its full
path. Since $2/(q-1)\le4/(q+1)$, the sum of these contributions is
at most $4(X+1)^{s-1}S_R(s)$. The paths may overlap, which only
increases this estimate because all factors are greater than one.
Together these yield

$$
\log\!\prod_{\substack{p>X\\p\text{ simple}}}(1+1/p)
\le 7 (X+1)^{s-1} S_R(s).
$$

If $|R|\le K$, then $S_R(s)\le (2^s-1)^{-1}(1-3^{-s})^{-K}$,
so the bound is uniform even when the repeated bases vary. The
repeated primes above $X$ contribute at most
$\sum_{n>X}1/n^2$ to the logarithm. In particular the whole odd
abundance has a uniform tail in any family with bounded $|R|$.

An infinite family of distinct such numbers must have a sequence
with $a\to\infty$ by the
[bounded-dyadic-exponent finiteness theorem](https://github.com/lefttosolve2/open-math-agents/pull/41143).
On a diagonal subsequence the exponent of each odd prime is eventually
constant or tends to infinity, and at most $K$ primes have limiting
exponent at least two. The uniform tail bound allows the odd abundance
to pass to the limit, where it equals 2. A prime whose exponent tends
to infinity contributes 1. The limit must have infinitely many simple
primes. Otherwise only finitely many nontrivial factors would remain,
and each $(p^e+1)/p^e$ has positive 2-adic valuation. A product equal
to 2 would require exactly one such factor, and a factor from an odd
prime power is strictly below 2.

The limit therefore gives an infinite simple-prime forest with
total odd abundance exactly 2, including the surviving repeated
prime-power factors. This is a necessary condition for an infinite
family of bounded repeated-prime count. It does not bound that count
for unrestricted families or rule out the limiting forest.

### A forced low forest when all repeated primes are large

Suppose $a\ge14$, all repeated odd primes exceed $X=100000$, and
$P_R=\prod_{r\in R}(1-1/r)^{-1}\le(1+1/X)^{35}$. The latter bound
holds in particular if there are at most 35 repeated bases. There is
no bound on the number of terminals in this argument. For a simple
prime $p\le X$, the odd part of $p+1$
is a squarefree product of simple children. In particular a terminal
at most $X$ must be a Mersenne prime. All children and descendants of
a visible prime are themselves at most $X$.

For each prime $p\le X$, factor $p+1$ and recursively try to construct
the tree below $p$. A terminal has a unique leaf label. A nonterminal
is possible only if each child has a tree and their leaf sets are
disjoint. If two child trees shared a vertex, they would share one of
its terminal descendants, so disjoint leaf sets suffice. This constructs
at most one tree for each root $p$. Its abundance is $2^u/p$, where $u$
is the sum of the 2-adic valuations of the displayed successors.
Taking forests of these trees with disjoint leaf sets enumerates every
possible forest up to $X$, including one whose roots all have suppliers
above $X$ or outside the simple forest.

There are just five possible visible Mersenne terminals, namely
$3,7,31,127,8191$. To cover the simple vertices above $X$, follow
an upward path from each visible root and each terminal above $X$.
These paths cover the tail, possibly with overlap, because every
simple vertex has a descendant terminal. Each visible root costs at
most $2/X$ in the log abundance of its path above $X$. For each unseen
terminal $q>X$, its full path costs at most
$2/(q-1)\le (2+4/X)/(q+1)$, using $q-1\ge X$.

Uncharged unseen terminals have successors $2^k$ for odd $k\ge17$,
since a Mersenne prime's exponent is prime. The sum of $1/(q+1)$ over
these is at most $4/(3\cdot 131072)$. For charged unseen terminals,
sum over all even successors $2^k d$ with $d>1$ supported on the
repeated bases. The sum over $k\ge1$ is 1, and the sum over odd parts
is $P_R-1\le(1+1/X)^{35}-1$. Since $r\ge X+1$, the repeated log
abundance is bounded by $\sum_{r\in R}1/r^2\le (X+1)^{-1}\log P_R
\le35/[X(X+1)]$. Let $C$ be the sum of the resulting log bounds. For
visible abundance $A$, the necessary interval is
$L(1-C)\le A<2$, where $L$ is the minimum total odd abundance and
$e^{-C}\ge1-C$.

With $L=32768/16385$, the [exact certificate](erdos1052-large-repeat-pure-forest.py)
leaves 38 initial forests. Every one has simple 3, 5 and 7, and a
visible prime supplying 5. Prime 5 itself supplies 3. Thus the seed
$2^a+1$ supplies neither 3 nor 5, so $4\mid a$. The primes
$17,257,65537,641$ all have successors divisible by 3 and cannot be
simple because 5 already supplies 3. None can be repeated since they
are below $X$. Their orders of 2 are $8,16,32,64$, respectively, so
their absence from the seed rules out $a\equiv4,8,16,32$ modulo
$8,16,32,64$, respectively. This forces $64\mid a$.

The charged tail now admits a sharper bound. A charged terminal
$q>X$ has $q+1=2^kd$ coprime to 3 because 3 is simple, and
$q\not\equiv 0\pmod 3$ because $q$ is prime. Thus
$2^kd\equiv2\pmod 3$, which admits only one parity of $k$ for each
odd part $d$. Accordingly the sum over $k\ge1$ is at most $2/3$.
Use this and $L=2^{65}/(2^{64}+1)$ in the second pass. The resulting
33 forests all contain simple primes $3,5,7,19,31,223$. Their visible
terminals are $3,7,31$, with 8191 optional. The only visible prime
congruent to 1 modulo 128 in any survivor is 37633, for which
$2^{(37633-1)/4}\equiv1\pmod{37633}$ and $v_2(37633-1)=8$.
Any divisor of the seed has multiplicative order of 2 with 2-adic
valuation $v_2(a)+1\ge7$, making 37633 ineligible. Hence every prime
factor of the seed exceeds $100000$.

The possible visible roots in those 33 forests are
$19,31,223,607,991,1783,3967,7927,7933,8191,16381,19423,37633,37657,63463,63487$.
Every odd prime at most $X$ dividing a repeated component's successor
must be one of these roots, since it is simple and its unique supplier
is outside the simple forest.

If $a\equiv64\pmod{128}$, the seed includes both prime factors of
$2^{64}+1=274177\cdot67280421310721$. The second prime must be repeated
because its successor would resupply 3 if it were simple. The first
prime is either repeated or simple and supplies 137089, which cannot
be simple because its successor would resupply 5. Thus this branch
forces repeated bases $67280421310721$ and at least one of
$137089,274177$. The certificate uses forbidden small roots to exclude
2-adic exponent valuations $0,1,2,4,6$ at $67280421310721$. In the
case of exactly two repeated bases, it also forces the other exponent
to be divisible by 8. For 137089 the low valuations $0,1,2$ are ruled
out by forbidden roots. For 274177 the valuations $1,2$ are ruled out
in the same way, while an odd exponent would force a third repeated
base, 137089, from $274177+1$.

Writing $a=2^s m$ with $m$ odd, the absence of small seed factors also
restricts $m$. For any prime $p\le X$, write the order of 2 modulo $p$
as $2^{s+1}d$ with $d$ odd if its 2-adic valuation is $s+1$. Then
$p\mid2^a+1$ exactly when $d\mid m$. The certificate enumerates all
such orders and produces the following divisibility-minimal forbidden
divisors of $m$.

| $s$ | Forbidden divisors of $m$ |
| --- | --- |
| 6 | 3, 13, 23, 31, 55, 59, 77, 119, 157, 181, 223, 235, 331 |
| 7 | 7, 9, 15, 19, 23, 51, 71, 89, 101, 149 |
| 8 | 13, 37, 41, 63, 75, 79, 85, 93 |
| 9 | 5, 39 |
| 10 | 3, 5 |

There is no additional restriction of this type from primes up to
$X$ when $s\ge11$.

### A uniform bound on the sole repeated base

Suppose $a=v_2(n)\ge14$ and there is a sole repeated odd base
$r>100000$. The low-forest certificate above forces $64\mid a$.
It also supplies simple 3 from simple 5 and supplies 5 from a
visible simple prime. Consequently every simple odd prime other
than 5 is $1\pmod3$. Write $a=2^s m$ with $m$ odd, and
$F_s=2^{2^s}+1$. The seed contains $F_s\equiv2\pmod3$.
Since 5 is already supplied, any divisor of $F_s$ of residue 2
modulo 3 contains a repeated prime of that residue, so $r\mid F_s$
and $r\equiv2\pmod3$. The exponent $e$ of $r$ is even, since
$3\mid r^e+1$ for odd $e$ and 3 already has its supplier.

The [exact certificate](erdos1052-sole-large-repeat.py) excludes
$s=6,\ldots,19$. It uses the following two tests.

- Pairwise coprime divisors of $F_s$ of residue 2 modulo 3 each
  force a distinct repeated prime. The blocks themselves can
  be composite.
- A certified prime divisor of $F_s$ of residue 1 modulo 3
  may force a path of simple primes by following successive
  factors of $p+1$. If the path meets a forbidden small root,
  some member of the path must be repeated. The path has only
  residue-1 primes, so it requires a repeated base distinct
  from the residue-2 one already supplied by $F_s$. If the path
  leads to a divisor of residue 2 coprime to $F_s$, that divisor
  also requires a separate repeated base unless the path
  already does.

A forbidden small root is an odd prime at most 100,000 outside
the union of visible roots of the 33 low forests. Such a prime
cannot be supplied from above the cutoff, since it would either
be absent or already have its visible supplier. For example,
when $s=17$, the seed forces the prime 31065037602817. Its
successor has the forbidden small factor 67, so that seed prime
must be repeated. The Fermat witnesses can be located in the
[published Fermat factor tables](https://www.fermatsearch.org/factors/composite.php).
The certificate independently checks modular divisibility,
coprimality, any required primality, and the set of visible roots.
These same tests also give lower bounds on the number of repeated
bases when there are at most 35 and all exceed 100,000.

For the single-base case, the pure-forest abundance gap below
gives $r\le X=750000000000$. Indeed, if $r>X$, the forest
through $X$ is pure and has at most eight roots, because there
are only eight possible Mersenne terminals at that cutoff.
Its log tail is bounded by $16/X$, the Mersenne terminal tail,
$(2+4/X)/X$ from charged terminals, and $(X+1)^{-2}$ from
the repeated component. The exact comparison leaves the full
abundance below the minimum for $a\ge64$.

Finally, $r\mid F_s$ implies $\operatorname{ord}_r(2)=2^{s+1}$.
For $s\ge20$, this gives $r\equiv1\pmod8$, so 2 is a quadratic
residue and $r\equiv1\pmod{2^{s+2}}$. Enumerating that
progression through $X$, testing $r\equiv2\pmod3$ and
$2^{2^s}\equiv-1\pmod r$, leaves only $(s,r)=(23,167772161)$.

The certificate then excludes the last base by an adaptive
abundance search on those same 33 initial forests. The target
for the simple abundance is
$(2^{65}/(2^{64}+1))/(1+r^{-2})$, since $a\ge64$ and the
repeated exponent is at least two. Beyond a trial horizon $h$,
paths from the visible roots contribute at most $2b/h$ in
log abundance, where $b$ is the number of roots. New terminals
are Mersenne primes or have $p+1=2^k r^j$ for $j\ge1$.
The search checks the latter candidates through $256h$ and
sums the remaining geometric tails. It discards candidates
$p\not\equiv1\pmod3$ and candidates supplying the already
supplied 5. Once the log bound is below the deficit, the next
simple prime must occur by $h$ with successor of the form
$2^k r^j$ times a product of visible roots. The exact
enumeration exhausts 343 states with largest horizon
521,532,772,288.

For $2000<r\le100000$, the same approach uses a pure cutoff of
2,000 and a single repeated base. All 22 initial forest candidates
supply 3 from 5 and supply 5 from another visible prime. This forces
$4\mid a$, since odd $a$ supplies 3 from the seed and $a\equiv2
\pmod4$ supplies 5. Thus $r\mid F_s$ with $s\ge2$ and
$r\equiv2\pmod3$. The Fermat order scan over this smaller interval
leaves only $(s,r)=(4,65537)$.

The 20 refined forests for this pair use $a\ge16$, with
$a\equiv16\pmod{32}$. The exponent $e$ is even. Its valuations
$1,2,3$ are impossible because the corresponding partial successors
$r^{2^v}+1$ would supply the forbidden small roots $5,17,257$,
respectively. Hence $16\mid e$, and the repeated abundance is at
most $1+r^{-16}$. In the adaptive search, if the displayed simple
successors use $w$ factors of 2, the remaining repeated component
requires at least one more factor of 2. The search therefore uses
the least $a\ge w$ with $a\equiv16\pmod{32}$ in its abundance
target. The remaining base is excluded in 7,070 states, with
largest horizon 302,245,290,172,819,882,115,068.

Consequently every unitary perfect number with exactly one
repeated odd base and $a\ge14$ has that base at most 2,000,
for any repeated exponent and any number of simple primes.
The family with a sole repeated base above 2,000 is finite by
bounded-dyadic-exponent finiteness.

### Nine possibilities for the sole repeated base

For $a\ge14$, the sole repeated odd base is one of
$3,5,11,17,19,23,41,53,257$. The
[exact certificate](erdos1052-sole-repeat-list.py) starts with the
previous bound $r\le2000$ and treats the primes at least 7. It
enumerates the simple forest through 2,000 for each $r$. The
successor of a simple prime can contain any power of $r$, and its
other odd factors must be distinct simple children. The tree
enumeration removes the factors of $r$ from the child list and
keeps them in the tree's abundance numerator.

For a log tail starting above $h$, the visible roots contribute
at most $2b/h$, where $b$ is the number of available roots.
Unseen terminal successors are either pure powers of 2 or have
the form $2^k r^j$ with $j\ge1$. The certificate tests the
latter for primality by necessary conditions up to $128h$ and
bounds the rest by geometric sums in both exponents. The repeated
component contributes at most $r^{-E}$ to log abundance when
$e\ge E$. If the visible simple successors use $w$ factors of 2,
then $a\ge w$, since the repeated component uses at least one
more and the total is $a+1$.

Suppose the visible forest contains simple 3 and a simple prime
$t$ supplying it. This forces $a$ even, since an odd $a$ would
supply 3 again. Every other simple prime except 3 is $1\pmod3$,
and 3 cannot occur in the seed. For $s=v_2(a)$, the partial
seed $F_s$ is odd and $2\pmod3$. Therefore at least one of $t$
and $r$ is a divisor of $F_s$ of residue 2. If $t$ already
has a visible supplier, only $r$ can play that role. The only
Fermat prime divisors through 2,000 are 5, 17, 257 and 641,
as verified by modular powers. For each permitted $s$, the
certificate reserves the visible simple factors of $F_s$ for the
seed, removes them from the available roots, and uses the least
$a\ge\max(w,14)$ with the exact phase $a\equiv2^s\pmod{2^{s+1}}$
in the abundance target. It also restricts future simple primes
to residue 1 modulo 3.

Twenty-five bases at least 7 survive the first cut. Fifteen
are eliminated by adaptive abundance with the same geometric
tail and no restriction on $e$ beyond $e\ge2$. For 83, 97 and
257 the certificate also tests the low valuations $v$ of $e$.
A prime at most 2,000 dividing $r^{2^v}+1$ must be an available
simple root distinct from those reserved by the seed. A squared
prime divisor makes that entire phase impossible. These tests
force $8\mid e$ for 83, $16\mid e$ for 97, and $32\mid e$
for 257. A second adaptive pass excludes 83 and 97. For 97,
the remaining seed phase is $a\equiv2\pmod4$ with $t=5$.
The value $a=14$ would supply 29 and 113 from the binary seed,
so that pass can use $a\ge18$. For 257 the only remaining phase
is $a\equiv8\pmod{16}$.

The remaining phase for 641 would force the simple seed prime
6700417, and hence its successive simple factors
$3350209$ and $335021$. The first of these supplies 5, which
supplies 3, and the second supplies 3 again. This eliminates
641 for every repeated exponent.

The same phase checks restrict seven of the remaining bases.

| Base $r$ | Excluded values of $v_2(e)$ |
| --- | --- |
| 11 | 0, 3, 5 |
| 17 | 0, 1, 4, 5, 6 |
| 19 | 0, 1, 2, 4, 7 |
| 23 | 0, 1, 3, 4, 5 |
| 41 | 0, 1, 2, 3, 7 |
| 53 | 0, 1, 2, 7 |
| 257 | 0, 1, 2, 3, 4, 6 |

### Further exponent restrictions on the nine bases

The [mandatory core factor certificate](erdos1052-sole-core-exponent-phases.py)
uses the same cutoff to identify the visible supplier $t$ of 3.
The permitted pairs $(t,v_2(a))$ are $(5,1)$ for bases
11, 19, 23, 41 and 53, $(5,1),(5,2),(11,2)$ for base 17,
and $(5,3)$ for base 257. All other simple odd primes except
3 are $1\pmod3$. When $v_2(a)=1$ and $t=5$, the binary seed
supplies 5, so the repeated component and subsequent simple
successors cannot supply it again.

For $v=v_2(e)$, where $e$ is the repeated exponent,
$r^{2^v}+1\mid r^e+1$. Every odd divisor of $r^e+1$
has only simple prime factors. Thus a divisor of residue 2
modulo 3 requires the exceptional prime $t$ to be available
and to divide that divisor. The same argument applies to
any odd divisor coprime to $r$ at the end of a forced simple
successor path. The certificate verifies the divisibility
and modular obstructions directly. Candidate divisors were
located using [FactorDB](https://factordb.com/), and the paths
with large primes include Lucas certificates.

For example, $65537\mid257^{32}+1$ would supply another
simple prime of residue 2 modulo 3. For $v=12$ at that
base, the core forces simple 319489, which supplies 743,
again of residue 2. At base 17 and $v=2$, the core forces
41761, which supplies 19 and 157, with 157 supplying 79.
The two simple primes 19 and 79 cannot both supply 5.
Combining these checks with the preceding low-cutoff tests gives

| Sole repeated base | Restriction on the repeated exponent $e$ |
| --- | --- |
| 11 | $v_2(e)=1$ or $v_2(e)\ge11$ |
| 17 | $512\mid e$ |
| 19, 23, 41 | $2048\mid e$ |
| 53 | $1024\mid e$ |
| 257 | $v_2(e)=10$ or $v_2(e)\ge16$ |

There is also a binary seed restriction for bases 11, 19, 23,
41 and 53. All five have $a=2m$ with $m$ odd and 5
supplied by the seed. The orders of 2 modulo 11, 19 and 23
exclude those bases from this seed phase. If 41 occurred in
the seed then $5\mid m$ and $25\mid2^a+1$, contradicting
simple 5. If 53 occurred then $13\mid m$ and the seed also
supplies 1613, a second prime of residue 2 modulo 3. Thus
every seed prime other than 5 is $1\pmod3$ for these five bases.
For each odd divisor $d$ of $m$, use the split
\[
4^d+1=(2^d+1-2^{(d+1)/2})(2^d+1+2^{(d+1)/2}).
\]
The factor of residue 2 modulo 3 must contain 5.
The residues modulo 3 and 5 give $d\equiv1,3\pmod8$.
In particular, every prime divisor of $a/2$ is $1$ or
$3\pmod8$ in these five branches.

### The binary seed for the sole repeated base 257

Write $a=8m$ with $m$ odd. Taking $e\ge1024$ in the
2,000-cutoff forest test leaves 13 prefixes. In each, 5
already has a visible supplier. None of the available small
roots is $1\pmod{32}$, so 257 is the only seed prime at most
2,000. Every other seed prime $q$ is $1\pmod{32}$ by its
order and the quadratic character of 2, as in the $3^{11}$
case above.

For a certified $q\mid 2^{8d}+1$, follow its forced simple
successors until they reach the cutoff, ignoring occurrences
of the repeated base 257. A squared or twice supplied simple
factor is impossible. An interior prime of residue 2 modulo
3 would supply another copy of 3. The factors at the boundary
must all be available roots of the same low prefix. In
particular, a path above the cutoff cannot supply 5 again.
A contradiction excludes every odd $m$ divisible by $d$.

The certificate transfers earlier modular witnesses only
after checking their paths against this boundary. It also
checks all possible seed primes through $10^7$ and computes
the corresponding odd divisors $d$ by their orders of 2.
Together these checks exclude 2,351 divisibility classes for
$m$. The smallest odd $m>1$ surviving these exclusions is
241, so $a\ge1928$ in the sole-257 branch.

### The odd parts of the repeated exponents at bases 5 and 11

For a sole repeated component $5^e$ with $e$ odd, the core
supplies simple 3. Hence all other simple primes are $1\pmod3$.
If $d\mid e$, then $5^d+1$ divides the core successor, has
valuation one at 2, and must contain exactly one factor of 3.
The quotient $(5^d+1)/6$ is $1\pmod3$, because all its prime
factors are simple of residue 1. Thus $5^d\equiv5\pmod9$,
or $d\equiv1\pmod6$. In particular every prime divisor of
$e$ is 1 modulo 3.

The [odd-divisor certificate](erdos1052-odd-core-divisors.py)
excludes every such prime divisor below 103. It checks odd
divisors of $5^d+1$ of residue 2 modulo 3 and forced simple
successor paths. For example, $43\mid e$ would force 1549
and 9547, whose successors both supply simple 31. Hence
$e\ge103$ in the odd-exponent base-5 branch.

For sole base 11 and $a\ge14$, the low-forest test makes 5
the simple supplier of 3 and puts 5 in the binary seed. The
remaining repeated-exponent valuations are 1 and at least
11. In valuation 1, put $e=2d_0$ with $d_0$ odd. For each
prime $d\mid d_0$, the same certificate checks the partial
successor $11^{2d}+1$. An odd factor of residue 2 modulo 3
is forbidden, including 5 since it already has its supplier.
A doubled simple factor is also forbidden. For $d=89$, the
partial successor supplies both 61 and 46993. Prime 61
supplies 31, and 46993 supplies 23497, which also supplies
31. The certificate excludes every odd prime $d<97$ and
independently checks the $e=2$ case in the required dyadic
range. Thus $e\ge194$ for base 11.

### The low forest when the repeated exponent at base 5 is odd

Continue with sole base 5, $a\ge14$ and $e$ odd. Simple 3
is supplied by the repeated component, so the argument in
the sole-base seed restrictions forces $a=2m$ with $m$ odd.
If $5\mid m$, then $4^5+1$ divides the binary seed and
supplies 41, another prime of residue 2 modulo 3. Thus
$5\nmid m$. The split of $4^d+1$ for each odd divisor $d$
of $m$ forces every prime divisor of $m$ to be 1 or 3
modulo 8. In particular $a\equiv2$ or $6\pmod{16}$.
The repeated exponent is at least 103 by the preceding
certificate.

The [forest certificate](erdos1052-five-odd-forest.py)
enumerates the simple forest through 300 after removing 3,
which is supplied externally and has abundance $4/3$. The
remaining simple abundance is strictly below $3/2$ and at
least $(3/2)2^a/((2^a+1)(1+5^{-103}))$. The dyadic
width of the visible simple factors, plus the contributions
from 3 and the repeated component, bounds $a$ from below.

For a path beginning above cutoff $h$ with visible children,
the certificate checks candidate starts through $4h$ and
divides each path's log-cap among the available children it
uses. The maximum charge assigned to each child can be
spent at most once. Starts beyond $4h$ can be paid at
$2/(4h)$ per visible child. Unseen terminals are bounded
separately by their smooth successor forms.

Exactly three candidate supports survive through 300. Each
contains $7,13,19,31,37,61,73,79,103,127$. The additional
simple primes in the three cases are 199, 157, or both.
Any small prime supplied by the binary seed or a forced
simple successor path from that seed must be an available
root in one of these forests.

For example, $3\mid m$ would supply 13 again when 103
already supplies it, and $11\mid m$ forces 2113, whose
successor supplies 7 again. The verified seed witnesses
exclude every eligible prime divisor of $m$ below 283,
so $a\ge566$. With that lower bound, repeating the adaptive
abundance comparison excludes the choices containing only
157 or only 199 in 6 and 4 states, respectively. There
is consequently just one possible set of simple primes
at most 300 after omitting the already supplied 3:
\[
\{7,13,19,31,37,61,73,79,103,127,157,199\}.
\]

Every available root in this forest is at most 199.
An ordinary seed prime has order $4d$ for 2 with $d\mid m$,
and a simple core prime has order $2d$ for 5 with $d\mid e$.
In either case $d=1$ only gives an already accounted small
factor, 5 for the seed and 3 for the core. For $d>1$ the
prime is at least $4\cdot283+1$ or $2\cdot103+1$,
respectively. Consequently every available root at the
300 cutoff has a simple supplier above the cutoff.

## A strict abundance gap for pure forests

Call a set of odd primes pure if every odd divisor of any successor
$p+1$ is in the set, each odd prime appears at most once in that
successor, and each prime has at most one supplier in the set. There
is no bound on the number of trees, terminals or vertices. A finite
pure forest of abundance below 2 has abundance strictly below

$$
L = 2 - \frac{1}{20000000000}.
$$

The same statement holds for an infinite product below or equal to 2
if the forest has infinitely many vertices. Every finite prefix of
such a forest has abundance strictly below 2.

### Exhausting every prefix that could reach the interval

Start with the exact pure-forest enumeration through $X=100000$.
Each visible root can contribute at most $2/X$ in logarithmic tail
abundance, and the unseen Mersenne terminals contribute at most
$(2+4/X)4/(3\cdot131072)$ by the preceding bound. Thus only seven
prefixes can extend to abundance in $[L,2)$, or to 2 in the infinite
case. A prefix keeps its current abundance $A$, the last prime range
examined, and the roots of its visible trees.

At any prefix with $A<L$ and $b$ visible roots, set

$$
H=\left\lfloor\frac{2b+8}{1-A/L}\right\rfloor+1.
$$

If there were no new prime at most $H$, the entire tail would be
covered by paths from the $b$ visible roots and new terminals above
$H$. The log abundance of the first paths is at most $2b/H$.
Each new terminal has successor $2^k>H+1$. Summing $4/2^k$ over all
such powers bounds the total log abundance of those paths by $8/H$.
Thus the log tail is at most $(2b+8)/H<1-A/L$, and the total
abundance is strictly below $L$ by $e^{-t}\ge1-t$.

Otherwise the smallest new prime $p\le H$ is either a Mersenne
terminal or has exact successor $p+1=2^k\prod_{q\in D}q$, where $D$
is a nonempty subset of the visible roots. An already supplied
visible child would violate uniqueness. A child larger than the
previous cutoff would contradict minimality of $p$. Try every such
prime through $H$, discard weights at least 2, and update the roots
by removing $D$ and inserting $p$. The new cutoff is $p$.

The [exact certificate](erdos1052-pure-forest-gap.py) visits 374
states. No prefix reaches $L$ and all searches exhaust their possible
next vertices, with greatest horizon $5960169532829$. The prime filter
only rejects integers that cannot be prime, so any composite passing
the filter adds harmless extra states. The whole traversal terminates
because primes strictly increase and all horizons are below the checked
finite maximum. This rules out every forest in the stated interval.

### A bound for the least repeated prime for any bounded count

Suppose $a\ge14$, all repeated odd primes exceed $Y=10^{13}$, and
$P_R-1=\prod_{r\in R}(1-1/r)^{-1}-1\le1/200000000000$. The preceding
large-repeat theorem gives $64\mid a$, since this mass bound implies
$P_R\le(1+1/100000)^{35}$. The finite simple forest through $Y$ is pure
and its abundance $A<2$ therefore satisfies $A<L$.

There are at most $\lfloor\log_2(Y+1)\rfloor$ visible Mersenne
terminals and at most that many visible roots. Their tail paths and
those from unseen uncharged terminals contribute at most
$(2\lfloor\log_2(Y+1)\rfloor+8)/Y$ to the log tail. The charged
terminals contribute at most $(2+4/Y)(P_R-1)$ by the same geometric
sum over successors. The repeated log abundance is at most
$\log(P_R)/(Y+1)\le(P_R-1)/(Y+1)$. Call the sum of the three bounds
$C$. The certificate checks $L<(2^{65}/(2^{64}+1))(1-C)$ with the
stated constants. This contradicts the minimum odd abundance, so a
solution with $a\ge14$ either has a repeated prime at most $10^{13}$
or has $P_R-1>1/200000000000$.

For every integer $K\ge0$, set
$B(K)=\max(10^{13},200000000001K)$. If there are at most $K$ repeated
bases, all greater than $B(K)$, then

$$
P_R\le e^{K/B(K)}\le\frac{1}{1-K/B(K)}
\le 1+\frac{1}{200000000000}.
$$

The obstruction therefore forces a repeated odd prime at most $B(K)$
for every unitary perfect number with $a\ge14$ and at most $K$ repeated
odd primes. In particular, a family with bounded repeated-prime count
cannot have all of its repeated bases tend to infinity. The bound is
on a base, and does not bound its exponent or the total repeated count.

### A bound without a repeated-prime-count hypothesis

The [rough-terminal sieve](erdos1052-rough-terminal-sieve.md) gives a subpolynomial bound on the least repeated base and a lower bound on the reciprocal mass below that scale. The simpler harmonic estimate follows.

Put $\eta=1/200000000000$. For every fixed $\alpha$ with
$(1+\eta)^{-1}<\alpha<1$, every unitary perfect number with sufficiently
large $a$ has a repeated odd prime at most $a^\alpha$.

Indeed, the sum of $v_2(p^e+1)$ over all odd components is $a+1$, so
there are at most $a+1$ repeated bases. Suppose they all exceed
$x=a^\alpha$, and put $z=a(\log a)^2$. The part of $P_R$ from bases in
$(x,z]$ is at most the product over all primes in that interval.
By [Mertens' product theorem](https://geodesic.mathdoc.fr/item/JRAM_1874__77_148241/),
this upper bound is asymptotic to $\log z/\log x\to1/\alpha$.
The part from bases greater than $z$ is at most
$\exp((a+1)/(z-1))=1+o(1)$. The resulting upper bound on $P_R$ is
eventually strictly below $1+\eta$, while $x$ eventually exceeds
$10^{13}$. This contradicts the preceding obstruction. For example,
$\alpha=1-10^{-12}$ meets the required strict inequality.

## Classification for 134 small sole repeated cores

Suppose the repeated odd part consists of a single prime power $r^e$,
where $r\le200$ is an odd prime and $e\in\{2,3,4\}$. Excluding
$5^4$, the only unitary perfect number in this class is $90$, with
repeated odd part $3^2$. The certificate permits any number of
simple primes or terminals, and any dyadic exponent.

Start with $r^e+1$ and factor every forced simple successor recursively.
Every odd prime other than $r$ is simple, so a squared factor or a
second supplier is impossible. All odd factors of a simple successor
are smaller than the simple prime, so the closure is finite. The
closure fixes a disjoint forest $F$ and spends some of the $r$-adic
valuation and some of the available $a+1$ powers of 2. Every member of
$F$ already has a supplier. No additional simple prime can contain a
member of $F$ in its successor, and every forced simple descendant is
already accounted for.

For the remaining forest, maintain its visible abundance $A$, its
roots, the unspent $r$-valuation $D$, and the total visible 2-adic
cost $w$, including the fixed forest and core. The exact balance
requires $a\ge w-1$. If $U$ denotes 2 divided by the abundance of the
fixed odd components, then the extra forest has abundance strictly
below $U$ and at least $L=U2^m/(2^m+1)$, where $m$ is the greater of
the branch's lower bound for $a$ and $w-1$.

With $b$ visible roots and $A<L$, use an adaptive horizon

$$
H=\left\lfloor\frac{2b+8+2D}{1-A/L}\right\rfloor+1.
$$

If no further prime lies at most $H$, the root-path contribution to
log tail abundance is at most $2b/H$. Unseen uncharged terminals
contribute at most $8/H$, as in the pure case. An unseen terminal
containing a factor $r$ in its successor spends at least one of the
remaining $D$ valuation units, so their paths contribute at most
$2D/H$. Hence the full tail falls short of the required abundance.
Otherwise the next prime is of the form $2^k r^j\prod_{q\in C}q-1$,
where $C$ is a subset of current roots, $0\le j\le D$, and $k\ge1$.
Enumerating these values updates the valuation budget and the minimum
possible $a$ simultaneously. The search allows the seed to leave the
entire $r$-valuation budget to simple primes, a safe relaxation.

For bounded $a$, adding the full seed $2^a+1$ to the forced closure
determines the entire odd support. Each simple-prime tree must have a
root furnished by the seed or repeated component, since ascending
through distinct simple suppliers cannot continue forever in a finite
number. Thus exact closure and the two valuation balances decide each
of $a=1,2,3$, while the adaptive certificate treats $a\ge4$.

The [exact certificate](erdos1052-small-sole-core.py) rejects 120 of
the 134 cores by closure, two by the abundance of the forced factors,
and the large-$a$ cases of the remaining twelve by 62,105 adaptive
states. Its greatest horizon is 275511493115651. The full seed test
returns only $90$. The ordinary mathematical proof uses the finite
certificate and has not been formalised in Lean.

### Restrictions on the exceptional core $5^4$

The same certificate tests every $a<30$, where the only solution is
$146361946186458562560000$ at $a=18$, the fifth known example.
[Wall, *The Fifth Unitary Perfect Number*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B1919CB85AE1D97A7BAD3842B6E2AFB4/S000843950006598Xa.pdf/the-fifth-unitary-perfect-number.pdf)

For $a\ge30$, any additional solution with sole repeated core $5^4$
must have $a\equiv2\pmod4$ with $\gcd(a,15)=1$.
If $a/d$ is an odd integer, the partial seed $2^d+1$ is forced and can
be included in the initial closure. Taking $d=1,6,10$ and running the
adaptive search excludes odd $a$, or $a\equiv2\pmod4$ divisible by 3
or 5. The finite cases below the respective lower bounds are covered
by the full seed check.

To exclude all multiples of four, suppose $4\mid a$. Every prime
dividing $2^a+1$ is simple because 5 does not divide the seed. The
seed is $2\pmod3$, so it has a prime divisor $q\equiv2\pmod3$. Its
successor supplies 3, which is simple. Therefore no other simple
prime can be $2\pmod3$. Moreover $v_2(\operatorname{ord}_q(2))$ is
$v_2(a)+1\ge3$, so $q\equiv1\pmod8$. The supplementary law for
quadratic reciprocity makes 2 a quadratic residue modulo $q$.
Consequently the order of 2 divides $(q-1)/2$ and $q\equiv1\pmod{16}$.
Thus the adaptive search may reject every candidate simple
$p\equiv2\pmod3$ unless $p\equiv1\pmod{16}$. This restriction excludes
the entire $4\mid a$ branch with $a\ge30$ in 253 states.

### Complete classification for the core $5^4$

Wall's number $146361946186458562560000$ is the only unitary perfect
number whose sole repeated odd prime power is $5^4$. The last branch
to exclude has $a\equiv2\pmod4$, $\gcd(a,15)=1$ and $a\ge34$.

The forced core chain is $313\to157\to79$. The repeated component and
that chain have abundance $128/125$ and 2-adic cost 7. The core chain
supplies one factor of 5 through $79+1$, and the seed $2^a+1$ supplies
at least one more because $a\equiv2\pmod4$. At most two factors of 5
remain to be supplied by the additional simple forest. Its abundance
is strictly below $U=125/64$. At each prefix, let $m$ be the smallest
integer at least $\max(34,w-1)$ with $m\equiv2\pmod4$ and
$\gcd(m,15)=1$, where $w$ is the current total 2-adic cost. The
required additional abundance is at least $L=U2^m/(2^m+1)$.

For a prefix of abundance $A<L$, skip all candidate next primes
$p\le A/(U-A)$, since including one would give $A(1+1/p)\ge U$.
If no new prime is at most $H$, the log tail is at most

$$
\frac{2(b+D)}{H}
+\sum_{\substack{p>H\\p\text{ Mersenne prime}}}\frac{2}{p-1},
$$

where $b$ is the number of visible roots and $D$ is the remaining
5-adic budget. The first summand covers paths from visible roots and
from new terminals that spend that budget. The second covers paths
from new uncharged terminals. In the second sum, test every possible
Mersenne exponent through 127 by necessary primality checks. For odd
exponents $k\ge129$, use
$2/(2^k-2)\le4/2^k$, whose sum is $16/(3\cdot 2^{129})$.
If this total bound is strictly below $1-A/L$, a completion with
abundance at least $L$ needs a new prime at most $H$.

The [exact certificate](erdos1052-fifth-core.py) uses this test with an
adaptive horizon at each state, then tries all possible smallest new
primes through that horizon. It exhausts 203,535 states without
reaching the required abundance interval. Its largest horizon is
70,420,797,089,719,367. The horizon bounds each search step while the
tail inequality covers larger primes. Together with the previous
exclusions and exact check at $a<30$,
this proves the classification.

## Seed restrictions for a sole repeated base

Suppose the sole repeated odd component is $r^e$, with
$r\equiv2\pmod3$ and $e$ odd. Then $3$ is simple and already supplied
by $r^e+1$. All other simple primes are therefore $1\pmod3$. The
dyadic exponent $a$ is even, since an odd $a$ would supply another
factor of 3 through $2^a+1$. Write $a=2^s m$ with $m$ odd. The
partial seed $2^{2^s}+1$ is $2\pmod3$ and divides $2^a+1$. It must
contain $r$ to odd valuation, since all of its other prime factors
are simple and $1\pmod3$. In particular,

$$
r\mid 2^{2^s}+1,\qquad
\operatorname{ord}_r(2)=2^{s+1},\qquad r\equiv1\pmod4.
$$

For odd $e$, the last congruence gives $v_2(r^e+1)=1$. The odd part of
$r^e+1$ has exactly one factor 3, and every remaining prime factor is
$1\pmod3$. Hence $r^e+1\equiv6\pmod9$ and $r^e\equiv5\pmod9$.
This excludes $r\equiv8\pmod9$, and requires $e\equiv5\pmod6$ when
$r\equiv2\pmod9$ or $e\equiv1\pmod6$ when $r\equiv5\pmod9$.

For the sole repeated base $5$, with either parity of its exponent,
suppose $a=2m$ for odd $m$. Then $v_5(m)\le1$, and every prime divisor
of $m$ other than 5 is $1$ or $3\pmod8$. Indeed, any simple seed prime
$q\equiv2\pmod3$ supplies 3, so at most one such prime exists.
If $25\mid m$, the partial seed $4^{25}+1$ contains $5^3$ exactly and
contains $41$ via the divisor $4^5+1=5^2\cdot41$. After removing the
power of 5 its residue is $1\pmod3$, so the factor 41 would require a
second distinct simple factor $2\pmod3$, a contradiction.

For an odd divisor $d\mid m$ coprime to 5, the partial seed $4^d+1$
contains exactly one factor of 5. Its other prime factors are all
$1\pmod3$, by the same parity argument. The identity

$$
4^d+1=(2^d+1-2^{(d+1)/2})(2^d+1+2^{(d+1)/2})
$$

splits the seed into one factor $1\pmod3$ and the other $2\pmod3$.
The factor divisible by 5 must be the latter. Substitution modulo
3 and 5 gives this arrangement exactly for $d\equiv1,3\pmod8$.
Taking $d$ to be each prime divisor of $m$ other than 5 gives the
claimed restriction.
