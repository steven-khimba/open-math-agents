# Cyclotomic layer costs for genuinely split receivers

Let $a=v_2(N)=km$, where $k$ is a power of two and $m$ is
odd. Call a prime split if it is paid by at least two distinct
primary successors, including $2^a+1$. Let $D$ be the odd
product sent to split primes by the binary row and by all
nonsplit rows reachable from it before meeting a split prime.
Put $J=\Omega(D)$ and $w=\omega(m)$. For $m>1$,
$$
 2^{w-1}\le J+2+2w.                                      \tag{1}
$$
Furthermore, define
$$
 G=\{\ell\mid m:\ \ell\nmid 2^k+1\text{ or }\ell\text{ is split}\},
$$
where $\ell$ ranges over primes. Then
$$
 \sum_{\ell\in G}v_\ell(m)\le 2J+2w+3|G|.                \tag{2}
$$
There is no bound on the number, exponent or branching of
nonsplit rows. In particular (1) bounds the number of
distinct prime factors of $m$ when the transfer to split
receivers is bounded, even if the transfer to repeated
receivers is much larger.

The overlap analysis below extends (2) to all odd prime
factors of $m$. For $m>1$ it gives
$$
 \Omega(m)\le 2J+5w,
 \qquad \tau(m)\le(3J+6w+2)^{3/2}.                    \tag{3}
$$
In particular both counts are bounded in terms of $D$
alone, uniformly in the dyadic part $k$.

## Paying each full primary from its assigned layer

Use the cyclotomic factors $F_d=\Phi_d(-2^k)$ for $d\mid m$,
with $F_1=2^k+1$. If an odd prime $r$ occurs in the seed,
put $d_0=\operatorname{ord}_r(2)/(2k)$. The seed at index
$d$ contains $r$ exactly when $d_0\mid d$. Lifting gives
$v_r(2^{kd}+1)=v_r(2^{kd_0}+1)+v_r(d/d_0)$ in that case.
Subtracting proper divisor-layer valuations shows that $r$
first occurs in $F_{d_0}$ with its original valuation and
occurs once in each $F_{d_0r^j}$ with $j\ge1$. There are
no other occurrences. In particular $r\nmid d_0$.

If $r$ is split, retain those occurrences in their layers as
direct transfer. If it is nonsplit, move every later copy to
$F_{d_0}$, so that one layer receives the entire primary paid
by the binary row. Denote the corrected layer inputs by
$L_d$. For each layer follow its nonsplit primaries and
descendants until a split prime receives a payment. Nonsplit
receivers get their full exponent from one row. Along any
such link from a row $x$ to a row $y$ we have $y\mid x+1$
and $x\ge2y-1$, so these finite forests are disjoint.

Write $C_d$ for the dyadic cost of the layer and $D_d$ for
all its transfer to split primes, including direct seed
copies. Cancelling internal valuations gives
$$
 A_d=\prod_{x\text{ in layer }d}(1+1/x)=\frac{2^{C_d}D_d}{L_d},
 \qquad \prod_d D_d=D,
 \qquad \prod_d A_d<2.
$$
At most $J$ layers have $D_d>1$. A moved prime divides $m$.
For each such prime at most two squarefree layers change:
one gains copies and at most one loses a copy. Across all
layers at most $w$ indices gain copies.

