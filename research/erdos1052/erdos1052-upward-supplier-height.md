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
