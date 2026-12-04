# Mantissa gaps at large dyadic part for genuinely split transfer

Let $D>1$ be the [transfer to genuinely split receivers](erdos1052-split-transfer-layers.md).
Put $W=D/2^{\lfloor\log_2D\rfloor}$ and
$$
 K(D)=\prod_{r\mid D}\left(\frac r{r-1}\right)^{v_r(D)}.
$$
There are 69 explicit open intervals of total length
$175074662237/295215475500$ in $(1,2)$ with the following
property. If $W$ lies in one and $K(D)\le10000/9999$, then the
dyadic part $k=2^{v_2(a)}$ of $a=v_2(N)$ is bounded at this fixed
$D$. For fixed **prime** transfer in these intervals the entire
$a$ is bounded, by the separate analysis below. Both statements
permit arbitrary full nonsplit primaries.

## The forced row at 3

Every prime dividing $D$ is at least 10,000 by the hypothesis on
$K(D)$. Take $k$ large enough that no prime dividing $D$ occurs
in the seed $2^a+1$: every seed prime has order divisible by $2k$.
The seed is $2\bmod3$, and each of its root factors is now a full
nonsplit primary. Some root $y$ is $2\bmod3$ and pays the full
row $3^e$. This receiver is in the binary group and is nonsplit,
since $3\nmid D$. No other binary row is $2\bmod3$. Also
$y\ge2k+1$.

If $e$ is even then $3^e+1$ has dyadic cost one. Its nonsplit
children are $1\bmod3$, since the only exceptional row $y$ is a
seed root and cannot be a child. Thus its successor must send
a factor $2\bmod3$ to a split receiver, which is impossible for
$e=2,4,6,8$ since $3^e+1<10000$. At $e=7$ the successor forces
the rows $547,137$ in succession, and $137+1$ pays a second 3.
At $e=9$, the successor forces both 19 and 37, and $37+1$ pays a
second 19. Neither repeated payment is available. The only
cases needed are $e=1,3,5$ and $e\ge10$.

At $e=1,3,5$ the full group below $y$ along its 3 child consists
respectively of the rows $(3)$, $(27,7)$ and $(243,61,31)$.
All successors in these groups are paid in full within the
group or are powers of two. Their abundance factors are
$4/3$, $32/27$ and $256/243$. These groups and $y$ can be
removed while preserving closure of the rest under nonsplit
children. At $e\ge10$, remove $y$ and $3^e$ with combined factor
at most $(1+1/y)(1+3^{-10})$.

## Deleting the split payments

