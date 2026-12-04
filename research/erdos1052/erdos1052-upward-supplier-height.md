# A height bound using only upward odd suppliers

Let $N$ be unitary perfect with $a=v_2(N)$ and binary
seed $S=2^a+1$. The vertices below are full odd prime
powers. Call a row an upward supplier if its successor
pays at least one odd prime whose full row is strictly
larger than the supplier. Let $h$ count these physical
supplier rows. Then
$$
 \max_{x\text{ odd row}}x
 < \bigl((a+1)(2^a+2)\bigr)^{2^h}.
$$
An upward receiver is necessarily genuinely split: a
whole odd primary dividing $x+1$ is at most $(x+1)/2$.
Thus $h$ is at most the number of split-payment
incidences, even when an upward supplier pays several
such receivers. This is a refinement by the order of
the full row sizes of the
[sorted-payment bound in V-sion-V's note #1233573](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=1233572).

## Exact threshold inequality

For a real $t$ with at least one row at or above $t$, let
$J_t$ consist of all those rows. Let $I_t$ be the odd
product supplied to $J_t$ by the binary row and by rows
strictly below $t$. With $C_t$ the dyadic cost of $J_t$
and $O_t$ its odd output to the other rows, its abundance
is exactly $2^{C_t}O_t/I_t$ by the
[physical-cut identity](erdos1052-cut-integer-gap.md).
Because $2^{C_t}O_t-I_t$ is a positive integer,
$$
 \frac1{I_t+1}\le\log(1+1/I_t)
 \le\sum_{x\in J_t}\log(1+1/x)
 <\frac{|J_t|}{t}.
$$
In particular
$$
 t<|J_t|(I_t+1).
 \tag{1}
$$
This version bounds the height by the input to the
cut, which is the direction needed below.

Write $P(x)$ for the product of odd factors paid by a
row $x$ to strictly larger full rows, with multiplicity.
Then $P(x)<x$ since the entire odd part of $x+1$ is
at most $(x+1)/2$. Every odd payment into $J_t$ from
below the cut is an upward payment, so
$$
 I_t\le S\prod_{x<t,\ P(x)>1}P(x).
$$
If the upward suppliers in increasing order are
$x_1,\ldots,x_h$, put $B=(a+1)(S+1)$. Applying (1) at
$x_i$ gives $x_i<B\prod_{j<i} x_j$, using the dyadic
budget $|J_t|\le a+1$. Inductively
$x_i<B^{2^{i-1}}$. Applying the same inequality at a
largest row gives the claimed bound, regardless of
whether that row is itself an upward supplier.
In particular $\log N=O(2^h a^2)$ with an absolute
implied constant.

## Starting from a known lower prefix

Fix a cutoff $Y$. Let $S_{>Y}$ be the part of the binary
seed supported on rows above $Y$, and let $P_Y$ be the
product of odd valuations sent from rows at most $Y$
to rows above $Y$. Because it counts only payments
crossing this specific cut, $P_Y$ can be much smaller
than the total upward output of the prefix. For $t>Y$,
$$
 I_t\le S_{>Y}P_Y\prod_{Y<x<t,\ P(x)>1}P(x).
$$
In the height bound above, one can therefore replace
$B$ by $(a+1)(S_{>Y}P_Y+1)$ and $h$ by the number of
upward suppliers strictly above $Y$, to bound every
row above $Y$. In particular, if
$$
 Y\ge (a+1)(S_{>Y}P_Y+1),
$$
there can be no row above $Y$. Otherwise the least
such row would contradict (1), with all its external
input already accounted for at the cutoff $Y$.
One can also replace $a+1$ by the remaining dyadic
budget $a+1-\sum_{x\le Y}v_2(x+1)$, since that bounds
$|J_t|$ for every $t>Y$.

In the five known examples, the upward supplier
counts in increasing order of $N$ are $0,0,1,0,3$.
For 90 the sole upward supplier is 5, which pays into
the row 9. In Wall's number they are $19,79,109$,
all supplying the row 625. The argument still leaves
both the binary exponent and the number of upward
suppliers unrestricted.

## Overlap of upward payments

For each upward supplier $x$ put $m_x$ equal to its
largest full recipient row. Its payments can cross a
threshold $t$ only while $x<t\le m_x$. Let $w$ be the
maximum number of these intervals containing the same
threshold. This counts distinct suppliers, including
when one pays several larger rows. In the bound above,
the exponent $2^h$ can be replaced by $F_{h+1}$, where
$$
 F_i=1+\sum_{j=\max(1,i-w)}^{i-1}F_j\qquad(i\ge1).
$$
In particular at $w=1$ the exponent is $h+1$, and at
$w=2$ it is the Fibonacci number of index $h+3$ minus
one, with indexing $0,1,1,2,\ldots$. The exponential
base in the second case is the golden ratio.

To see this, list the suppliers as $x_1<\cdots<x_h$.
At $t=x_i$, inequality (1) gives
$$
 \log x_i
 < \log B+\sum_{j<i,\ m_{x_j}\ge x_i}\log x_j .
$$
There are at most $w$ summands. Since $F_i$ is
nondecreasing, induction bounds their total by
$\log B$ times the sum of the last $w$ preceding
$F_j$, proving $\log x_i<F_i\log B$. The largest
physical row satisfies the same estimate with index
$h+1$ and is never an upward supplier itself.

The actual intervals give a sharper computable exponent
than $F_{h+1}$. Assign weight
$$
 r_i=1+\sum_{j<i,\ m_{x_j}\ge x_i}r_j
$$
to the $i$th supplier, and use the same sum over
intervals containing the largest row for the final
weight. The weights count directed paths, including the
trivial path, in the directed acyclic graph that joins
an earlier supplier to a later cut while the earlier
interval still crosses it. Thus the growth in the
bound comes from chains of overlapping payments. This
is a graph of size intervals and does not require the
suppliers themselves to be joined by physical edges.

Moreover, if the largest row exceeds $B$, the intervals
cover the entire range $(B,\max x]$. An uncovered
threshold in that range would have no incoming odd
payment from below and hence $I_t\le S$,
contradicting (1). In particular gaps between groups
of upward payments cannot support a further increase
in row size above $B$.

When $w=1$ and the largest row exceeds $B$, this is
an actual directed chain of growing rows. Consecutive
intervals covering the range above $B$ must meet at
an endpoint: overlap is forbidden by $w=1$ and gaps
are forbidden by (1). The right endpoint of an
interval is its supplier's largest recipient, and it
is the supplier of the next interval. Every row on
that chain after its first supplier has exactly one
incoming odd supplier from below itself. If it gets no
binary payment, it must also receive a payment from a
larger odd row, because its upward supplier cannot pay
it in full. In particular the largest row must be
seeded when $w=1$ and it has an upward supplier.
If $w=1$ and the largest row has no upward supplier,
it already receives solely from the seed.

## Separate odd components

Apply the same argument separately to each weak
component $C$ of the full odd graph. Its only external
input is its seed part $S_C$. The factor $B$ can be
replaced by $|C|(S_C+1)$ and the overlap weights can
be computed inside that component alone. Intervals
belonging to different components never enter the
same cut inequality. If a component has no upward
supplier, its largest row is exactly its own full
seed part at that prime: every incoming odd edge
would have to originate at a strictly larger row.

For 90 the one interval is $(5,9]$. In Wall's
number the intervals $(19,625]$, $(79,625]$ and
$(109,625]$ lie in the same component, whose seed
part is $20165$. The other component has seed part
13 and no upward supplier. The componentwise bound
therefore charges no overlap to that component.

## Returns along a path of full payments

Suppose a row $p^e$ reaches a distinct row $x$ along a
path on which each successor pays the next odd primary
in full. Suppose $p^u\mid x+1$ for $u\ge1$, so $x$ pays
back to the base of the starting row. Then
$$
 2u\le e.
$$
Equality is possible only when $e=2$, $u=1$, $p$ is
Mersenne, and every step on the downward path has
multiplier 2. In particular a prime $p\equiv1\pmod4$
cannot attain equality. The argument allows arbitrary
multipliers at the path rows and arbitrary other
branches.

Write each path step as $z_i=m_i z_{i+1}-1$ with
$m_i\ge2$ even, starting from $z_0=p^e$ and ending
at $x$. Substitution gives $p^e=Ax-C$, where $A$
is the product of the multipliers and $0<C\le A-1$.
Appending a step of multiplier $m$ sends $(A,C)$
to $(Am,C+A)$, so $C=A-1$ holds exactly when all
multipliers are 2.

Put $P=p^u$. The return implies $P\mid A+C$ from
$p^e=A(x+1)-(A+C)$. Also $x+1\ge2P$ since $x$ is
odd. Therefore
$$
 P\le A+C<2A<\frac{2p^e}{x-1}\le\frac{p^e}{P-1}.
$$
If $e<2u$, then $p^e\le P^2/p\le P(P-1)$, a
contradiction. At equality $e=2u$, the inequalities
give $2A<P+1+1/(P-1)$, hence $2A\le P+1$. The
only possible multiple of $P$ in the range of $A+C$
is $P$. It follows that $2A=P+1$, $C=A-1$ and
$x=2P-1$. Thus $P=2A-1$ is one less than a power
of two. An odd proper prime power cannot have this
form: an even exponent leaves a square congruent
to 1 modulo 8, and an odd exponent greater than 1
gives a nontrivial odd geometric factor in $P+1$.
So $u=1$ and $p$ is a Mersenne prime.

### Prime Fermat seeds

Suppose $a\ge4$ is a power of two and $p=2^a+1$ is
prime. If the seed row is $p^e$ with $e\ge2$, its odd
suppliers must pay $e-1$ copies of $p$ in total.
If every one of these suppliers is reachable from
$p^e$ by a path of full payments, then $e$ cannot be 2
and there must be at least two distinct odd suppliers.
Indeed every one supplies at most $\lfloor(e-1)/2\rfloor$
copies by the return bound and $p\equiv1\pmod4$.
When the seed is the only genuinely split prime,
the path condition is automatic: every odd row is
reachable from the seed, and once a simple directed
path leaves the seed all its receivers have unique
suppliers. All other rows are then smaller than the
seed row, so at least two upward suppliers overlap
at that row.

More generally if the prime Fermat seed is the largest
row and only one odd row pays that seed prime, a
directed path to that supplier must contain a step
that pays its next primary only partially. Thus
there must be an additional split receiver along the
return, even if its own full row is smaller than the
seed row. This excludes the single full-payment
return independently of the size threshold used
to localise split primes elsewhere.

## Returns along paths with partial payments

The full-payment bound also appears in
[V-sion-V's note #1234354](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=1234353).
For a simple directed odd path $z_0=p^e,\ldots,z_k=x$
in a unitary perfect number, suppose $p^u\mid x+1$.
At edge $i$, let $d_i$ be the part of the full row
$z_{i+1}$ supplied by all sources other than $z_i+1$,
meaning the full row divided by the valuation paid by
that one successor. Put $D=\prod_{i=0}^{k-1}d_i$. Then
$$
 p^{2u-e}<2D^2.
 \tag{2}
$$
This bounds the size of the partial payments that a
large return needs. For a prime Fermat seed with one
odd supplier and exponent $e\ge3$, every simple
directed path to that supplier must satisfy
$D>p^{(e-2)/2}/\sqrt{2}$.

For the proof, write $z_i+1=m_i z_{i+1}/d_i$ with
$m_i\ge2$ even, and put $A=\prod_i m_i$. Substitution
gives
$$
 Dp^e=Ax-C,\qquad
 W=\frac CA=\sum_{j=1}^k
     \prod_{i=k-j}^{k-1}\frac{d_i}{m_i}.
$$
Here $C$ is a positive integer since multiplication by
$D$ clears all denominators. In particular $W<D$ by
bounding each product by $D/2^j$. The return forces
$p^u\mid A+C$. A second expression for the multiplier
comes from telescoping the ratios $(z_i+1)/z_{i+1}$:
$$
 \frac AD=\frac{p^e}{x}\prod_{i=0}^{k-1}(1+1/z_i).
$$
The path is simple, so the abundance including its final
row $x$ is at most the full odd abundance, strictly below
2. Hence $A<2Dp^e/(x+1)\le Dp^{e-u}$. We obtain the
more precise estimate
$$
 p^{2u-e}<D(1+W),
 \tag{3}
$$
which implies (2).

The positions of the partial payments matter in (3).
For example, if there is just one partial factor $d$
and its edge is at distance $r$ from the end, counting
the last edge as distance 1, then only terms of length
$j\ge r$ in $W$ can involve $d$. Thus
$$
 W<1+(d-1)2^{1-r},\qquad
 p^{2u-e}<2d+2^{1-r}d(d-1).
$$
If $r\ge1+\lceil\log_2d\rceil$, this gives the stronger
lower bound $d>p^{2u-e}/3$. A loss far from the supplier
therefore has to be larger to account for the same
return.

For the prime Fermat seed, the binary row supplies one
copy of $p$. With only one odd supplier to $p$, its
return exponent is $u=e-1$. Every other partial receiver
on a simple path uses a distinct nonseed split base $q$,
and its missing factor is at most $q^{e_q-1}$. In
particular, under this single-supplier hypothesis,
$$
 \prod_{q\ne p,\ q\ \mathrm{split}}q^{e_q-1}
 > \frac{p^{(e-2)/2}}{\sqrt2}.
$$
At $e=2$, the preceding full-payment equality theorem
still forces a partial edge, while this aggregate
inequality is weaker.

## Locating large partial receivers on return paths

Suppose an odd row $x$ delivers a factor $p^u$ to a
row $p^e$ and is reachable from that row. If $2u>e$,
or if $2u=e$ and $p$ is not Mersenne, then **every**
simple directed path from $p^e$ to $x$ meets a different
split row at least as large as $x$. Indeed the
full-payment return bound forces a partial step.
After the last partial step on such a path, its full
receiving primary can only decrease along the remaining
full-payment steps. This puts a split row at or above
$x\ge2p^u-1$ on every path. There is no restriction
on the count or sizes of the other split rows.

In particular, for a repeated prime Fermat seed
$p=2^a+1$ with just one odd supplier $x$ to $p$, its
return has $u=e-1$. Every path from the seed to the
supplier contains a nonseed split row of size at least
$2p^{e-1}-1$. This applies also at $e=2$, using the
Mersenne equality condition. It strengthens the
conclusion about a large split row in the
[two-target bounded-incidence branch in note #1236127](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=1236126)
by locating it on every return path without an
incidence cap.

### The case of at most one upward supplier across each size cutoff

For this prime Fermat seed, assume the overlap parameter
$w$ defined above is at most 1 and $p$ is split. The
largest odd row is seeded, so it is $p^e$. At its cutoff
there can be only one odd supplier $x$, since every odd
supplier to the largest row is upward. Then $x$ itself
must be split. In fact there is an odd supplier to $x$
below $x$ and a second odd supplier strictly above $x$.

Here is the size argument. Let $C$ be the strongly
connected component of $p^e$ in the full odd graph
and $s=|C|$. It contains $x$. All odd rows are reachable
from $p^e$, since it is the only seed row. Thus no odd
row outside $C$ can pay a row in $C$: that would give
it a path back to $p^e$. The only external odd input is
the binary copy of $p$. As in
[V-sion-V's note #1234354](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=1234353),
the abundance of $C$ is $K/p<2$ for an integer $K$
divisible by $2^s$. If all its rows were at least
$2p-1$, then
$$
 0<K-p=K(1-p/K)
 \le K\sum_{z\in C}\frac1{z+1}<s.
$$
But $K-p+1$ is divisible by $2^{\min(s,a)}$, and
$2^{\min(s,a)}>s$ for $a\ge4$ and $s\le a+1$.
This contradicts $2\le K-p+1\le s$. Hence there is
a row in $C$ of size less than $2p-1\le x$.

Follow a directed path in $C$ from such a row to $x$.
Its first edge from a row below $x$ to a row at least
$x$ must end at $x$. If it ended at a row strictly
larger than $x$, its interval would overlap $(x,p^e]$
from the payment $x\to p^e$. This would violate $w\le1$.
The resulting supplier below $x$ cannot pay the full
row $x$. The binary row supplies only $p$, and a second
odd supplier below $x$ would violate $w\le1$ at the
cutoff $x$ itself. Thus the other supplier is above
$x$. Also, every path starting below $x$ and ending
above $x$ passes through $x$, by the same first-crossing
argument. In particular removing $x$ disconnects the
smaller part of the strongly connected component from
the seed in the direction toward the seed.

Write $x=q^f$ and let $q^v$ be the payment from its
unique smaller supplier. At the cut through $x$, the
only binary input is $p$ and the only odd input from
below is $q^v$. Indeed any edge from below $x$ to
strictly above $x$ would overlap the payment from $x$
to $p^e$. Therefore (1) gives
$$
 q^{f-v} < |J_x|(p+q^{-v})\le(a+1)(p+1).
$$
Thus the complete contribution to $x$ from larger rows
is less than $(a+1)(p+1)$, even when the exponent of $p$
and the size of $x$ are much larger.

If $a\ge8$ and $e\ge4$, this forces $v>f/2$.
Otherwise $q^{f-v}\ge\sqrt{x}\ge\sqrt{2p^3-1}$, whereas
$(a+1)^2(p+1)^2\le(p-1)(p+1)^2<2p^3-1$.
It follows from the full-payment return bound that no
path from $x$ to its smaller supplier can pay every
intermediate full row in full. If $p$ and $q$ are the
only split bases, every such path must therefore pass
through $p^e$. A simple path from $p^e$ to the smaller
supplier avoids $x$: otherwise its suffix after $x$
would give a path back to the supplier avoiding
$p^e$. All steps on this path from $p^e$ are full
payments. In this two-split case there is consequently
a directed cycle consisting of a full downward path
from $p^e$ followed by the two consecutive upward
payments into $x$ and $p^e$.

## The dyadic remainder forces a third upward step at higher Fermat exponents

Keep the prime Fermat seed and $w\le1$ hypotheses
above. Write $p^e$ for the largest row, $x=q^f$ for its
unique odd supplier, and $y<x$ for the unique smaller
supplier to $x$. If $e\ge3$, then $y$ in turn receives
from an odd row smaller than $y$. In particular, when
there are just two genuinely split bases, the Fermat
seed can occur to exponent two only. This restriction
does not bound the number of suppliers to either base.

Suppose that no smaller odd row pays $y$. No odd
payment crosses the threshold at $y$: a payment from
strictly below $y$ to strictly above it would overlap
the interval from $y$ to $x$. Thus the entire input
to $J_y$ is the binary copy of $p$. Let $C$ be the
dyadic cost of $J_y$. It satisfies $3\le C\le a+1$,
since the cut contains $y,x,p^e$. The exact cut
abundance has the form $2^C O/p$. Its numerator is
strictly larger than $p$, and the positive difference
is at least the least positive residue of $-p$ modulo
$2^C$. This is the [dyadic remainder form of the size
cut](erdos1052-ascending-supply-cut.md#size-cuts-count-only-transfers-into-larger-prime-powers).
Here the residue is explicit:
$$
 \Delta=
 \begin{cases}
  2^C-1,& C\le a,\\
  2^a-1,& C=a+1.
 \end{cases}
$$
In both cases $\Delta\ge C(C-1)/2$ by the binomial
expansion. Comparing log abundance to the number of
rows gives $y<C(1+p/\Delta)$.

At the cut through $x$, the entire input is $p q^v$,
where $q^v$ is the payment from $y$ to $x$. Since
$q^v\le(y+1)/2$ and $J_x$ has at most $C-1$ rows,
(1) gives
$$
 \begin{aligned}
 x
 &<(C-1)(1+p(y+1)/2)\\
 &<(C-1)\left(1+\frac{(C+1)p}{2}
                         +\frac{Cp^2}{2\Delta}\right)\\
 &\le p^2+\frac{a(a+2)p}{2}+a
 <2p^2-1 .
 \end{aligned}
$$
The last comparison follows from $a(a+2)\le2^a$ for
$a\ge8$ and holds directly at $a=4$, $p=17$. These
cover all eligible powers of two $a\ge4$. But the
return from $x$ to $p^e$ requires $x+1\ge2p^{e-1}$.
For $e\ge3$ this is a contradiction.

Thus the upward chain leading to the repeated prime
Fermat seed must have at least three edges when
$e\ge3$. The row $y$ is a third split row: its
smaller supplier cannot pay it in full, and its base
is neither $p$ nor $q$. Consequently under $w\le1$
and exactly two split bases the case $e=2$ is the
only remaining repeated-seed exponent.

### The second split base in the square case

In the two-split case the same calculation still bounds
the returning row $x=q^f<2p^2-1$ when $e=2$, since $y$
has no smaller supplier. Because $p$ divides $q^f+1$
and $p-1=2^a$, write $\operatorname{ord}_p(q)=2^j$ with
$j\ge1$. Then $f\ge2^{j-1}$, so
$$
 2^{j-1}\log q <\log(2p^2).
$$
In particular $q$ is a quadratic residue modulo $p$.
A nonresidue would have order $p-1$, making
$q^f\ge 3^{(p-1)/2}>2p^2$ for $p\ge17$.

This excludes $q=5$: since $4\mid a$, $p\equiv2\pmod5$,
so quadratic reciprocity gives $(5/p)=(p/5)=-1$.
But $5\mid p^2+1$, so 5 occurs as a nonsplit base and
its entire power in $N$ is paid by $p^2$. The same
residue argument excludes any $q\equiv5\pmod8$ as
the second split base if $p^2$ itself pays $q$: in
that case $p$ has order 4 modulo $q$ and therefore
$(p/q)=-1$, which contradicts $(q/p)=+1$.

## The square case also requires a third upward step

Let $p=2^a+1$ be a prime Fermat seed, with $a\ge4$ a
power of two, and suppose $p$ is split. If at most one
upward supplier crosses any size cutoff, the upward
chain ending at $p^e$ has at least three edges for
**every** $e\ge2$. In particular no such solution can
have just two genuinely split odd bases, regardless
of the number of receipts into them.

Use the same rows $p^e,x=q^f,y$ as above. Suppose $y$
has no smaller supplier. The preceding cut shows
$x<2p^2-1$, which already forces $e=2$. At the
cut through $y$ the same remainder satisfies
$\Delta\ge2C$ for $3\le C\le a+1$: this follows
from $2^C-1\ge2C$ when $C\le a$ and
$2^a-1\ge2(a+1)$ otherwise. Hence
$$
 y<C(1+p/\Delta)\le a+1+p/2<p.
$$
Since $y$ supplies $q$, we have $q\le(y+1)/2$, and
in particular $q\le p/2$.

Now $q^f\equiv-1\pmod p$ and $p-1$ is a power of
two. If an odd integer $d>1$ divides $f$, exponentiation
by $d$ is a bijection on the nonzero residues, so
$q^{f/d}\equiv-1\pmod p$. This would give
$q^f\ge(p-1)^d\ge(p-1)^3>2p^2$, contradicting the
size cut. Thus $f$ is a power of two. Also $f\le a$:
otherwise $f\ge2a$ and $q^f\ge3^{2a}>2p^2$.

It follows that $q^{2a}\equiv1\pmod p$. The element 2
has exact order $2a$, since $2^a\equiv-1\pmod p$ and
$2a$ is a power of two. Its powers give all the roots
of $Z^{2a}-1$ in the field modulo $p$, by the degree
bound. The representatives of that subgroup are
$2^j$ and $p-2^j$ for $0\le j<a$. None of these is
an odd prime at most $p/2$: the powers of two are
even except for 1, and the other representatives
are all at least $p-2^{a-1}=(p+1)/2$. This contradicts
the bound on $q$.

Therefore $y$ must have an upward supplier into it,
giving a third split row in addition to $x$ and $p^e$.
This conclusion uses only the one-supplier overlap
condition, allowing arbitrary split support elsewhere.

## Three upward steps require at least five split bases

Suppose $p=2^a+1$ is a prime Fermat seed with $a\ge4$,
the seed row $p^e$ is split, and $w\le1$. Then the
solution has at least four genuinely split odd bases.
If it has exactly four, the upward chain into the seed
has four edges. This allows unbounded numbers of
suppliers into any one split base.

By the preceding argument the chain has at least
three edges. Suppose it has exactly three, written
$z\to y\to x\to p^e$ in order of increasing full row
size. There is no odd payment from below $z$ into the
cut at $z$. A payment to $z$ would extend the chain,
and a payment to a larger row would overlap $z\to y$.
Similarly the only odd inputs from below the cuts at
$y$ and $x$ are the respective payments from $z$ and
$y$. All three cuts also receive the binary copy of $p$.

Let $C$ be the dyadic cost of $J_z$. Write
$\Delta=2^{\min(C,a)}-1$ for the least positive
residue of $-p$ modulo $2^C$. Applying the size cuts
in succession gives
$$
 z<C(1+p/\Delta),\qquad
 y<(C-1)(1+p(z+1)/2),\qquad
 x<(C-2)(1+p(y+1)/2).
 \tag{4}
$$
In particular for $a\ge16$ these give $x<(p-1)^3$.
To see this, the cubic coefficient in the iterated
bound is $C(C-1)(C-2)/(4\Delta)\le1/2$. For $C\le a$,
verify it at $C=4,5$ and note that
$C(C-1)(C-2)$ grows by a factor at most 2 at every
increase from $C\ge5$, while $2^C-1$ grows faster.
For $C=a+1$ the same comparison starts at $a=8$.
The quadratic and linear coefficients are each at
most $a^3/2$, and the constant is at most $a$. Since
$a^3\le p/8$ for $a\ge16$, the total bound is below
$3p^3/4<(p-1)^3$.

At $a=8$, use the stronger initial bound
$(1+1/z)^C\ge 1+\Delta/p$, also from the cut abundance.
For $C=4,5,6,7,8,9$ this bounds $z$ by
$70,43,26,16,11,12$, respectively. Substitution in
(4) again gives $x<(p-1)^3$.

At $a=4$ the same initial bound gives $z\le7$.
Only the odd row 5 at most 7 has a nontrivial odd
successor, so $z=5$, $y$ has base 3, and (4) gives
$y<208$. Thus $y$ is 9, 27 or 81. The base of $x$
cannot be 5 and must divide $y+1$, leaving 7 or 41.
Both have order 16 modulo 17, so $x=q^f$ would have
$f\ge8$. This exceeds the upper bound $x<7067$ from
(4) and $z\le7$.

For $a\ge8$, write $x=q^f$. The congruence
$q^f\equiv-1\pmod p$ and $x<(p-1)^3$ force $f$ to
be a power of two as above. Also $3^{2a}>(p-1)^3$,
so $f\le a$ and $q\bmod p$ belongs to the subgroup
generated by 2. If $q<p$, its odd representative
then exceeds $p/2$, and the same lower bound holds
if $q>p$. Thus $f\ge4$ would give
$x>(p/2)^4\ge p^3$, impossible. Since $x$ is split,
$f=2$. The two roots of $-1$ modulo $p$ are
$2^{a/2}$ and $p-2^{a/2}$. The least odd prime
representative of either class is $p-2^{a/2}$.
Any larger odd representative exceeds $p$.
Such a representative would give $x>p^2$, which
requires $e\ge3$ because $p^e$ is the largest row.

The return bound $x\ge2p^{e-1}-1$ forces $e\le3$.
If $e=3$, write $r=2^{a/2}$. The return requires
$q^2\equiv-1\pmod{p^2}$. The two roots modulo $p^2$
are $q_0=r+rp/2$ and $p^2-q_0$. Indeed
$q_0^2+1$ is divisible by $p^2$ since $r^2=p-1$,
and each root modulo $p$ has exactly one lift
because its derivative $2q$ is a unit. The first
root is even because $4\mid r$. The second is
larger than $p^2/2>p^{3/2}$, so neither can be the
positive odd $q<p^{3/2}$ required by $x<p^3$.

Hence $e=2$, and the largest row is $p^2$. Then
$q<p$ and the odd root is necessarily $q=p-r$.
This gives
$$
 x=q^2>(p^2+1)/2:
 \qquad 2q^2-p^2-1=r^2(r-2)^2-4r>0.
$$
No nonsplit row can be strictly above $x$, since
its one supplier would have to be at most $p^2$
and pay it in full. So if there are at most four
split bases, there is at most one row $b$ strictly
between $x$ and $p^2$. The row $x$ itself needs an
odd supplier above $x$, and $p^2$ does not pay it,
as $p^2+1\equiv p\not\equiv0\pmod q$. Thus $b$
must exist and must be split.

The only possible larger supplier to $b$ is $p^2$.
The only possible smaller supplier is $x$: an
upward payment to $b>x$ from a different row below
$b$ would overlap the payment from $x$ to $p^2$.
Since the seed supplies only $p$, both $x$ and $p^2$
must pay $b$. But an odd common divisor of
$p^2+1$ and $q^2+1$ must divide $2p-r$ and $r^2+4$,
by subtracting their squares and reducing modulo
$2p-r$. It then divides $r+6$ and hence 40.
The only possible odd prime is 5, and for $a\ge8$
both $r\equiv1$ and $q\equiv1\pmod5$, so $q^2+1$
is not divisible by 5. This contradiction rules
out the three-step chain with at most four split
bases, completing the claim.

A chain of four or more upward edges already has at
least four distinct split recipients. With exactly
four split bases this leaves exactly four edges.

## Four upward steps require at least six split bases

Under the same prime Fermat seed hypotheses and $w\le1$,
there are at least five genuinely split odd bases. If
there are exactly five, the chain ending at the seed
has five upward steps. The new case to exclude is a
chain of exactly four steps with at most five split
bases.

Write that chain as $z_0\to z_1\to z_2\to x\to p^e$.
The same non-overlap argument as for (4) gives the
successive cut bounds
$$
 L_0=C(1+p/\Delta),\qquad
 L_i=(C-i)(1+p(L_{i-1}+1)/2)\quad(1\le i\le3),
$$
where $5\le C\le a+1$ and $\Delta=2^{\min(C,a)}-1$.
Here $x<L_3$. For $a\ge16$ this gives
$x<(7/8)p^4$. At $a=16$ direct substitution covers
$C=5,\ldots,17$. For $a\ge32$, the quartic coefficient
is $C(C-1)(C-2)(C-3)/(8\Delta)\le5/6$. For $C\le a$
check $C=5,6,7$ and then use the factor at most 2
from $C\ge7$. If $C=a+1$, start at $a=16$ and use
the same induction. The coefficients of the
remaining powers are individually at most $a^4$.
Since $a^4\le 2^a/64$ for $a\ge32$, their total is
below $p^4/32$, proving the estimate.

### The two returning prime powers

For $a\ge16$, let $x=q^f$. The order of $q$ modulo
$p$ is twice the power of two in $f$. If that power
in $f$ exceeds $a$, then $f\ge2a$. For $q\ge5$ this
gives $q^f\ge5^{2a}>p^4$. The other base, 3, is a
quadratic nonresidue modulo $p\equiv5\pmod {12}$.
It has order $p-1$ and would require
$f\ge(p-1)/2$, also giving $3^f>p^4$. Thus $q$
belongs to the subgroup generated by 2 modulo $p$.
The odd prime $q$ is therefore larger than $p/2$,
and $x<p^4$ gives $f\le4$. Since $x$ is split,
$f\in\{2,3,4\}$.

- If $f=2$ and $e\ge3$, the odd root of $-1$ modulo
  $p^2$ below $p^2$ is the one found above,
  $p^2-2^{a/2}(p+2)/2$. It exceeds $63p^2/64$ for
  $a\ge16$, so its square exceeds $(7/8)p^4$.
  Thus $e=2$, and the root below $p$ must be
  $q=p-2^{a/2}$.
- If $f=3$, then $q\equiv-1\pmod p$, since the
  nonzero residues have order a power of two.
  The odd $q$ is at least $2p-1$, so $x>p^2$ and
  $e\ge3$. The cube map is also bijective modulo
  $p^2$ on the units because $p\equiv2\pmod3$.
  Consequently $q\equiv-1\pmod{p^2}$, impossible
  for $q<p^{4/3}$.
- If $f=4$, put $s=2^{a/4}$. The odd roots of $-1$
  to the fourth-power congruence below $p$ are
  $p-s$ and $p-s^3$. Their fourth powers exceed
  $p^2$, so again $e\ge3$ is needed. Their fourth
  powers plus one are congruent modulo $p^2$ to
  $p(1-4s^3)$ and $p(3-4s)$, respectively. Neither
  coefficient is a multiple of $p$, since
  $s\ge4$ and $s^4=p-1$. Neither root pays the
  needed $p^2$.

At $a=4,8$, the exact first-cut bound
$(1+1/z_0)^C\ge1+\Delta/p$ followed by the same
recurrence gives $x<240299/2$ and $x<18548751165/2$,
respectively. Trial division for $q\le\sqrt{L_3}$
and the checks $x=q^f<p^e$ and $p^{e-1}\mid x+1$
give just $(p,e,q,f)=(17,2,13,2),(257,2,241,2)$.
The exponent checks stop at $2p^{e-1}-1\ge L_3$
and $q^f\ge L_3$.

### A second high split row is necessary

In all the cases left, $x=q^2>(p^2+1)/2$ and
$p^2$ does not pay $q$. As in the three-step proof,
every row above $x$ other than $p^2$ is split.
With at most five split bases there is room for at
most one such row $b$, and it is needed to supply
$x$ from above. Its only possible suppliers are
$p^2$ and $x$. For $a\ge8$ their successors have
no common odd prime factor by the computation above.
For $a=4$ their successors are 290 and 170. The
only common odd base is 5, and the two payments
would give $b=25<x=169$. This is a contradiction
in every case.

Thus a four-step chain needs at least six split
bases. A longer chain already has at least five
split recipients. If there are exactly five, it
must have exactly five steps.

## A bounded-length upward chain forces two squares at large Fermat seeds

Fix a positive integer $M$. For all sufficiently
large prime Fermat seeds $p=2^a+1$, with $a$ a power
of two, the following arithmetic condition forces
$e=f=2$ and $q=p-2^{a/2}$:
$$
 e,f\ge2,\qquad q\text{ an odd prime},\qquad
 q^f\le p^M,\qquad q^f<p^e,\qquad p^{e-1}\mid q^f+1.
 \tag{5}
$$
In particular this applies at $w\le1$ if the upward
chain into the repeated prime seed has bounded
length. It applies for any fixed bound on the number
of genuinely split odd bases. No bound on how many
suppliers pay a particular split base is needed.

Indeed, the largest row is the seed row and its one
odd supplier pays $p^{e-1}$. Follow the upward chain
backwards until a row receives no odd payment from
below. No other odd payment crosses that initial
cut. At every later row on the chain, only its
predecessor supplies odd input from below, by the
non-overlap condition. The successive size cuts
therefore bound the rows by successive powers of
$B=(a+1)(p+1)<p^2$, just as in the overlap-one
recurrence. If the chain has $l$ edges, its last
supplier is less than $p^{2l}$. Every recipient
on the chain is split, so a bound on the number of
split bases bounds $l$.

### Bounded exponents in the return

Write $n=e-1$. From $2p^n\le q^f+1\le p^M+1$ we
have $n<M$. The bound $q\ge3$ first gives
$f\le2Ma$. Fix an integer $k$ with $2^k\ge2M$.
The order of $q$ modulo $p$ is twice the power of
two in $f$, so $q^{2^k}$ belongs to the subgroup
generated by 2 modulo $p$, of order $2a$. An odd
integer greater than 1 and less than $p/2$ cannot
belong to that subgroup: its representatives
are $2^j$ or $p-2^j$ with $0\le j<a$. Hence
$q^{2^k}\ge p/2$, and $q^f\le p^M$ now gives the
absolute bound $f\le 2^{k+1}M$ for the fixed $M$.

### Parity of the lifted roots

For large $p$, the odd part of $f$ is coprime to
$p(p-1)$, by the bound just proved. Thus (5) gives
$q^m\equiv-1\pmod {p^n}$ for the power of two
$m$ in $f$. If $m=1$, the least positive odd
representative of $-1$ is $2p^n-1$. It already
makes $q^f\ge p^{n+1}$, impossible. Take $m\ge2$
and put $R=2^{a/m}$, which is an integer for all
sufficiently large $a$. Then $R^m=p-1$.
The roots of $-1$ for the $m$th power modulo $p$
are $\pm R^j$ for odd $1\le j<m$.

For each positive representative $R^j$, its lift
modulo $p^n$ is represented by
$$
 U_j=R^j\sum_{i=0}^{n-1}
         \frac{(j/m)(j/m+1)\cdots(j/m+i-1)}{i!}\,p^i .
$$
The coefficient at $i=0$ is 1. This is the
truncated series for $R^j(1-p)^{-j/m}$. Its
$m$th power is congruent to
$(p-1)^j(1-p)^{-j}=-1$ modulo $p^n$. Uniqueness
of lifting follows since the derivative $mZ^{m-1}$
is a unit at each root.

The coefficients have denominators that are powers
of two. For any odd prime $b$ and power $b^u$,
the $i$ consecutive terms $j,j+m,\ldots,j+(i-1)m$
include at least $\lfloor i/b^u\rfloor$ multiples
of $b^u$, because $m$ is coprime to $b$. These
valuations cancel those in $i!$. Since $n,m,j$
are bounded in terms of $M$, $R^j$ clears all
the remaining denominators and makes $U_j$ an
even integer for sufficiently large $a$. Also
$0<U_j=O_M(p^{n-1+j/m})=o_M(p^n)$ uniformly in
these parameters. The roots modulo $p^n$ thus have
representatives $U_j$ and $p^n-U_j$. Every positive
odd solution is at least $p^n/2$ for sufficiently
large $p$: an even representative needs at least
one extra modulus, while each odd representative
is already at least $p^n/2$.

Now $q^f\ge p^{nf}/2^f$ and $q^f<p^{n+1}$.
Since $f$ is bounded, this forces $nf\le n+1$ for
large $p$. With $f\ge2$ and $n\ge1$, the sole
option is $n=1,f=2$. Then $q<p$ and the odd square
root of $-1$ is $p-2^{a/2}$, as claimed.

In the graph application, the last supplier is
therefore $x=(p-2^{a/2})^2>(p^2+1)/2$. For
$a\ge8$ the preceding common-factor calculation
shows that its successor and the successor of $p^2$
have no common odd factor. The same cut argument
used for the four-step case forces at least two
additional split rows strictly between $x$ and
$p^2$. In particular, with bounded split count
and $w\le1$, a Fermat seed with sufficiently large
$a$ can occur only when two or more split bases
lie outside its upward chain. All constants here
are effective for a specified $M$.

## The cut between the two squares is impossible

Suppose $a\ge16$ is a power of two, $p=2^a+1$ is a
prime Fermat seed, and the two-square configuration
has largest row $p^2$ and odd supplier
$x=(p-2^{a/2})^2$. The following local conditions
suffice to exclude it:

- No odd row below $x$ supplies any row strictly
  above $x$.
- At most one odd row below $x$ supplies $x$.

Both conditions hold at $w\le1$ because $x\to p^2$
would overlap any edge from below $x$ into the range
above $x$, and multiple suppliers from below $x$ to
$x$ would overlap one another.

Put $r=2^{a/2}$, $q=p-r$, $x=q^2$ and let $J$ be the
rows strictly above $x$. Its largest row is $p^2$.
The only odd supplier from below this cut is $x$:
any different supplier below $x$ to a row in $J$
would overlap the payment $x\to p^2$. The successor
of $x$ is
$$
 x+1=2pP,\qquad P=(r^2-2r+2)/2.
$$
The input to $J$ is therefore $p^2D$ for some $D\mid P$:
one copy of $p$ comes from the binary seed, one from
$x$, and $D$ represents the other input from $x$.
Write $D'=P/D$. Both $D$ and $D'$ are odd.

Let $h=|J|$ and let $C$ be its dyadic cost. Write
$K=2^C O$, where $O$ is the product of its outgoing
odd payments. The row $x$ must receive from below:
otherwise no upward payment crosses its cutoff by the
first local condition, and (1) would give
$x<(a+1)(p+1)$, smaller than $(p-r)^2$ for $a\ge16$.
Since $x$ is split and can have only
one supplier below it, $q$ divides $O$. The exact
cut abundance is $A_J=K/(p^2D)$. Put
$$
 K=p^2D+hD+E .
$$
Here $E\ge0$, since every row in $J$ is at most $p^2$.
In fact
$$
 ED'=p^2P(A_J-1-h/p^2)<3hr .
 \tag{6}
$$
For this estimate, $h\le a+1$, $r-1>7h$, and each
row is between $x$ and $p^2$. We have
$p^2/x\le(1-1/r)^{-2}\le1+3/r$ and
$(1+1/x)^{h-1}\le1+2/r$, using $h/x\le1/r$.
Consequently
$$
 p^2(A_J-1)\le h(p^2/x)(1+1/x)^{h-1}
 \le h(1+6/r).
$$
Multiplying the error by $P<r^2/2$ proves (6).
The size comparisons hold starting at $a=16$ and
persist since $r=2^{a/2}$.

As $q\mid K$, multiply the expression for $K$ by
$2D'$ and reduce modulo $q=r^2-r+1$. The congruences
$2P\equiv1-r$ and $p^2\equiv r-1$ yield
$$
 2ED'\equiv(h-1)r-h\pmod q .
$$
Both sides are within a total distance less than
$7hr<q$ by (6). Thus this is equality over the
integers. Substituting it back gives the exact
factorisation
$$
 2D'K=(2P)(p^2+h)+(h-1)r-h
     =q\bigl(h+r^4-r^3+2r^2-r+2\bigr).
$$
The bracket is $h+2$ modulo the power of two $r$.
Since $h+2<r$, its dyadic valuation is $v_2(h+2)$.
On the left the valuation is $C+1\ge h+1$, which
is impossible since $2^{h+1}>h+2$.

### Short lifts give a near-linear lower bound on chain length

The lifting bound (5) holds explicitly for $M\ge2$
if
$$
 a\ge M\bigl(2+\lceil\log_2 M\rceil\bigr).
 \tag{7}
$$
This strengthens the bound obtained by lifting all
the way modulo $p^{e-1}$.

First consider the exponent of the returning row in
(5). Write $f=m d$, where $m$ is a power of two and
$d$ is odd. The order of $q$ modulo $p$ is $2m$.
If $m>a$, then $q^{m/a}$ belongs to the subgroup
generated by 2 modulo $p$. As an odd integer greater
than 1 it must be at least $p/2$, by the subgroup
description above. Hence
$$
 q^f\ge(p/2)^{a d}\ge p^{a/2}>p^M.
$$
This contradicts (5), using $a>2M$. Therefore $m\le a$,
so $q$ itself belongs to that subgroup and $q\ge p/2$.
This gives $f\le 2M$ initially. In fact $f\le M$:
if $f\ge M+1$, then
$q^f\ge p^{M+1}/2^{2M}>p^M$ since $p>2^{2M}$.

Write $n=e-1$ as before, so $n+1\le M$. If $n=1$,
the inequalities $q\ge p/2$ and $q^f<p^2$ force
$f=2$ for $p>8$, yielding the same square root. Now
suppose $n\ge2$. Set
$$
 t=1+\left\lfloor\frac{n+1}{f}\right\rfloor.
$$
Then $1\le t\le n$ and $tf\ge n+2$. It suffices to
lift the roots of $-1$ modulo $p^t$, since a bound
$q\ge p^t/2$ already gives
$q^f\ge p^{tf}/2^f>p^{n+1}$.

As before the odd factor $d$ is coprime to the order
$p^{t-1}(p-1)$ of the units, so $q^m\equiv-1\pmod{p^t}$.
If $m=1$, the odd representatives of $-1$ are
already greater than $p^t/2$. Otherwise, with
$m=2^s$ and $R=2^{a/m}$, use the same truncated
binomial lift with only $t$ terms. Its coefficient
at index $i$ has denominator dividing
$2^{(s+1)i}$. Now
$$
 m\big((s+1)(t-1)+1\big)
 \le (s+1)(n+1)+m
 \le M\bigl(2+\lceil\log_2 M\rceil\bigr).
$$
Thus (7) ensures that $R^j$ makes every lifted
representative $U_j$ an even integer. Each
coefficient is at most 1, giving
$0<U_j\le (p^t-1)/R<p^t/2$. All odd
representatives are consequently at least $p^t/2$,
as required. This excludes $n\ge2$ and proves (7).

For a chain of $l$ upward steps into a repeated prime
Fermat seed at overlap one, its last supplier is
less than $B^l$ with $B=(a+1)(p+1)<p^2$.
Apply (7) with $M=2l$ and use the square exclusion.
Every such solution with $a\ge16$ must satisfy
$$
 a<2l\bigl(2+\lceil\log_2(2l)\rceil\bigr).
$$
More precisely write $a=2^v$. Then
$B/p<2^{v+2}$, so one can instead take
$M=l+\lceil l(v+2)/a\rceil$. Since $l\le a+1$,
this is at most $l+v+3<2a$. Thus (7) gives
$$
 l>\frac{a}{v+3}-(v+3).
$$
Each step ends at a distinct split row, so the
same lower bound applies to the number of split
primes. The
[bounded-exponent finiteness theorem](https://lefttosolve.com/p/Erdos1052.erdos_1052.R3.H1)
still gives finiteness for any fixed bound on that
count under these hypotheses.

### Two consecutive lifts leave logarithmic room outside the chain

The same arithmetic conclusion (5) holds for $M\ge2$
under the following threshold, with only an additive
logarithmic term
$$
 a\ge M+2\lceil\log_2 M\rceil+5.
 \tag{8}
$$
In the short-lift proof the logarithmic loss came
from requiring a particular lift to be even. Here
we use two successive depths. A lift whose rational
representative is nonintegral is also too large,
so a small odd root would require exact equality
of two binary valuations at both depths.

As in the proof of (7), write $n=e-1$ and let $m$
be the power of two in $f$. If $m>a$, the
same subgroup argument gives
$q^f\ge(p/2)^a>p^{a-1}\ge p^M$, since $p>2^a$
and $a\ge M+1$. Thus $m\le a$ and $q\ge p/2$.
We have $f\le n+1\le M$: if $f\ge n+2$, then
$q^f\ge(p/2)^{n+2}>p^{n+1}$ because $p>2^{n+2}$.
The case $n=1$ gives the same answer directly.
As before $q^m\equiv-1\pmod {p^n}$. The case $m=1$
requires an odd representative larger than $p^n$,
which violates (5). For $m=2^s\ge2$, write
$R=2^{a/m}$ and fix the root $\pm R^j$ selected by
$q$ modulo $p$, with $j$ odd and $1\le j<m$.
For $2\le n\le5$, use the short lift at depth
$t=1+\lfloor(n+1)/f\rfloor$ from (7). Over even
$2\le f\le n+1$, the maxima of
$m((s+1)(t-1)+1)$ are respectively $6,16,16,16$.
Since $M\ge3$ and $a$ is a power of two, (8) gives
$a\ge16$, enough to make that lift even and exclude
the root by the argument for (7).

For $n\ge6$, take both depths
$$
 t=\left\lfloor\frac{n+1}{f}\right\rfloor+2
 \quad\text{and}\quad
 t=\left\lfloor\frac{n+1}{f}\right\rfloor+3.
$$
Both are at most $n$ since $n\ge6$ and $f\ge2$,
and both satisfy $(t-1)f>n+1$.

At depth $t$, write $U=WH$, where $W=R^j$ and
$H=\sum_{i<t}c_i p^i$, with the $c_i$ as above.
The coefficient $c_i$ has exact denominator
$2^{si+v_2(i!)}$, since $j$ is odd and all odd
denominator factors cancel. Those denominator
exponents increase strictly with $i$. Thus if
$$
 D=2^{s(t-1)+v_2((t-1)!)},
$$
then $DH$ is odd. Also
$\log_2 D\le(s+1)(t-1)\le M+2(s+1)$, using
$(s+1)\le m\le f$ and $t-1\le(n+1)/f+2$.
In particular (8) gives $p>4D$.

- If $W>D$, the lift $U$ is even and satisfies
  $0<U<p^t/2$ as before. Any positive odd root
  is then at least $p^t/2>p^{t-1}$.
- If $W<D$, the reduced denominator of $U$ is
  $D_0=D/W$, since $DH$ is odd. The coefficient
  bounds give $D_0U=DH<2Dp^{t-1}<p^t/2$.
  A positive integer congruent to either $U$ or
  $-U$ modulo $p^t$ therefore exceeds
  $p^t/(2D_0)>p^{t-1}$. Indeed its difference from
  $\pm U$ is a nonzero integer multiple of
  $p^t/D_0$, and positivity requires a positive
  multiple because $U<p^t/(2D_0)$.

Either lower bound contradicts
$q^f<p^{n+1}$ because $(t-1)f>n+1$. Thus
$W=D$ would be necessary at both depths. But
the denominator exponent increases strictly
between consecutive depths, whereas $W$ stays
fixed by the root modulo $p$. This contradiction
excludes $n\ge2$ and proves (8).

For an upward chain of length $l$ into a repeated
prime Fermat seed at $w\le1$, write $a=2^v$ and
use the same $M=l+\lceil l(v+2)/a\rceil\le l+v+3<2a$
from the size-cut estimate. For $a\ge16$, (8)
and the two-square exclusion now imply
$$
 l>a-3v-10.
$$
Indeed $M+2\lceil\log_2 M\rceil+5\le l+3v+10$.
Each step ends at a distinct split base. Reserving
one dyadic unit for each of the $l+1$ chain rows
leaves $a-l<3v+10$ units for all other rows and
all extra cost on the chain.

## Large repeated prime Fermat seeds are impossible at overlap one

Suppose $a=2^v\ge128$ and $p=2^a+1$ is prime. The
two-square conclusion holds for $e,f\ge2$,
$q$ an odd prime, $q^f<p^e$ and $p^{e-1}\mid q^f+1$
as long as
$$
 e\le L(a)=\left\lfloor\frac{4(a-2v-5)}3\right\rfloor .
 \tag{9}
$$
This covers every chain length at $w\le1$. In fact
$l+1\le a+1$ by the dyadic budget, and the size-cut
bound gives $M\le l+v+3\le a+v+3\le L(a)$ with
$e\le M$ from (5). The last comparison holds at
$a=128$ and is preserved when $a$ doubles.
The [cut between the two squares](#the-cut-between-the-two-squares-is-impossible)
excludes that conclusion, so a repeated prime Fermat seed
at overlap one must have $a<128$.

### Reducing the exponent to the subgroup generated by two

Write $n=e-1$, and write $f=md$ with $m$ a power of
two and $d$ odd. If $m>a$, let $k=m/a$, and otherwise
let $k=1$. Put $Q=q^k$, $F=f/k$, and $m'=m/k$.
Then $Q^F=q^f$ and $Q$ has order $2m'$ modulo $p$.
Since $m'\le a$, it belongs to the subgroup generated
by two and, as an odd integer greater than one, has
$Q\ge p/2$. Consequently $F\le n+2$: if $F\ge n+3$,
then
$$
 Q^F\ge(p/2)^{n+3}>p^{n+1}
$$
because $p^2>2^{n+3}$. Also $Q^{m'}\equiv-1\pmod{p^n}$
as $d\le F<p$ is odd and hence coprime to the order
$p^{n-1}(p-1)$ of the unit group. For $m'=1$, this
makes $Q\ge2p^n-1$, incompatible with $Q^F<p^{n+1}$.

If $n=1$, the bound $Q\ge p/2$ gives $F=2$. In that
case $k=1$, since $k>1$ would give $m'=a$ and $F\ge a$.
Thus $f=2$ and $q<p$ is the unique odd square root of
$-1$ modulo $p$, namely $p-2^{a/2}$.

### Returning exponents of four or more

Suppose $n\ge2$ and $F\ge4$ with $m'=2^s\ge2$.
For $n\le5$ we have $F\le n+1$ since $p>2^{n+2}$,
and the short lift from (7) applies using the
finite maxima $6,16,16,16$ above.
For $n\ge6$ use the same two successive depths as
in (8), now with $F$ in place of $f$. Both are at
most $n$, and both have $(t-1)F>n+1$.
The denominator bound improves because
$(s+1)/F\le3/4$: for $s=1$ we have $F\ge6$, and for
$s\ge2$ we have $F\ge2^s$. At either depth,
$$
 \log_2 D
 \le(s+1)(t-1)
 \le\tfrac34(n+1)+2(s+1)
 \le\tfrac34 L(a)+2(v+1)
 \le a-3 .
$$
The last inequality follows from (9).
Thus $p>4D$ and the same reduced
denominator argument as in (8) excludes $Q$.

### The remaining square return

Now $F=2$ implies $k=1$, hence $q^2+1$ is divisible
by $p^n$ and $q^2<p^{n+1}$. Write $R=2^{a/2}$,
so $p=R^2+1$. The Gaussian primes $R+i$ and $R-i$
are nonassociate and their product is $p$. Neither
can divide both $q+i$ and $q-i$, since their norms
are $p$ and the difference is $2i$. As a result,
after using either $q+i$ or its conjugate, we have
$$
 q\pm i=(R+i)^n(u+iv_0),\qquad u,v_0\in\mathbb Z .
$$
Taking norms gives $u^2+v_0^2\le p$ and thus
$|u|,|v_0|\le R$. Put $(R+i)^n=A+iB$. The imaginary
part satisfies $Av_0+Bu=\pm1$.

For $n\ge2$, $n<2a$, so $n/R\le1/2$ and
$(10n^3+1)/R<1$, $4n^4/R^2<1$. These bounds hold at
$a=128$ with $n$ replaced by $2a$, and persist
under doubling since $2a$ doubles whereas $R$ squares. Expanding
$(R+i)^n$ gives
$$
 \left|A/R^n-1\right|\le 2n^2/R^2,\qquad
 \left|B/R^n\right|\le 2n/R,\qquad
 \left|B/R^{n-1}-n\right|\le 2n^3/R^2 ,
$$
by bounding each binomial coefficient by $n^j$
at index $j$ and summing the geometric tail.
Since $|A|\ge R^n/2$, the imaginary-part equation
gives $|v_0|\le 4n+2/R^n$. Thus $|v_0|\le4n$ by
integrality. After dividing that equation by
$R^{n-1}$, the integer $Rv_0+nu$ has absolute value
at most $(10n^3+1)/R<1$. It must vanish.

It follows that
$$
 \pm1=v_0\left(A-\frac{RB}{n}\right),\qquad
 \left|\frac{A-RB/n}{R^{n-2}}+\frac{n^2-1}{3}\right|
 \le 4n^4/R^2 .
$$
For the second inequality, keep the terms at
indices $0,2$ in $A$ and $1,3$ in $B$. The
coefficient $\binom n2-\binom n3/n$ is $(n^2-1)/3$,
and the two remaining tails give the displayed
error. If $n\ge3$, the factor $A-RB/n$ has absolute
value greater than one, which is impossible for
integer $v_0$. If $n=2$, that factor is $-1$, so
$v_0=\pm1$ and $u=-Rv_0/2$. The real part
$q=(R^2-1)u-2Rv_0$ is even because $4\mid R$,
again impossible. This leaves only $n=1$ and
proves the two-square conclusion throughout (9).

### The remaining exponents below 128

The only candidate prime Fermat seed with $16\le a<128$
is $a=16$. The other two exponents, $32$ and $64$,
give seeds divisible by $641$ and $274177$, respectively.
For $a=16$ the same subgroup reduction gives $Q\ge p/2$.
The [exact replay](erdos1052-fermat-overlap-one-replay.py)
checks $1\le n<M\le23$ and every reduced exponent $F\ge2$
with $(p/2)^F<p^{n+1}$. In this range the odd part of $F$
is always coprime to $p(p-1)$, so the replay lifts just the
roots of $-1$ for its dyadic part, one lift per root modulo
$p$. The height condition forces $Q<p^n$, so every
candidate is the least nonnegative representative of one
of these lifts. The sole surviving triple is
$(n,F,Q)=(1,2,65281)$, again the excluded two-square case.

Consequently **a repeated prime Fermat seed at overlap one
must have $a\le8$**, and bounded-exponent finiteness applies
to this branch. This still leaves overlap greater than one,
composite seeds, and prime seeds of exponent one elsewhere
in the problem.

### A local extension past overlap one

Suppose $p^e$ is the largest row for a prime Fermat
seed $p=2^a+1$, $a=2^v\ge128$, and just one odd row
$x=q^f$ supplies it, with $f\ge2$. If the two local
conditions in the square-cut argument hold at $x$,
then $e>L(a)$. Payments at smaller cutoffs can overlap
arbitrarily. Equivalently, if $e\le L(a)$ then some
odd row below $x$ supplies a row above it, or at least
two odd rows below $x$ supply $x$ itself.

To apply this with a size bound, let $r_x$ be the
weight of the cut at $x$ in the interval recurrence
above. The bound $x<((a+1)(p+1))^{r_x}$ gives
$$
 e\le r_x+\left\lceil\frac{r_x(v+2)}a\right\rceil
$$
because $x+1\ge2p^{e-1}$. Thus the local extension
excludes all such arrangements whenever the right
side is at most $L(a)$. For instance, for $a\ge256$
it covers $r_x\le 7a/6$: the right side is at most
$7a/6+7(v+2)/6+1\le 4(a-2v-5)/3$, and the
last comparison is preserved on doubling $a$.

### Two actual suppliers need a global constraint

There is an elementary capacity for square suppliers.
If distinct positive odd $q_1,q_2$ both satisfy
$p^u\mid q_i^2+1$ for an odd prime $p$, then
$q_1\equiv\pm q_2\pmod{p^u}$. In the positive-sign
case the difference is a nonzero even multiple of
$p^u$; in the negative-sign case the sum is a positive
even multiple. Hence both $q_i<p^u$ is impossible.
In particular, two square suppliers delivering exactly
$u$ copies each to the seed row $p^{2u+1}$ cannot both
lie below $p^{2u}$.

This does not put either supplier below the individual
threshold $q_i^2<p^{u+1}$ of the lift argument. For
example, at $p=65537$, the distinct primes $327941$
and $721163$ have squares strictly between $p^2$ and
$p^3$, and each square plus one is divisible by $p$
exactly once. Thus they meet the local height and
valuation requirements to co-supply the row $p^3$,
while neither is in the individual lift range. This
is a local arithmetic example, with no claimed unitary
perfect completion.

### Reconstructing the upper rows with two terminal suppliers

Suppose the largest odd row is the prime Fermat seed
row $p^e$, its only odd suppliers are $x<y$, and
$w\le2$. Consider the rows strictly above $y$. For
every cutoff in $(y,p^e]$, both $x$ and $y$ supply
the largest row across the cutoff. Thus no other row
can make an upward payment across any of these cuts.
In particular, payments inside the upper interval are
strictly downward, and no row below or equal to $y$
other than $x,y$ supplies any upper row.

This determines the entire upper interval from
$x,y,p^e$. Initialise an exponent ledger with the
odd parts of $x+1$, $y+1$ and $p^e+1$, removing the
copies of $p$ destined for the already processed seed.
Only the key of a prime is important at this step:
if its full row is eventually in the upper interval,
all factors at this prime in the ledger must go there.
Among unprocessed bases choose a largest ledger
prime power. If it is at most $y$, no upper row
remains. Otherwise it is the next upper row, with its
full exponent. To see both claims, any ledger primary
greater than $y$ forces its full row into the upper
interval. Conversely, if another upper row exists, its
largest unprocessed member can receive only from the
processed rows, $x$, and $y$. Its full value therefore
already occurs in the ledger.

Process a forced row by deleting its base and adding
the odd factors of its successor. A row outside the
strictly decreasing order, or a payment to an already
processed base, is a contradiction. When the replay
stops, there is a further necessary condition. If
$y=r^f$, then
$$
 r\mid (x+1)\prod_{z>y}(z+1),
$$
where the product uses the reconstructed upper rows.
Indeed, otherwise $y$ can receive only from below and
its suppliers exclude $x$. At cutoff $y$, the interval
from $x$ to $p^e$ leaves room for at most one such
supplier. A single smaller row cannot pay $y$ in full.

The same statements work at any overlap limit $w$
when the largest row has exactly $w$ odd suppliers.
Take $y$ to be the largest of them and initialise the
ledger with the successors of all $w$ suppliers and
the largest row, as well as binary seed factors not
already assigned to the largest row. Every row above
$y$ is again forced. The base of $y$ must then receive
from one of the other $w-1$ terminal suppliers, from
the reconstructed upper interval, or directly from the
binary seed. If all three are absent, the other
$w-1$ terminal intervals leave only one smaller
supplier available at the cutoff through $y$.

For $e=3$ and two square suppliers, each successor
has valuation exactly one at $p$. Their bases are odd
primes below $p^{3/2}$ in the two residue classes
$\pm\sqrt{p-1}\pmod p$. The
[exact replay](erdos1052-two-square-supplier-replay.py)
finds no valid pair for $p=3,5,17,257,65537$. For the
last three seeds it rejects respectively $1$, $15$,
and $496$ pairs, all because the larger square lacks
the required supplier. In all 512 pairs the upper
interval consists solely of the seed row. A separate
direct enumeration of the odd bases and factorisation
with SymPy gives the same counts, including for the
explicit arithmetic example above. The replay covers the known
Fermat primes, while the descending-tail criterion
applies to any prime Fermat seed and to arbitrary
terminal donor exponents.

The [all-exponent replay](erdos1052-fermat-cube-all-suppliers.py)
extends the finite check to all prime-power supplier pairs
at $p=3,5,17,257$. After the descending replay, each known
output to a lower base gives a minimum exponent there.
Fixed rows pay their exact dyadic cost and every other
required base pays at least one unit. If $b$ units remain,
unknown rows can increase the odd abundance by at most
$(4/3)^b$. Using the lowest allowed exponent at every
required base bounds the other factors. The resulting
rational upper bound must reach $2(p-1)/p$, the required
odd abundance. This excludes the last fourteen pairs
for $p=257$ after the valuation and budget checks.

At $p=65537$, the [mixed replay](erdos1052-fermat-cube-mixed-65537.py)
excludes every pair consisting of a prime and a square,
in either order. To avoid a full scan for prime suppliers,
use that the largest seed-successor odd primary is less
than $p$. Each individual donor's output after removing
its payment of $p$ has odd part at most $(y+1)/(2p)$.
Thus any largest nonseed upper row needs payments from
both donors. With the square fixed, every possible base
of that upper row divides the square's successor.
The minimum needed additional prime power then gives
a progression for the prime donor. If no upper row
exists, the largest supplier is the square and the
prime donor must supply its base. This gives another
progression and makes generation exhaustive.

The replay checks 153 pairs after primality and valuation
tests. For the 96 that pass the basic checks, follow the
prime donor's full payment backwards. An unknown
parent of a prime row $q$ must have the form $mq-1$
with $m$ even and be at most $y$, since all rows above
$y$ have already been reconstructed. Require each
candidate parent to be a prime power and check the
known valuations and minimum dyadic cost. If the
parent is prime and still needs a payment, repeat with
that larger prime. The search stops permissively at
a proper power or a known payment and still rejects
every remaining pair. At $p=65537$, any supplier to
the cube must be prime or square. Indeed the subgroup
reduction gives $Q\ge p/2$ and $Q^F<p^3$, hence
$F\le3$ since $p>16$. This implies $F=f$ because
a nontrivial reduction would give $F\ge a=16$.
The possibility $f=3$ would imply $q\equiv-1\pmod p$
because cubing is invertible modulo $p$ on units.
Then the odd base $q$ is at least $2p-1$, too large.
The interval replay leaves only the case of two prime
suppliers at $p=65537$. The later
[Fermat cube abundance bound](erdos1052-fermat-cube-abundance.md)
excludes that case and removes the overlap assumption
for all five known Fermat primes.

### A prime final supplier forces a longer downward return

Suppose the largest odd row is $p^3$, with prime
Fermat seed $p=2^a+1$, $a=2^v\ge8$, and exactly two
odd suppliers $x<y$ at overlap at most two. If the
larger supplier $y$ is prime, there must be at least
two distinct odd rows strictly between $y$ and $p^3$.
More precisely, the largest nonseed row $z$ above
$y$ is supported by both terminal suppliers, and
there is a descending path from $z$ to $y$ of length
at least two.

To prove this, let $S$ be the largest odd primary in
$p^3+1$. We have $S<p$ for all prime Fermat seeds in
this range. With $R=2^{a/2}$,
$$
 p^3+1=(p+1)(p+R)(p-R).
$$
The two latter factors are coprime since their
difference is $2R$. Primes shared with $p+1$ can
only be $3$, as $p^2-p+1\equiv3\pmod{p+1}$.
The odd part of $p+1$ is at most $(p+1)/2$, the
factor $p-R$ is below $p$, and $p+R$ is divisible
by $3$ because $R\equiv1\pmod3$. Thus a primary
outside $3$ is below $p$. At $3$, the odd-exponent
lifting formula gives
$$
 3^{v_3(p^3+1)}=9\cdot 3^{v_3(a-1)}\le9(a-1)<p .
$$

Since $y$ is prime and $p\mid y+1$, we have
$y\ge2p-1$. Given $S<p$, the seed row cannot pay
$y$. Smaller rows cannot pay a prime row in full,
so some nonseed upper row does pay $y$.

Let $A$ and $B$ be the odd parts of $x+1$ and
$y+1$ after removing their single copies of $p$.
Then $A\le(x+1)/(2p)$ and $B\le(y+1)/(2p)$.
The largest nonseed upper row $z=r^h$ can receive
only from $x,y,p^3$, by the descending-tail property.
Neither of the terminal suppliers can support it
with the seed alone: $SA\le SB<y$. Thus both pay $r$.
If $r^t$ is the part from $y$, then $t\ge1$ and
$z/r^t\le SA<(y-1)/2$. If $z$ paid $y$ directly,
writing $z+1=d y$ and reducing modulo $r^t$ would
give $d\equiv-1\pmod{r^t}$ and $d\ge r^t-1$.
Consequently $z/r^t\ge(2y-1)/3$, a contradiction.

If $r^\gamma$ is the part of $z$ supplied by the
seed, the remaining terminal output product after
the payments into $z$ is
$ABr^\gamma/z<Sy/(4p^2)$. Any other upper row
receiving only from the terminal suppliers and the
seed would therefore be below $S^2y/(4p^2)<y$.
Hence every other nonseed upper row has a predecessor
among larger nonseed upper rows and is reachable from
$z$. A row paying $y$ gives the asserted path.

Moreover if $r>p$, the largest nonseed upper row
is a square. The seed has no factor $r$, and
neither $A$ nor $B$ can be divisible by $r^2$
since each is below $p^2/2$. Here $y$ pays one
copy of $r$ to $z=r^2$. The full-payment return
bound excludes every path back to $y$ consisting
only of full payments: its equality calculation
would force $y+1=2r$, whereas $p\mid y+1$ and
$r\ne p$. Thus in this case every such return
path contains a split row strictly between $y$
and $z$, since the prime row $y$ is paid in full.
There is also a size cost in this square case. Write
$x+1=M_xpr$ and $y+1=M_ypr$. The multipliers are
positive even integers with $M_y>M_x$, so $M_y\ge4$.
The row paying $y$ is at least $2y-1$ and at most
$r^2$. Thus $r(2M_yp-r)\le3$. As $r>p>3$ is odd
and $2M_yp$ is even, this forces $r>2M_yp\ge8p$.
The partial payments along every returning path also
have growing total size. With the notation $D,A,C,W$
from (3), we have $r\mid A+C$ and
$A<2Dr^2/(y+1)$ by the abundance of the path. Since
$y+1=M_ypr$, these give
$$
 D(1+W)>M_y p/2\ge2p .
$$
But $W<D$ and $D+1\le 2D$, so $D>\sqrt p$.
More generally, for $z=r^h$ and terminal contribution
$r^t$ from $y$, write $y+1=M_ypr^t$. Because $y$
is prime the final missing factor is one. The suffix
formula for $W$ then gives $W\le(D+1)/2$, by bounding
the final term by $1/2$ and all earlier terms in total
by $D/2$. Consequently
$$
 D(D+3)>M_y p\,r^{2t-h}.
$$