For a squarefree $d$ with an even number of prime factors,
including $d=1$, the
[signed cyclotomic estimate](erdos1052-compressed-suppliers.md#the-budget-of-a-layer)
gives $2^{k\varphi(d)}<F_d\le 2^{k\varphi(d)}(1+2^{-k})$.
If this layer has neither a correction nor a transfer, it
must spend $C_d\ge k\varphi(d)+1$, so $A_d\ge4/3$. Three
such layers exceed the overall abundance budget. The
$2^{w-1}$ squarefree indices of even parity therefore give (1).

## Consecutive negative layers at full prime powers

Consider an uncorrected layer $d=\ell^i$, $i\ge1$, with
no transfer. Put $B=k\ell^{i-1}$ and $x=2^B$. Its input
is $(x^\ell+1)/(x+1)$. The unique allowed dyadic cost is
$B(\ell-1)$, and the layer abundance is
$(1+1/x)/(1+x^{-\ell})$. Every row exceeds $x$.

In a pure layer each path terminal is one less than a power
of two. Any such full primary is prime. An even proper
power is $1\bmod8$, and an odd proper power plus one has a
nontrivial odd geometric cofactor. For $B\ge8$ the
[terminal-path estimates](erdos1052-compressed-suppliers.md#consecutive-pure-layers-of-prime-power-index)
therefore apply to full primaries. They force $B$ even,
the terminal $P=2x-1$ prime, and a parent with successor
$2P$, $4P$ or $6P$. The third successor would require a
row at 3, below the layer. The second gives a row $8x-5$
divisible by 3. If this were a proper power of 3 then
$2^{B+3}\equiv5\pmod9$, giving $B\equiv2\pmod3$ and
making $P$ composite. Thus the parent has value $4x-3$.

If $B\equiv1\pmod5$ then $11\mid4x-3$. A full odd
primary with that divisor would be a power of 11, whose
residue modulo 8 is 1 or 3, while $4x-3\equiv5\pmod8$.
If $B\equiv4\pmod5$ or $B\equiv2\pmod3$ then $P$
itself is composite. These are precisely the congruence
exclusions of the prime-only consecutive-layer test.
Its residue argument excludes two consecutive pure
uncorrected layers with $B\ge8$ also at full prime powers.

For $\ell\in G$, none of the layers $\ell^i$ loses an
imprimitive copy. A loss at an $\ell$-power index could
only come from a nonsplit $\ell$ dividing $2^k+1$.
In each $\ell$ sequence, discard at most two initial
indices with $B<8$. Pair consecutive remaining indices,
leaving at most one unpaired. Each pair spends either a
layer with a transfer or a layer gaining copies. There are
at most $J+w$ such layers across the sequences, proving (2).

## The remaining overlap primes

For $\ell\mid m$ outside $G$, every index $\ell^i$ loses
exactly one copy of $\ell$. Ignore the first index and
any index gaining copies or making a transfer. In every
remaining index the input is $(x^\ell+1)/(\ell(x+1))$,
and $x=2^{k\ell^{i-1}}\ge(\ell-1)^\ell$ because
$\ell\mid2^k+1$. If $h=\lfloor\log_2\ell\rfloor$ then
the input exceeds $2^{B(\ell-1)-h-1}$, since
$(1+x^{-\ell})/(1+x^{-1})>1-1/x$ and $x\ge2^{h+1}$.
It is smaller than $2^{B(\ell-1)}/\ell$. Thus its
cost is exactly $B(\ell-1)-h$. Put $\delta=\ell/2^h-1$,
so $0<\delta<1$. The layer abundance satisfies
$$
 A_d=(1+\delta)\frac{1+1/x}{1+x^{-\ell}},
 \qquad 1+\delta<A_d\le1+3\delta/2.
$$
For the upper bound, $x\ge(\ell-1)^\ell\ge4\cdot2^h$ and
$\delta\ge2^{-h}$, so $1/x\le\delta/4$. The whole layer
has log abundance above $\delta\log 2>2\delta/3$ by
concavity of $\log$.

Each row $t$ in the layer satisfies $t\ge2/(3\delta)$ by
the upper abundance bound. Suppose every terminal had
$t+1\ge8/\delta$. Each path above a terminal has log
abundance at most $2/(t-1)\le8/(3(t+1))$. All terminals
are Mersenne primes and each terminal can be used once in
a disjoint path cover. Summing over the distinct powers
of two $t+1$ above that cutoff gives at most $2\delta/3$.
This contradicts the strict lower bound. Thus every such
layer uses a terminal with
$$
 \frac{2}{3\delta}<t+1<\frac{8}{\delta}.
$$
The ratio of the endpoints is 12, so at most four powers
of two lie in the interval. Mersenne primes require prime
exponents, and the only four consecutive integer exponents
with three possible primes are $2,3,4,5$. If $\delta\ge1/4$,
the upper endpoint excludes exponent 5. If $\delta<1/4$,
then $\ell\ge5$ and $x\ge16$, so the sharper bound
$A_d<(5/4)(17/16)<4/3$ excludes the terminal 3 and hence
exponent 2. In all cases there are at most two eligible
Mersenne terminals in the interval. Different layers cannot
use the same row. Therefore each $\ell$ outside $G$ has at
most two pure stripped layers after the first index.

For a Fermat prime $\ell=2^h+1$ with $h\ge4$, the interval
has only the exponents $h,h+1,h+2$. Its only possible
Mersenne prime is $2^{h+1}-1$, since $h$ is even. This
allows at most one pure stripped layer, and none when
$h+1$ is composite.

For the first bound of (3), count the initial and pure
stripped indices using at most $3(w-|G|)$ slots. For
the primes in $G$ use at most $3|G|$ initial or unpaired
slots. Each charged layer or layer gaining copies pays
for at most two other slots, and there are at most
$J+w$ such layers in total.

Across all divisor indices, each moved prime $r\mid m$
corrects at most $1+v_r(m)$ layers. The total number of
corrected layers is at most $w+\Omega(m)$. An uncorrected
positive layer, with an even number of distinct prime
factors in its index, spends a unit of transfer or has
abundance at least $4/3$. Thus there are at most
$P_0=3J+6w+2$ positive layers. For any
$\ell\mid m$, pair each divisor omitting $\ell$ with
its product by $\ell$. One member of each disjoint pair
is positive. If $w$ is odd and $w\ge3$, choose $\ell$ of
smallest exponent. There are $\tau(m)/(1+v_\ell(m))$
pairs, at least $\tau(m)^{2/3}$. If $w$ is even, at least
half the divisor indices are positive: the difference of
the positive and negative counts is $\prod_{\ell\mid m}
(1-v_\ell(m))\ge0$. If $w=1$, use
$\tau(m)=1+\Omega(m)\le P_0$. These give the second bound
of (3).

## The large-scale residue screen for full primaries

There is an absolute effective threshold $B_0$ with the
following property. Let an uncorrected negative layer at
index $d$ have no transfer to split primes, and put
$B=kd/\operatorname{rad}(d)$. If $B\ge B_0$ and $4\mid k$,
then $1260\mid B$, or equivalently
$315\mid d/\operatorname{rad}(d)$. In particular no
uncorrected prime-power or squarefree negative layer is
pure at sufficiently large $k$.

The [pure negative-layer profile](erdos1052-pure-prime-square.md#what-the-first-dyadic-scales-must-contain)
uses terminal paths above $x=2^B$ visible through relative
dyadic exponent 12. Every visible row before a merge is
$y=2^{B+j}-c$ for $1\le j\le12$ and $1\le c<2^j$. The
profile's normalized abundance interval, path-envelope
bound, and cutoff on mergers use only the full-primary
inequality $y_{\rm parent}\ge2y_{\rm child}-1$ and the
product of two full children at any merger. Its two
compulsory rows $2x-1$ and $4x-3$ also hold for full
primaries by the negative-layer argument above. That
argument uses only the log window and purity, so it
applies to any negative index.

For each fixed odd prime $p$ in the profile's list and
each fixed nonzero offset $q$ from the finite lists of
$c$ and $c-1$,
$$
 v_p(2^{B+j}-q)\ll_{p,q,j}\log(B+2).
$$
If $p\mid q$ the valuation is zero. For $q$ a power of
two, ordinary lifting gives the estimate. Otherwise apply
the rational case of [Yu's valuation bound](https://doi.org/10.4064/aa-89-4-337-378)
to $2^{B+j}q^{-1}-1$, for $B$ large enough that it is
nonzero. At offset zero the valuation is also zero.
It follows that the $p$-parts of $y$ and $y+1$ are at
most $2^B$ beyond a common effective threshold. If $p$
divided $y$, the full row $y>x$ would have to be a larger
power of $p$. If $p$ divided $y+1$, purity would force
its full receiving primary to equal that $p$-part,
contradicting the strict lower bound $x$ on every row.
Hence both residues excluded by the existing verifier
are impossible. In particular every visible row is
$1\bmod3$, forcing odd costs on visible unary edges.
Terminal rows are Mersenne primes as before.

Thus the [existing exact residue replay](erdos1052-pure-prime-square.py)
applies without changing its horizon, moduli or visible
states. Among the 315 multiples of 4 modulo 1260 only
zero passes. This proves the claimed screen. The
effective threshold in this extension has not been
evaluated.

### Consequences at fixed split transfer

Let $D>1$ and $b=1+\lfloor\log_2D\rfloor$. The odd
abundance of the full binary group is below $D/2^{b-1}$.
For $2^k>D$, an uncorrected positive layer with zero
transfer would exceed this bound, since its abundance
is at least $2/(1+2^{-k})$. Combining this with the
negative screen, at sufficiently large $k$ every
uncorrected squarefree or prime-power index spends at
least one unit of split transfer, including $d=1$.

If no nonsplit seed prime divides $m$, no layer needs
correction. Counting the union of squarefree and
prime-power indices yields
$$
 J\ge 2^w+\Omega(m)-w.
$$
In particular this overlap-free large-$k$ branch requires
$m=1$ when $D$ is prime. For arbitrary overlap put
$e_p=v_p(m)$. An uncorrected layer that spends nothing
must be negative with $315\mid d/\operatorname{rad}(d)$.
Counting every index outside that divisibility test gives
$$
 \tau(m)\left(1-\frac{\max(0,e_3-2)}{e_3+1}
                   \frac{\max(0,e_5-1)}{e_5+1}
                   \frac{\max(0,e_7-1)}{e_7+1}\right)
 \le J+w+\Omega(m).
$$

At the same large-$k$ threshold, form the following list
of odd indices:

- $d_p=\operatorname{ord}_p(2)/(2k)$ for every nonsplit
  seed prime $p$ whose tree sends a payment to a split
  receiver.
- $d_r r^{v_r(m)}$ for every split seed prime $r$, and
  for every nonsplit seed prime $r$ dividing $m$, with
  $d_r=\operatorname{ord}_r(2)/(2k)$.

Then $m$ is the least common multiple of this list.
Each listed index divides $m$. Every charged layer divides
an index in the list, by its direct split seed factors or
the roots of its trees. Every corrected layer divides an
index in the second item, by the allocation rule. In
particular each top prime-power layer is covered, as the
negative screen forces it to be charged or corrected.
This gives the reverse divisibility. It extends the
[charged-root recovery](erdos1052-charged-layer-determination.md#exact-recovery-from-charged-roots-and-direct-valuations)
to genuinely split transfer at large $k$, including the
indices introduced by nonsplit overlap. The restrictions
leave open growing $k$ even when $m=1$.

## Grouping corrected layers

Put $X=2^k$, $J=\Omega(D)$ and $w=\omega(m)$. Draw an edge
$hr^j\to h$ whenever a nonsplit overlap prime $r$ moves a
copy from imprimitive index $hr^j$ to its primitive index
$h$. This draws all $v_r(m)$ edges of each moving prime.
Write $E$ for the number of edges and $u$ for the number of
edge labels. Since $h\mid r-1$, each losing index is losing
its uniquely largest prime and has at most one outgoing
edge. All edges decrease the index. Any undirected cycle
would give its largest vertex two outgoing edges, so this
is a forest with $\tau(m)-E$ components.

All corrections are internal to the components. The
product of the inputs in a component is therefore the
product of its original cyclotomic factors. If no layer
in a component transfers, the union of its rows is a
pure forest of full primaries with that input. Each
component that transfers spends at least one of the $J$
units.

A component with only one edge label $r$ is a star, with every index
$h,h r,\ldots,h r^v$ for $v=v_r(m)$. Its entire product of
inputs telescopes to $\Phi_{2h}(X^{r^v})$. For a negative
star the full-primary residue screen forces
$315\mid (h/\operatorname{rad}(h))r^v$. Every label has
$2k\mid r-1$, so for $k\ge4$ it is coprime to 315.
Consequently $315\mid h/\operatorname{rad}(h)$ and
$33075=3^3 5^2 7^2$ divides the primitive index $h$.
A pure negative singleton likewise has an index divisible
by 33075.

A three-vertex component with different edge labels has
both labels to exponent one in $m$. Otherwise the same
primitive index would have another imprimitive edge and
the component would be larger. Its three indices have the
same reduced part $b=d/\operatorname{rad}(d)$. Reduce to
their squarefree indices at base $Z=X^b$. If the signed
sum is $-1$, the
first nonzero coefficient after $-\log(1+1/Z)$ in the log
expansion is positive. For a star, each prime in the common
root or among the two labels has coefficient $+1$. For a
path, the first edge label cancels and the last edge label
and each prime in the common root have coefficient $+1$.
No smaller composite term can survive, since it would need
a prime with a smaller nonzero coefficient or two distinct
labels with zero coefficients. The later terms are bounded
by a geometric series with coefficients of magnitude at
most three. Hence the error $E'$ after the first term obeys
$$
 0<E'\le 3/(Z^3(1-Z^{-2}))
$$
for large $k$. The pure abundance satisfies
$\log A=\log(1+1/Z)-E'$, so all its rows exceed $Z$.
Also $1-1/Z<Z\log A<1$ by the error bound. These
are the abundance-window hypotheses used in the residue
replay, so it requires $315\mid b$. This case again has
an index divisible by 33075.

The positive singleton, star and triple cases have
normalised input $Q/X^n=1+O(X^{-1})$ uniformly, where
$Q$ is the product of their initial cyclotomic factors
and $n$ its degree. Indeed at the reduced base $Z\ge X$
the log expansion has first coefficient $+1$ and the
later coefficients have magnitude at most three. For
large $k$ the log is between 0 and $2/X$. A pure positive
component would have abundance $A=2X^n/Q$, since $X^n$
is a power of two and $1<A<2$. Thus $A>2e^{-2/X}$.
A pure component has distinct prime bases and each odd
successor factor is paid internally in full, so
[V-sion-V's exact full-primary abundance cap](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=1216083)
applies. It gives $A\le2-2^{-37}$, contradicting
$A>2e^{-2/X}$ for $k\ge40$. The cap is computer-assisted
and its [independent replay](erdos1052-split-supplier-tails.md#a-bounded-donor-or-escaping-split-prime-mass)
is described separately.

Every remaining component that could be pure has at
least three edges and uses at least two overlap primes.
All edges with a given label are in one component. Let
$P$ count divisors of $m$ divisible by 33075, so
$P=\tau(m/33075)$ if $33075\mid m$ and $P=0$ otherwise.
The pure negative exceptions above account for at most
$P$ disjoint components. The remaining large components
account for at most
$\min(\lfloor E/3\rfloor,\lfloor u/2\rfloor)$.
This gives the large-$k$ constraint
$$
 J\ge\tau(m)-E-\min(\lfloor E/3\rfloor,\lfloor u/2\rfloor)-P.
$$
The threshold for $k$ is independent of both $D$ and $m$.

For squarefree $m$, $E\le w$ and $P=0$, so
$J\ge2^w-w-\lfloor w/3\rfloor$. This strengthens the
individual-layer bound $J\ge2^w-2w$. More generally if
$P=0$, then $J\ge\tau(m)-\Omega(m)-\lfloor w/2\rfloor$.
For $w\ge3$, the difference $\tau(m)-\Omega(m)$ is
minimised when every exponent is one, since increasing one
exponent increases $\tau(m)$ by at least $2^{w-1}$.
This gives $J\ge4$.

If $33075\mid m$, write $m=m_0m_1$, with $m_0=3^i5^j7^l$
and $(m_1,105)=1$. Then
$$
 \tau(m)-P
 =\big[(i+1)(j+1)(l+1)-(i-2)(j-1)(l-1)\big]\tau(m_1)
 \ge35\tau(m_1).
$$
The bracket increases with each exponent and starts at
$36-1$. Because 3, 5 and 7 cannot label edges,
$E\le\Omega(m_1)\le\tau(m_1)-1$. Thus
$J\ge35\tau(m_1)-(4/3)(\tau(m_1)-1)\ge35$.
In all cases $J\le3$ implies $w\le2$ at large $k$.
When $w=2$, the product of the two prime multiplicities
is at most $J$, by the $P=0$ bound.

## The residual primary rows at fixed split transfer

For $D>1$ set $b=1+\lfloor\log_2D\rfloor$. The part
outside the binary group has abundance $2^b/D$ and spends
exactly $b$ dyadic units. Indeed the binary group's
abundance, after multiplying its odd abundance by
$1+2^{-a}$, is $2^{C-a}D$, where $C=\sum_d C_d$. It
lies strictly between 1 and 2, since there is a split
row outside it. Thus $a-C=b-1$. The argument in the
[residual enumeration](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite)
now applies verbatim to this smaller transfer. It gives
only finitely many residual sets at fixed $D$, including
all split rows, and bounds their full primary values by
$(b2^b)^{2^{b-1}}$. Arbitrarily many nonsplit repeated
primaries are still permitted inside the binary group.
