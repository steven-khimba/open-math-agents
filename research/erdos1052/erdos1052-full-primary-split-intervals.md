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

In fact every sufficiently large odd $a$ at fixed prime split
transfer is itself prime. If $W<4/3$, the mantissa of $3q$ is
$3W/2>W$, so the charged $\ell$ layer already exceeds the budget
for large $\ell$. Equality $W=4/3$ is impossible. Otherwise that
layer has exact abundance $(3W/4)/(1+2^{-\ell})$ eventually.
If $3\mid a$, the positive layer at $3\ell$ is uncorrected for
large $\ell$. A loss at 3 would require primitive index $\ell$,
and a loss at $\ell$ would require it to divide $2^3+1$.
A gain would come from a prime larger than $\ell$. Since it
cannot transfer, its abundance is at least $4/3$. The initial
layer includes $3^e$ with $e\le23$, so these three layers together
eventually exceed $W$. Therefore $3\nmid a$ and the initial
layer consists solely of simple 3, with abundance $4/3$.

The product of all layer abundances other than those at 1 and
$\ell$ is now $(1+2^{-\ell})/(1+2^{-a})$. If another prime
$p\mid a$ exists, the pure layer at $p$ has input greater than
one and below $2^\ell$ for sufficiently large $\ell$. Without
gains its input is less than $2^p$. If it gains copies, the
overlap prime supplying them has primitive index $p$, hence is
at least $2p+1$ and at most $\ell$. So $p<\ell/2$. All such gains
multiply its input by at most $\ell^{22}$ by the multiplicity
bound, and $2^{\ell/2}\ell^{22}<2^\ell$ eventually. It cannot
lose a copy, since $p\ne3$ and $2^1+1=3$. The layer has a full
root at most its input, forcing abundance strictly above
$1+2^{-\ell}$. This contradicts the combined allowance. Hence
$a=\ell^j$. If $j\ge2$ then the uncorrected layer $\ell^2$ is
pure at odd negative scale $B=\ell$. The
[odd-scale terminal bound](erdos1052-split-transfer-layers.md#consecutive-negative-layers-at-full-prime-powers)
excludes this for large $\ell$, so $j=1$.
Also $(2^\ell+1)/3\equiv\ell\bmod3$ by the binomial expansion
modulo 9. Its entire seed belongs to nonsplit roots that are
$1\bmod3$, so $\ell\equiv1\bmod6$.

For every fixed prime transfer $q\le1048577$ the argument and
the optional `--odd-census` replay give a bound on odd $a$.
The small-transfer classification handles $q\le113$. Of the
other prime transfers, the preceding criteria and coarse gaps
leave 8,795 pointwise targets $T=M(3q)$. For each of these the
replay verifies a half-open gap $[T-2^{-b},T)$ with bases 3
and $q$ unavailable. The exact pure remainder at large prime
$\ell$ is $T/((1+2^{-\ell})(1+1/y))$, with $y>2\ell$. It lies
in that gap for $\ell\ge2^b$. The pointwise verifier allows a
horizon of $10^{18}$, within the deterministic range of the
primality test. It uses only odd successor costs, since pure
rows and their available children are all $1\bmod3$.

A large odd prime exponent needs at least two seed roots besides
3. If the sole other full root is $y=(2^a+1)/3$, it is the
charged root and has dyadic cost two by the mod-8 argument.
Delete it and replace $2^a$ by $2^{a-2}$. The new seed
$2^{a-2}+1=3(y+1)/4$ supplies the old row 3 and the full odd
output of $y$, and the identity
$(1+2^{-a})(1+1/y)=1+2^{-(a-2)}$ preserves the total
abundance. The resulting solution has the same genuine split
transfer $q$, now paid directly by the binary row. The other
supplier to $q$ survives in the residual, since the original
binary transfer had just one unit. For large odd exponents at
fixed prime transfer the largest layer spends that unit through
a root, as proved above. This rules out the new direct payment
at the large odd exponent $a-2$.

## The odd part at growing dyadic phase

At a fixed prime transfer $q$, for sufficiently large $k$ the
only possible odd parts are $m=1$ and $m=p^u$ with a nonsplit
prime $p\mid2^k+1$ and $1\le u\le4$. Indeed each uncorrected
squarefree index needs a transfer by the
[high-phase residue and positive-layer bounds](erdos1052-split-transfer-layers.md#consequences-at-fixed-split-transfer).
There are at most $2\omega(m)$ corrected squarefree indices.
With a single transfer unit, $2^{\omega(m)}\le1+2\omega(m)$,
giving at most two distinct odd primes.

If $m=p^u$, there must be overlap at $p$, since otherwise indices
1 and $p$ are both uncorrected. The initial layer gains the copies
of $p$ that the higher layers lose. Apart from the first
prime-power index and at most one charged index, every such
layer is pure and stripped. At most two of those can occur by
the [Mersenne terminal bound](erdos1052-split-transfer-layers.md#the-remaining-overlap-primes).
Hence $u\le4$.

Suppose instead $m=p^u r^v$, $p<r$. At least three of the four
squarefree indices must be corrected. Both primes must overlap.
The primitive index of $p$ must be 1, since it is coprime to
$p$ and less than $p$. That of $r$ must be either 1 or $p$,
since higher powers of $p$ produce no squarefree correction.
If both have primitive index 1, every mixed index is positive
and uncorrected. They all require transfer, so $uv=1$ and the
unique charged index is $pr$. If $r$ has primitive index $p$,
the uncorrected negative layers $r^j$ all require transfer, so
$v=1$ and the charged index is $r$. An index $p^i r$ for $i\ge2$
would be positive and uncorrected, hence $u=1$ in this case
as well.

Put $x=2^k$. In both cases group the pure layers together.
All overlap corrections are internal to that union. If the
charged index is $r$, the product of the pure inputs is
$(x^{pr}+1)/F_r$. Relative to its leading power of $x$ it equals
$(1+x^{-pr})(1+x^{-1})/(1+x^{-r})$, in $(1,1+x^{-1})$.
Its pure abundance is at least $2/(1+x^{-1})$, above the fixed
mantissa $W$ eventually. If the charged index is $pr$, the pure
union has input $F_1F_pF_r$, whose normalized value is
$(1+x^{-p})(1+x^{-r})/(1+x^{-1})$ in $(1/2,1)$. The pure
abundance is therefore $(1+x^{-1})/((1+x^{-p})(1+x^{-r}))$.
Its logarithm lies between $\log(1+1/x)-2/x^3$ and
$\log(1+1/x)$. The negative-layer terminal test applies to
this union because it uses only that log window and pure
full-primary closure. At $B=k$, a power of two at least 8,
the congruences exclude it as above. Thus neither two-prime
shape survives at growing $k$.

## The prime Fermat seed

At fixed prime transfer and sufficiently large dyadic part $k$,
a prime initial Fermat factor $p=2^k+1$ already forces $m=1$.
Write $x=2^k$. Its corrected input is $(x+1)^e$, where
$e=1+v_p(m)\le23$. If pure, its abundance would be at least
$2/(1+x^{-1})^{23}$, eventually above the fixed mantissa.
Thus the initial layer spends the sole transfer unit. If $m>1$,
the high-phase shape above forces $m=p^u$, as $p$ is the only
candidate overlap prime in $2^k+1$.

The first $p$-layer loses one copy of $p$ and gains none. Its
input is $(x^p+1)/(x+1)^2$, so if pure its abundance is exactly
$(1+x^{-1})^2/(1+x^{-p})$. Each terminal exceeds $x/2-1$,
whose abundance would already exceed the whole layer's.
The Mersenne value $x-1$ cannot be prime because $k$ is even.
All terminal exponents are then odd and at least $k+1$, giving
total relative path deficit at most $4/(3x)$. But the required
deficit is $(2/x+x^{-2}-x^{-p})/(1+x^{-1})^2>4/(3x)$
for $x\ge16$. This first layer would need a second unit.

Suppose $a=2^t$, $t$ is even, $y=2^{2^t}+1$ is prime, and
the prime split transfer $q>1033$ has no direct seed payment.
This configuration is impossible. The no-direct condition
is automatic for sufficiently large $t$ at fixed $q$.
It also means that every large binary seed with just one full
root belongs to the prime Fermat case. Indeed a proper odd
prime power cannot equal $2^a+1$: an odd exponent greater
than one leaves an odd geometric factor in $p^e-1$, and an
even exponent gives two powers of two differing by two,
forcing $p^e=9$.

The successor of $y$ is $2(2^M+1)$ with $M=2^t-1$ odd.
It pays a nonsplit full row at 3. Its exponent is
$1+v_3(M)=2+v_3(t)$. If $3\nmid t$ then the row is 9,
whose successor gives 5 and hence a second payment at 3.
Thus $3\mid t$. This implies $7\mid M$. At 43 the order
of 2 is 14 and $v_{43}(2^7+1)=1$. If $14\nmid t$ then
$43\nmid M$ and lifting forces the full row 43. The chain
$43\to11\to3$ gives a second payment to 3, so $14\mid t$.

Now $129\mid M$, since the order of 2 modulo 129 is 14.
The order modulo 1033 is 258 and $v_{1033}(2^{129}+1)=1$.
Unless $258\mid t$, lifting gives the full row 1033. Its
successor pays 47, which pays a second 3. Hence $258\mid t$
and in particular $43\mid t$. In these forced chains all
receivers are below $q$, so they get full payment from
their unique supplier.

Apply the [same cyclotomic allocation](erdos1052-split-transfer-layers.md#paying-each-full-primary-from-its-assigned-layer)
to the odd factor $2^M+1$ of $y+1$. Its descendant forest
has at most one unit to send to $q$. For $\ell=3$ or 43 let
$j=v_\ell(M)$. Lifting gives $j>v_\ell(t)$ in both cases,
so $j\ge2$. A primitive prime $r$ in the layer $\ell^j$
has order $2\ell^j$, so $r\nmid M=2^t-1$. Thus this layer
cannot gain copies. The top 3-power layer loses one copy
of 3 to the initial layer, and the top 43-power layer
loses none because $43\nmid 2^1+1$.

The corrected top 3-power layer has input $(x^2-x+1)/3$,
where $x=2^{3^{j-1}}\ge8$. This lies between $x^2/4$ and
$x^2/2$. If pure its abundance exceeds $3/2$, contrary
to the pure full-primary bound $R<3/2$ with row 3 absent.
The top 43-power layer is an uncorrected negative layer
at odd scale $B=43^{j-1}\ge43$. It cannot be pure by the
odd-scale terminal bound. These two disjoint layers each
need a unit to a split prime, contradicting $D=q$.

For odd $t>1$, the same descendant allocation has no overlap:
every prime dividing $2^M+1$ has even base-2 order, so it
cannot divide $M=2^t-1$. Also $3\nmid M$, and the root 3
is simple in the initial layer. For each prime $\ell\mid M$,
consider its top layer $\ell^{v_\ell(M)}$. This is an
uncorrected negative layer. If the exponent is one, its pure
abundance would be $(3/2)/(1+2^{-\ell})\ge16/11$, above $R$
because the layer omits row 3. If the exponent is at least
two then $B=\ell^{v_\ell(M)-1}$ is odd and $x=2^B\ge32$.
All rows exceed $x$, so all terminal Mersenne exponents
are odd and at least $B+2$. The sum of the relative deficits
of their path abundance bounds is at most $2/(3x)$. But
the required relative deficit for a pure layer is
$(1-x^{1-\ell})/(x+1)>2/(3x)$. This is impossible.

Thus each distinct prime of $M$ needs one transfer unit.
It follows that $M$ is an odd prime power one less than a
power of two, so $M$ is prime. In particular $t$ is prime.
At fixed $q$, a direct payment by $y$ in this layer bounds
$M$ because it would require $\operatorname{ord}_q(2)=2M$.
Otherwise the mod-8 root argument from the odd-exponent
test applies to this layer of $y+1$. It forces its unique
charged root to be $3\bmod8$ and $q\equiv2\bmod3$. Deleting
that root, which exceeds $2M$, leaves a pure abundance tending
to the mantissa of $3q$. The same one-sided gap tests apply.

If the whole noninitial factor $P=(2^M+1)/3$ is itself
prime, this last branch is bounded too. For large $t$,
$P\ne q$, and its residue $3\bmod8$ makes it the charged
row. Its successor is $4(2^S+1)/3$ with $S=M-2$ odd and
$3\nmid S$. In the allocation of $2^S+1$, discard the
initial factor 3. The only possible charge is the direct
factor $q$ from $P+1$. Its valuation is one, so it only
occurs in its primitive layer $d_q=\operatorname{ord}_q(2)/2$.
Let $\ell$ be the largest prime divisor of $S$. Its top
prime-power layer cannot gain from a larger overlap prime
or lose a copy to the initial layer, since $\ell\ne3$.
By the odd-scale or no-3 abundance bounds just used, this
layer cannot be pure. Its index is therefore $d_q$, bounding
the largest prime divisor. Any other prime-power index above
$d_q$ can likewise have no gains or losses, and cannot be
pure. Thus every prime power dividing $S$ is at most $d_q$,
so $S$ divides $\operatorname{lcm}(1,\ldots,d_q)$. A growing
sequence in this branch requires composite $P$.
