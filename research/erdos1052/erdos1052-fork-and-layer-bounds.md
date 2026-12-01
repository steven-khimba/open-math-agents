# Explicit fork bounds and unrestricted layer restrictions

## A short trunk with two terminal primes

Suppose the binary forest is a single tree with two terminals. Let its
fork have immediate children \(x,y\). Below the fork there are two
unary paths, with combined abundance \(B/(xy)\), where \(B\) is the
product of their terminal successors and their edge multipliers.
Treat \(xy\) as the first head of a spine, followed by the fork node
and then the actual trunk up to the seed root \(P\). Each step is
\(p'=2^bc\,p-1\), including the fork step from the abstract head
\(xy\). Here \(c\) is the odd return factor on that step. Put
\(T=D/2^{\lfloor\log_2D\rfloor}\) and scale the initial reference
\(B/T\) by the successive multipliers. Subtract the current reference
from the current head to give the error \(E\).

The exact abundance and seed balances give \(E=1/D_0\) at the root,
where \(D_0P=2^a+1\). Backwards every step obeys
\[
 E_{\rm lower}=\frac{E_{\rm upper}+1}{2^bc}.
\]
Thus \(0<E\le1\). The reduced denominator is exactly the part of
\(D\) left after the odd factors below the current head have been
spent. This follows because the reference is an integer times
\(2^{\lfloor\log_2D\rfloor}/D\), and the odd part spent so far divides
\(D\). The numerator in lowest terms is odd. At the abstract head,
writing \(E=k/d\), the exact relation is
\[
 dxy=2^{a-S}+k,\qquad d\mid D,\qquad 0<k\le d,
\]
where \(S\) is the total dyadic cost through the fork and trunk.
The dyadic balance subtracts this cost from \(a\) because the initial
reference uses only the dyadic multipliers below the fork plus
\(2^{\lfloor\log_2D\rfloor}\).

The possible errors can be enumerated backwards from \((1,D_0)\).
At a state \((k,d)\), choose \(c\) with \(cd\mid D\), put
\(b=v_2(k+d)\), and take the new state
\(((k+d)/2^b,cd)\), discarding a fraction that is not reduced. For
non-Wieferich support, the [pure-run transport](erdos1052-one-terminal-chain.md#an-explicit-one-terminal-bound-uniform-in-the-transfer)
bounds the total cost while denominators are nontrivial by
\(O(D^2)\), or \(O(D)\) if the support is fixed. The first head
\(xy\) also avoids divisibility by each repeated base, since both
children are simple, so it can be used as the starting residue of a
pure run. Any charged edge has multiplier at most \(2d\), and reduces
the denominator by a factor at least 3 in the forward direction.

An error of 1 can continue only by pure unit-cost steps. In that case
\(D_0=1\) and the root is the Fermat prime \(2^a+1\). For \(a\ge4\),
a last unary step of cost one is impossible: its child would be
\(2^{a-1}+1\), composite and divisible by 3. If the last step is the
fork itself, the children have product \(2^{a-1}+1\), so one is the
simple terminal 3. Thus there is at most one unit-cost step after
the error first equals 1, and that exception requires the fork at
the root. The same \(O(D^2)\) or fixed-support \(O(D)\) bound holds
for the full trunk including the fork.

## Explicit bounds for the terminals

Here is a quantitative gap for a unary path with odd return product
at most \(D\) in the divisibility sense. Use target \(T\) above.
At a prefix with head \(p\), let \(E=p-B_p/T\), where its abundance
is \(A=B_p/p\). The numerator of \(E\) is odd in lowest terms and
its denominator divides \(D\). In particular \(E=0\) is impossible.
If the initial prime exceeds \(4D+3\), the whole path has abundance
at most \((p+1)/(p-1)<1+1/(2D)\), whereas \(T\ge1+1/D\).

For bounded initial prime, let \(H\) bound the largest head that a
prefix can reach while all its errors are in \((0,1]\). Such an
explicit bound follows from the same pure-run proof. Up to the first
error equal to 1, take
\[
 X=(4D+3)D\,2^{2D^2+c\lceil\log_2(2D)\rceil},
 \qquad c=\lfloor\log_3D\rfloor,
\]
for non-Wieferich support. This multiplies the initial prime by the
maximum cumulative odd return and the dyadic cost bound. For fixed
non-Wieferich support replace \(2D^2\) by \(\lceil3r_{\max}D/2\rceil\).
An unconditional choice for \(X\) is \(X_{c+1}\), where
\(X_0=4D+3\) and \(X_{i+1}=2D X_i2^{D(X_i+1)}\), from the affine
permutation modulo the starting simple prime. If the error reaches
1, all further steps in the good region are pure and cost one.
The map \(p\mapsto2p-1\) recurs modulo its starting prime in at
most that many steps, so \(H=X2^X\) is sufficient. When the path's
return is a proper divisor of \(D\), its denominator cannot become
1, and \(H=X\) suffices.

The final abundance stays at distance at least
\[
 \eta=\frac{1}{D(4DH+1)}
\]
from \(T\). To see this, stop at the first error outside \((0,1]\).
For \(E\le-1/D\) the prefix overshoots \(T\) by at least \(T/(Dp)\).
For \(E\ge1+1/D\), even the extremal remaining path can multiply its
current abundance only by \(p/(p-1)\). Its total abundance is thus
at most \(T(1-(E-1)/(p-1))\). Either estimate supplies the gap if
\(p\le4DH+1\). A step from a good head \(q\le H\) to \(p>4Dq+1\)
also stays below \(T\) by at least \(T/(2Dq)\), since before the
step the missing abundance is at least \(T/(Dq)\), and the tail
starting at \(p\) multiplies the prefix by at most \((p+1)/(p-1)\).
Stopping while still good leaves a gap at least \(T/(DH)\).

In a two-terminal solution choose the unary path starting at the
smaller terminal, stopping below the fork if there is one. Its
abundance is below \(T\). In the fork case it uses a proper divisor
of \(D\) for \(a\ge4\): otherwise the abstract head would already
have error 1, forcing the root-fork exception described above.
In that exception the chosen path is the terminal 3 itself, with
no odd return. Thus use \(H=X\) for the single-root fork case,
and the general \(H\) for disjoint unary paths. If the other terminal
is \(q\), assign the fork and trunk to its path. The whole forest has
abundance at most \((T-\eta)(q+1)/(q-1)\). If
\(2^{-a}\le\eta/(2T)\), its actual abundance is at least
\(T-\eta/2\), giving \(q\le1+4T/\eta\). Otherwise the whole seed
and every simple descendant are at most \(2^a+1<1+2T/\eta\).
This proves an explicit bound for both terminals with arbitrary
transfer. For a fork and non-Wieferich support the terminal bound
is \(2^{O(D^2)}\), improving to \(2^{O(D)}\) with fixed support.
The two arm lengths still require a separate argument.

## Lower bounds and congruences for the fork children

Remove the arm whose head is \(x\), with abundance
\(A_x=2^{C_x}G_x/x\). Keep the other arm, the fork and the trunk as
one path, absorbing \(x\) into the odd multiplier at the fork.
The retained path has abundance \((T/A_x)/(1+2^{-a})\). Begin its
error recurrence with an abstract head 1 immediately before its
terminal; the terminal successor is then the first multiplier.
The target is \(T/A_x\), so the initial error denominator is
\[
 d_* = Dx/G_x.
\]
All subsequent odd multipliers divide the remaining denominator,
since the only added factor is \(x\) at the fork. The denominator
shrinks at each charged step and its primes are repeated bases or
\(x\), all unavailable as simple vertices on the retained path.
The error at the seed root is again \(1/D_0\). Before that root the
error cannot equal 1 for \(a\ge4\): a final unit-cost unary edge
would give a composite child under the Fermat seed, and a final
fork step absorbs \(x\) so cannot be pure.

When \(x\) and all primes of \(D\) are non-Wieferich, the pure-run
transport applies to this denominator. Write \(R_*\) for the largest
prime dividing \(Dx\). The pure dyadic cost is at most
\((3/2)R_*d_*\) and the charged cost is at most
\(\Omega(d_*)\log_2(2d_*)\). Also \(C_x<\log_2(2x)\) since
\(A_x<2\). Adding costs yields the necessary inequality
\[
 a\le \lfloor\log_2D\rfloor+\log_2(2x)
     +(3/2)R_*d_*+\Omega(d_*)\log_2(2d_*).
\]
In particular each non-Wieferich child of a growing fork satisfies
\(x\gg\sqrt{a/D}\) at fixed smooth non-Wieferich support. This
argument applies to either choice of arm.

For \(D=3^u\) one can often translate modulo 3 even when the child
is Wieferich. Suppose the fork kernel has denominator \(d=3^h\).
It has \(h>0\) for \(a\ge4\), since 3 is repeated and excludes the
unit-error fork exception. While \(x\) is present in the retained
path denominator, the exponent of 3 there is at least \(h\). If
\(v_3(\operatorname{ord}_x(2))<h\), the order modulo its active
\(3^e x\) has 3-adic valuation \(e-1\). Thus every pure run
translates nontrivially modulo 3. It lasts fewer than two periods,
each of length at most \(2d_i/3\) for active denominator \(d_i\).
Once \(x\) is absorbed the same holds with a power of 3 alone.
The geometric sum of denominators gives
\[
 a\le 2Dx/G_x+O((\log(Dx))^2+\log x).
\]
If neither arm satisfies the criterion, then both children are 1
modulo \(3^h\), since their orders divide \(x-1,y-1\). In place of
the linear lower bound, the kernel then gives the exact constraint
\[
 2^{a-S}+k\equiv3^h\pmod {3^{2h}}.
\]
This determines \(a-S\) modulo \(2\cdot3^{2h-1}\), because 2 has
that order modulo \(3^{2h}\) and \(3\nmid k\).

## Removing a numerator-one fork trunk

If the kernel numerator is \(k=1\), put \(n=a-S\). The seed
identity becomes \(2^n+1=dxy\). Remove the entire trunk including
the fork and use exponent \(n\) in place of \(a\). The two child
arms then have roots \(x,y\) directly supplied by this new seed.
The new direct factor \(d\) replaces exactly the old direct factor
and the odd return from the removed trunk, since the denominator
below the fork is precisely that part of \(D\). The binary
2-adic cost drops by \(S\), so both balances are preserved and
we get a unitary perfect number with the same repeated core and
binary transfer, now with two disjoint arms.

For fixed \(D=3^u\) and a growing family this implies \(d=3\) and
\(n\) an odd prime. Indeed \(d>1\) and \(n\) is odd. The
[two-terminal classification for powers of 3](erdos1052-one-terminal-chain.md#transfers-that-are-powers-of-3)
forces the resulting odd exponent to be prime in an unbounded
sequence. Then LTE gives \(v_3(2^n+1)=1\) once \(n>3\). In the
case \(d=3\) the numerator is necessarily 1, and more generally
\(3\nmid n\) follows immediately from the seed identity since
neither child is 3. Each child then has order dividing \(2n\),
so both satisfy the linear lower bound without a Wieferich
assumption. The already verified finiteness of the disjoint case
for \(3^u\) through \(u=5000\) therefore excludes these numerator-one
fork trunks in the same range.

There is a related filter for perfect-power numerators. Fix a
kernel \(d=3^h\), \(k=c^t\) with odd \(t\ge3\), and suppose \(t\mid n\).
The factors of \(2^n+c^t\) obtained from the sum of \(t\)-th powers
both grow with \(n\). With only two simple primes available, for
large \(n\) each factor must consist of one child times a power of
3. The first is \(2^{n/t}+c\) and is divisible by 3, since odd
powers preserve residues modulo 3 and the whole product is
divisible by 3. Its child is therefore 2-adically near
\(c/3^\alpha\) with \(1\le\alpha\le h\), to growing precision.
The downward unary reference keeps its active denominator at 3.
It enters \((0,1)\) in bounded time, since each step contracts
the distance above 1 by at least 2 and a nonintegral reference
has denominator bounded by the fixed transfer times \(3^h\).
Once in \((0,1)\), pure periods translate modulo 3; only boundedly
many charged steps and bounded total cost occur. The terminal
would then be bounded, and reversing the edges bounds the child,
a contradiction. Thus such kernels cannot persist with \(t\mid n\).

## One simple seed root at power-of-three transfer

Suppose \(D=3^u\) and the binary forest is a single tree with two
terminals. For large \(a\) its one seed root \(P\) is either
\((2^a+1)/3\) with \(a\) an odd prime, or \(2^a+1\) with \(a\) a
power of two. In fact if \((2^t+1)/3^v\) is a prime outside 3
for large odd \(t\), then \(t\) is prime and \(v=1\). Each layer
at a divisor of \(t\) greater than 1 other than 3 contributes a
primitive prime outside 3. A composite \(t\) has at least two
such divisors except \(t=9\). An even seed has no factor 3;
its one primitive root forces the odd part of the exponent to be 1.

If \(a\) is an odd prime, \(P+1=4(2^{a-2}+1)/3\). A unary
successor would force \(a-2\) prime by the same argument, so
\(a\equiv1\pmod6\), and this edge has cost 2 with no 3 return.
A second unary successor would require \(a-4\) prime even
though \(3\mid a-4\). Thus the fork is at depth zero or one.
In the Fermat case the first cost is 1, and a unary successor
must be \((2^{a-1}+1)/3\) with \(a-1\) prime. A second unary
successor requires \(a-3\) prime and costs 2. A third would
require \(a-5\) prime, impossible since the first unary step
forces \(a\equiv2\pmod6\). The fork is at depth at most two.
The backward error numerator stays 1 in every case: the first
Fermat step starts at denominator 1 and cost 1, and the other
steps up to and including the fork start at denominator 3
and cost 2. The charge at the fork can change the denominator
but leaves this numerator unchanged. Thus every sufficiently
large such tree has the numerator-one peel, with \(S\le5\).
This conclusion holds as \(D\) varies over powers of 3.

Write \(n=a-S\) and \(d=3^h\). The peel gives \(3^hxy=2^n+1\).
As \(x,y\ne3\), we have \(h=1+v_3(n)\). For \(h\ge2\), the
primitive divisor count gives \(\tau(n)\le4\), allowing only
\(n=9,27\) for \(h\ge3\), or \(n=3\ell\) with \(\ell\) prime
for a growing \(n\) at \(h=2\). In that last case the two
children must be \((2^\ell+1)/3\) and
\((2^{2\ell}-2^\ell+1)/3\), by the primitive divisors at
orders \(2\ell,6\ell\). The first child is 2-adically near
\(1/3\) to \(\ell\) bits. Its whole descent is unary and
preserves an active reference denominator at 3. The reference
denominators increase by the charged factors and are at most
\(3D\); pure runs cost at most twice their periods and the
successive denominators sum to at most \(9D/2\). Charged dyadic
costs are \(O((\log D)^2)\), so the entire predicted path costs
\(O(D)\). If this exceeds available precision it already gives
\(\ell=O(D)\). Otherwise the terminal and reversing the
bounded multipliers give \(x\le D2^{O(D)}\), again bounding
\(\ell\) by \(O(D)\). This proves \(a=O(D)\) in the \(h\ge2\)
branch uniformly as the transfer varies.

For \(h=1\), primitive divisors give \(n\) prime or a prime
square. In the odd seed case the fork must be at the root:
a first pure unary step from \(P\equiv1\pmod3\) would give a
child 2 modulo 3, forcing an extra return at the fork. Then
\(a\equiv1\pmod6\) and \(n=a-2\equiv5\pmod6\) is not a square.
In the Fermat case depth zero or one gives \(n=2^s-1\) or
\(2^s-3\), respectively 7 or 5 modulo 8, again excluding a
square. Depth two would give \(n=2^s-5\) divisible by 3,
contrary to \(h=1\). Thus outside the uniform bound \(a=O(D)\),
the only surviving kernels have \(d=3\) and odd prime \(n\).
The odd seed case requires twin primes \(a,a-2\). The Fermat
case requires a Mersenne prime index \(2^s-1\), and at depth
one also prime \(2^s-3\). The two disjoint arms after peeling
remain the same prime-index branch treated by the mantissa
and paired-prefix searches.

## One simple seed root at another prime-power transfer

Fix \(D=q^u\) with \(q\ne3\) and a single binary tree with two
terminals. Odd \(a\) puts simple 3 in the seed, which would have
to be its sole simple root. In that case \(2^a+1=3D_0\) bounds
\(a\) at fixed transfer. For even exponents, the
[two-terminal exponent shape theorem](erdos1052-one-terminal-chain.md#prime-indices-and-powers-of-two)
leaves \(a=k\ell\) with fixed \(k\) and growing odd prime \(\ell\),
or \(a\) a growing power of two. In the first case the initial
layer must be wholly direct, as the growing prime layer already
provides a simple root. Thus \(2^k+1=q^r\). An odd \(r>1\) would
put an odd factor greater than 1 in \((q^r-1)/(q-1)\). An even
\(r\) forces \(q^{r/2}-1,q^{r/2}+1\) to be powers of two
differing by 2, giving \(q=3\). Hence \(q=2^k+1\) is a Fermat
prime.

For a growing power-of-two exponent, all seed primes are simple
since their order exceeds \(q-1\), so the entire seed is a
prime. It supplies simple terminal 3 directly. For large \(a\)
this forces the fork at the root and leaves just one other unary
arm. That arm's abundance tends to \(3T/4\) since the seed root's
abundance tends to 1. This is a fixed dyadic rational. It cannot
be 1, since its odd numerator is \(3q^u\), and it cannot be below
1 as an abundance limit. The unary gap excludes this branch.
Thus this single-fork family is finite at fixed \(q^u\) for any
\(q\ne3\) that is not a Fermat prime. For Fermat-prime support,
only the \(a=k\ell\) branch remains.

## Pure binary layers without a terminal cap

The [pure-forest certificate](erdos1052-pure-forest-gap.py) gives
abundance strictly below \(2-1/(20\,000\,000\,000)\) for such forests.
A pure initial layer has abundance \(2^{k+1}/(2^k+1)\), so it cannot
have \(k\ge64\). For the powers \(k=4,8,16,32\) there are direct
contradictions. The primes 17 and 65537 have successors divisible by
\(3^2\). The prime 257 supplies both 3 and 43, while 43 supplies 11
and 11 supplies 3. Finally 641 divides \(2^{32}+1\) and supplies 107,
whose successor is divisible by \(3^2\). Pure branches cannot supply
a simple prime twice, or send anything to a repeated base. This leaves
only \(k=1,2\), whose initial layers each contain 3. In particular with
transfer \(3^u\), \(u>0\), the initial layer is always charged.

The [pure prime-index gap replay](erdos1052-pure-prime-layer-gap.py)
checks the intervals \([V-2^{-80},V+2^{-80})\) at \(V=1+2^{-k}\)
for \(k=1,2,4\). It sets no terminal bound. It grows finite prefixes
from smallest to largest prime and reuses the pure-forest enumerator.
For a prefix with \(j\) roots, if all omitted primes exceed \(H\),
the log tail through the visible roots is at most \(2j/H\). A
remaining terminal must be a Mersenne prime. Summing the upper
bounds \(2/(2^b-2)\) over all exponents with \(2^b-1>H\) gives at
most \(8/H\). These bounds give a finite next-prime horizon. A
prefix at or above the upper endpoint cannot later reenter the
interval. The search exhausts 34, 14 and 9 states respectively.
A pure prime-index layer has abundance
\((1+2^{-k})/(1+2^{-k\ell})\), so these gaps apply when
\(k\ell\ge82\). For \(k\ge8\) the existing
[negative-layer test](erdos1052-compressed-suppliers.md#consecutive-pure-layers-of-prime-power-index)
rejects a pure prime-index layer already, without limiting its
terminal count. Therefore sufficiently large prime-index layers
always receive positive transfer.

```sh
python3 erdos1052-pure-prime-layer-gap.py
```

## Pairing layers without a terminal cap

Say an odd transfer \(D>1\) has an admissible factorisation if
\(D=\prod_i D_i\) with \(D_i>1\) and
\[
 \sum_i\lfloor\log_2D_i\rfloor=\lfloor\log_2D\rfloor.
\]
Let \(G(D)\) be the maximum possible number of factors. It is finite,
since each factor spends at least one unit of \(\Omega(D)\). It can be computed recursively over proper divisors \(d\) for which
\(\lfloor\log_2d\rfloor+\lfloor\log_2(D/d)\rfloor=\lfloor\log_2D\rfloor\),
by maximizing \(G(d)+G(D/d)\) and allowing the unsplit value 1.
For \(D=3^u\), \(G(D)=1\) exactly when \(\{u\log_2 3\}\) is a new
record minimum. Indeed a two-factor split exists exactly when some
\(0<n<u\) has \(\{n\log_2 3\}<\{u\log_2 3\}\), and any partition
with more than two factors can first be grouped into two. Primes
and transfers whose mantissa is a record minimum across their
proper divisors are further examples with \(G(D)=1\).

Fix \(D\). When \(k\) stays bounded, use the decomposition
\(m=d\prod_i\ell_i^{v_i}\) from the
[growing-layer profile](erdos1052-five-six-terminal-layers.md#terminal-bounds-without-fixing-a-particular-transfer).
At each \(c\mid d\), pair the layers with growing exponents in
\(\{0,1\}\) by toggling one specified growing prime. The two normalized
cyclotomic factors have reciprocal limits, with opposite powers
of \(F_c/2^{k\varphi(c)}\). Thus the limiting abundance of the pair
is the mantissa of the product of its two transfers. This product
must exceed 1: if both layers were pure their individual limiting
abundances would be dyadic multiples of opposite powers of the
same non-dyadic factor, so neither could equal 1 and their product
would be at least 2. Hence every pair uses a positive factor of
\(D\). For each remaining layer at least one growing exponent is
at least 2, making its normalized cyclotomic factor tend to 1.
A charged such layer supplies its own mantissa factor, and a pure
one contributes limit 1. The dyadic offsets can be taken constant
along a subsequence because all abundances are between 1 and 2, the
transfer factors are divisors of fixed \(D\), and the normalized
cyclotomic factors have finite positive limits.

All transfer factors have now been counted. The product of the
limiting group abundances is exactly the mantissa of \(D\), hence
this is an admissible factorisation. In particular
\[
 \tau(d)2^{r-1} +
 \#\{\text{charged layers with a growing exponent at least 2}\}
 \le G(D).
\]
For growing \(k\) every layer's normalized factor tends to 1 uniformly,
since \(D\) bounds the number of divisor layers and the individual
Möbius factors differ from 1 by \(O(2^{-k})\). Here the number of
charged layers is at most \(G(D)\). These
conclusions hold without a terminal cap.

If \(G(D)=1\), the consequences are particularly direct. At fixed
\(k\) there is one growing prime \(\ell\), no stable factor, and
all powers above the first layer are pure. Two consecutive such
layers are impossible, so \(m=\ell\) or \(\ell^2\), with pure top
layer in the latter case. If \(k=1\), that top layer cannot be
pure since its reduced exponent is odd. For growing \(k\), the
initial layer is charged and any prime-index layer would also
need a charge, forcing \(m=1\). In the fixed-\(k\) case with
prime transfer, the growing prime-index layer must be charged
and uses the whole transfer, so the initial layer is pure and
\(k=1\) or \(2\). Thus for any fixed prime transfer the possible
unbounded exponent shapes, without a terminal cap, are powers
of two, \(\ell\), \(2\ell\), and \(2\ell^2\), the last with pure top
layer. The general shape result also applies to infinitely many
fixed powers \(3^u\), including \(u=2,7,12,53\), independently of
the number of binary terminals.


## Uniform abundance caps with arbitrary odd return

There is a direct search that does not bound the odd transfer at all.
Reserve a set of primes known to be repeated, and let every odd
multiplier outside the ordinary children vary freely. For a prefix
with current roots and product \(J\) of all its simple primes, choose
a subset of roots as the children of the next prime \(p\) and put
\(C\) equal to their product. Enumerate \(p=2mC-1\) and require
\(\gcd(m,J)=1\): a copy of an earlier simple prime is forbidden
in the multiplier, even if it is also a chosen child. Every actual
forest is included because a simple child is always smaller than
its parent and never has two suppliers. A prime in the reserved
set is never a candidate vertex. The empty child set starts a new
terminal if the cap allows it.

The [arbitrary-return certificate](erdos1052-arbitrary-transfer-cap.py)
uses the [same tail horizon](erdos1052-one-terminal-chain.md#an-exact-gap-for-forests-with-forks)
as the fixed-transfer search. Each remaining vertex lies on an
upward path starting at a visible root or an unused terminal, so
if the first omitted vertex is at least \(x\), the remaining
abundance is at most \(((x+1)/(x-1))^L\) for that number \(L\) of
paths. This gives a finite range for \(p\) when testing whether the
forest can reach a fixed cap. The exact replay exhausts these
cases, proving strict upper bounds:

| Required repeated primes | Two binary terminals | Three binary terminals |
| --- | ---: | ---: |
| 3 | \(1639/1000\) | \(3673/2000\) |
| 3, 5 | \(143/100\) | \(81/50\) |
| 3, 5, 7 | \(123/100\) | \(7/5\) |

If \(U\) is the corresponding bound and the transfer mantissa
\(T=D/2^{\lfloor\log_2D\rfloor}\) exceeds \(U\), then
\(2^a<U/(T-U)\). This holds uniformly over varying transfers in
any mantissa interval bounded away from \(U\). The repeated bases
may include any additional primes.

```sh
python3 erdos1052-arbitrary-transfer-cap.py
```

## Further restrictions at prime transfer

Let the fixed binary transfer be an odd prime \(q\) and write
\(T_q=q/2^{\lfloor\log_2 q\rfloor}\). In the non-Fermat shapes
above, the pure initial layer is terminal \(3\) for \(a=\ell\),
of abundance \(4/3\), and is the chain \(5\to3\) for
\(a=2\ell,2\ell^2\), of abundance \(8/5\). In each case the
growing prime-index layer must be charged, so the limiting
abundance of that layer is greater than 1. Consequently
\(T_q>4/3\) in the first case and \(T_q>8/5\) in the others.
The fixed simple primes in the initial layer cannot be repeated
bases, ruling out \(q=3\) in the first case and \(q=3,5\) in
the others. For sufficiently large \(\ell\), \(q\) is not a direct
factor of the growing layer, since a fixed prime cannot have
growing order. Hence the prime-index layer assigns its one unit
of return at \(q\) to a single simple successor.

The fixed simple 3 already has its supplier. Thus any repeated
base \(r\equiv2\pmod3\) has even exponent, and all simple vertices
outside that fixed chain avoid residue 2 modulo 3. In the two
shapes with \(k=2\), 5 also has its supplier. Each repeated base
therefore satisfies \(r^{e_r}\not\equiv-1\pmod5\), giving even
\(e_r\) for \(r\equiv4\pmod5\) and excluding \(e_r\equiv2\pmod4\)
for \(r\equiv2,3\pmod5\). For \(a=\ell\), the growing seed
factor \((2^\ell+1)/3\) must be 1 modulo 3 since its roots all
are. This forces \(\ell\equiv1\pmod6\) for \(\ell>3\).

For \(a=2\ell^2\) the top layer is pure. Its reduced exponent
is \(2\ell\), so the [negative-layer test](erdos1052-compressed-suppliers.md#consecutive-pure-layers-of-prime-power-index)
forces both \(2^{2\ell+1}-1\) and \(2^{2\ell+2}-3\) to be prime.
The first forces \(2\ell+1\) prime, so \(\ell\equiv5\pmod6\)
and \(\ell\not\equiv2\pmod5\) for \(\ell>5\). The second
excludes \(\ell\equiv3\pmod5\) by divisibility by 11.
This leaves \(\ell\equiv11,29\pmod{30}\) and simultaneous
primality of all four numbers. Finally, any Mersenne prime
transfer is already covered by the [squarefree replacement](erdos1052-compressed-suppliers.md#replacing-groups-by-simple-mersenne-primes),
which leaves only 90 in that branch.