After those removals, delete each row sending to a split
receiver and all its ancestors. Each such row $z$ can be
charged to a distinct transfer unit at some $r\mid z+1$.
Its upward path has abundance at most $(z+1)/(z-1)\le r/(r-1)$.
This gives the same [deletion estimate](erdos1052-prime-transfer-spectrum.md#removing-charged-paths)
for full nonsplit primaries, since a parent of a full child
$z$ is at least $2z-1$. The retained pure forest omits base 3,
and also omits 7 when $e=3$ or 31 and 61 when $e=5$.

Write $P$ for the retained abundance, $A=W/(1+2^{-a})$ for the
original binary odd abundance, and $s$ for the abundance factor
of the removed group below $y$. Then
$$
 sP\le A\le sP\,K(D)(1+1/y).
$$
This also holds for $e\ge10$ with $s=1+3^{-e}$. At $e\ge10$ a
separate bound follows by deleting only the charged paths from
the original binary forest. It has no row 3, so all its pure
terminal paths start at Mersenne primes at least 7. Their total
abundance is at most
$R=(4/3)(16/15)(64/63)(192/191)$, using 7, 31 and 127 and
overcounting the subsequent odd exponents. Thus $A\le K(D)R$.

## Checking the excluded intervals

The [verifier](erdos1052-full-primary-split-intervals.py) proves
the pure abundance gaps with each set of unavailable bases.
It uses the [ordered full-primary search](erdos1052-small-split-transfer.md#the-full-primary-replay)
at zero transfer. It also skips a next row when that row would
already put the prefix at or above the top of the gap. It uses
exact rationals and does not cap the number of terminals or
replace a full prime power by its base.

For a pure gap $[L,U)$ and a fixed $s$, the open interval
$(s K(D)L,sU)$ excludes large $k$. The factor
$(1+2^{-a})(1+1/y)$ tends to one uniformly as $k\to\infty$.
Values $W<s$ exclude that case as well. For $e\ge10$, a gap
gives $(K(D)(1+3^{-10})L,U)$, and $W>K(D)R$ is also excluded.
Intersecting these four sets at the common inflation bound
$10000/9999$ gives the stated intervals. Each strict margin
gives an effective bound on $k$ using $a\ge k$ and $y\ge2k+1$.

Run `python3 erdos1052-full-primary-split-intervals.py --list`
from this directory for the exact interval endpoints.

## Finiteness for prime split transfer in the certified intervals

Write $a=km$ with $m$ odd and fix a prime transfer $D=q$.
The [layer count](erdos1052-split-transfer-layers.md) already
bounds $\Omega(m)$ at fixed $q$. In fact $\Omega(q)=1$ gives
$\omega(m)\le4$ and $\Omega(m)\le22$. Thus it is enough to bound
the largest prime factor $\ell$ of $m$ in each fixed dyadic part.

For $q\ge10000$, if $k=1$ the binary seed itself pays the full nonsplit $3^e$,
and no odd binary row is $2\bmod3$. The interval proof applies
with the same cases for $e$ and without an exceptional root $y$.
The only vanishing correction is $2^{-a}$. Each certified open
interval therefore gives an effective bound on odd $a$ as well.
If $k=2$, the [pure negative Sophie Germain half exclusion](erdos1052-small-split-transfer.md#a-bound-for-prime-transfer-at-twice-an-odd-exponent)
already bounds $m$ at every fixed prime transfer.

### Fixed dyadic part at least eight, for primes at least 23

Let $k\ge8$ be fixed and suppose $\ell$ grows. The layer $d=\ell$
is eventually uncorrected. It can lose a copy only when $\ell$
is a seed prime in $2^k+1$, and can gain copies only from a moving
prime $r$ with primitive index $\ell$, which would force $r>\ell$
and $r\mid m$. Both are impossible for sufficiently large $\ell$.
This negative layer has $B=k$. The full-primary congruences in
the [consecutive negative-layer test](erdos1052-split-transfer-layers.md#consecutive-negative-layers-at-full-prime-powers)
already exclude a pure layer at this particular scale. If
$k=2^t$ with $t$ odd then $k\equiv2\bmod3$. If $t$ is even then
$k\equiv1$ or $4\bmod5$. Thus the layer spends the sole transfer
unit. For $\ell>q$ it cannot spend it as a direct copy of $q$:
neither the primitive index of $q$ nor one of its imprimitive
indices can equal this prime $\ell$. Hence the binary seed is
made entirely of nonsplit roots.

The same forced row $3^e$ and unique seed root $y$ exist as
above. Every seed prime $p$ satisfies $p\equiv1\bmod 2k$ and
therefore $p\equiv1\bmod8$. This makes 2 a quadratic residue
modulo $p$, so its order divides $(p-1)/2$ and $p\ge4k+1$.
Thus $y\ge4k+1\ge33$. If $e\ge2$, deleting charged paths
bounds the binary odd abundance by $K(q)R$. If $e=1$, also
remove $y$ and row 3. The remaining pure full-primary forest
omits base 3, with abundance strictly below $1382/1000$ by
the replay's gap $[1382/1000,2)$. In both cases the full binary
odd abundance is below $512/257$, since
$$
 K(q)R<\frac{512}{257},\qquad
 \frac43\frac{34}{33}\frac{1382}{1000}K(q)<\frac{512}{257}.
$$
Thus any uncorrected positive layer must transfer, since if it
were pure its abundance would be at least $2/(1+2^{-k})\ge512/257$.
The initial layer cannot transfer, because $d=\ell$ has already
spent the only unit. It must therefore be corrected, so some
nonsplit seed prime $p\mid2^k+1$ divides $m$. Now $d=\ell p$ has
positive sign and is uncorrected for sufficiently large $\ell$.
A gained copy would require an overlap prime larger than $\ell$.
A lost copy of $p$ would require its primitive index to be
$\ell$, impossible for $p<\ell$, and a lost copy of $\ell$
would require $\ell\mid2^{kp}+1$. Since $p$ lies in the fixed
finite factor set of $2^k+1$, this last condition also fails for
sufficiently large $\ell$. This layer would need a second unit,
contradicting $D=q$. For example, the argument bounds $\ell$
by $\max(q,2^{k(2^k+1)}+1)$ for each fixed $k\ge8$.

### Dyadic part four, for primes at least 23

Here $17\mid2^a+1$. It is a nonsplit seed prime, since the transfer
is $q\ge23$, and its full exponent is $1+v_{17}(m)$. Exponents
one, two and three are impossible. The respective forced chains
are:

- $17\to9\to5$, after which $5+1$ supplies another copy at 3.
- $289\to\{5,29\}$, after which $29+1$ supplies another copy at 5.
- $4913\to\{27,7,13\}$, after which $13+1$ supplies another copy at 7.

All three collisions are at primes other than $q$, so they cannot
occur in the binary group. Thus $17^3\mid m$. If the largest
prime $\ell\mid m$ grows, the three indices $\ell17^j$ with
$1\le j\le3$ are eventually uncorrected positive layers. As above,
no gain can come from an overlap prime larger than $\ell$.
A loss at 17 would require a primitive index divisible by
$\ell$, and a loss at $\ell$ would require it to divide one of
the fixed numbers $2^{4\cdot17^j}+1$. At most one of the three
layers can transfer. Each pure one has abundance at least
$32/17$, so two of them exceed the entire budget. In particular
$\ell\le2^{4\cdot17^3}+1$ in this phase.

The mantissa intervals bound $k$, and the preceding arguments
cover all fixed values of $k$. The bounded-binary-exponent
[finiteness theorem on Left to Solve](https://lefttosolve.com/p/Erdos1052.erdos_1052.R3.H1)
then gives finiteness at every fixed prime transfer in the
certified intervals. This does not bound the transfer across
all unitary perfect numbers.

## A separate test at odd exponents

For every fixed split prime transfer $q\neq3$, an unbounded
sequence with odd $a$ requires $q\equiv2\bmod3$ and requires the
mantissa of $3q$ to avoid the interiors of the certified gaps
omitting base 3. To see this, take the largest odd prime $\ell$
to infinity, using the multiplicity bound. At $k=1$, its layer
is uncorrected, and the full nonsplit row $3^e$ lies in the
initial layer. If the $\ell$ layer had no transfer, its pure
abundance would be $(3/2)/(1+2^{-\ell})$, inside the certified
gap $[1382/1000,2)$ for large $\ell$. Hence it spends the sole
unit of $q$, and the unit is not direct for $\ell>q$.

Every prime dividing this layer is $1$ or $3\bmod8$ by the
quadratic character of 2 and the fact that its order has dyadic
part 2. The same holds for the full roots. The layer input
$(2^\ell+1)/3$ is $3\bmod8$, so one root $y$ is $3\bmod8$ and
has dyadic cost two. It is $1\bmod3$, like all odd binary rows
apart from $3^e$, since that receiver is already paid by the
seed. Its children are $1\bmod3$ too. The odd part of $y+1$
is $2\bmod3$, forcing the unit of $q$ to come from $y$ and
forcing $q\equiv2\bmod3$. Removing $y>2\ell$ leaves a pure
forest omitting base 3. For large $\ell$ its abundance tends
to the mantissa of $3q$: before deletion it is
$3q\cdot2^{C_\ell-\ell}/(1+2^{-\ell})$, and the requirement
that it lie in $(1,2)$ eventually fixes $C_\ell-\ell$.
The certified gaps give the assertion. This provides additional
odd-exponent exclusions outside the intervals for $q$ itself.
