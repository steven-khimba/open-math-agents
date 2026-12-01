# An uncapped four-terminal gap at powers of three

Let \(T=3^u\) be the total binary transfer and let
\(W=T/2^{\lfloor\log_2T\rfloor}\). With at most four simple
binary terminals, a unitary perfect number cannot have
\[
 W(1-3^{-u})\ge 1979/1000.
\]
The number of forks, the locations of returns to 3, and their
multiplicities are unrestricted. For example, the condition holds
whenever \(u\ge7\) and \(W\ge99/50\). The exact inequality
excludes a set of exponents of natural density
\(1-\log_2(1979/1000)\).

## The abundance certificate

The [exact replay](erdos1052-four-terminal-three-gap.py) runs the
existing [bounded-terminal search](erdos1052-five-power-unary-gaps.md#the-exact-capped-search)
with terminal cap four, forks enabled, and an unrestricted budget
of returns to 3. Because 3 is repeated, it cannot occur as a simple
vertex. At each finite horizon \(H\), a row that returns \(3^j\)
satisfies \(2\cdot3^j\le H+1\). This bounds the local search
without bounding the return budget of the continuation. The
[horizon with forks](erdos1052-unbounded-return-forests.md#the-horizon-with-forks)
accounts for each visible root and each remaining unseen terminal.
The replay exhausts 428 states and excludes simple forest abundance
in \([1979/1000,2)\).

Write \(a=v_2(n)\). The simple forest abundance is
\(W/(1+2^{-a})\), and the [seed transfer bound](erdos1052-unbounded-five-unary-gaps.md#from-an-abundance-gap-to-nonexistence)
gives \(T\le2^a+1\). Hence the simple forest abundance is at least
\(W(1-1/T)\) and is less than two. This proves the claimed
obstruction. The density follows from equidistribution of
\(\{u\log_2 3\}\): the moving lower threshold tends to
\(1979/1000\), and the distribution of \(W\) is continuous there.

## A wider exclusion with bounded interior transfer

For at most four simple binary terminals, suppose the combined interior
return is at most \(3^k\), where \(k\ge0\). There is no solution
when \(u\ge k+18\) and \(W\ge93/50\). More precisely, for
\(u>k+5\) it suffices to have
\[
 W(1-3^{-u})(1-3^{-\lceil(u-k-5)/4\rceil})\ge3673/2000.
\]
For every fixed \(k\), the exponents meeting this inequality have
natural density \(1-\log_2(3673/2000)\).

For either Fermat prime \(p=3,5\), direct return from the seed
contributes at most \(p^{r+1}\) when transfer is supported on \(p\)
and the seed has at most \(r\) simple roots. Indeed, write \(p=2^b+1\),
with \(b=1\) or 2. If \(p\mid 2^a+1\), its order forces \(a=bm\)
with \(m\) odd. For each \(1\le j\le v_p(m)\), write
\(Y=2^{bp^{j-1}}\). The factor \((Y^p+1)/(Y+1)\) divides
\(2^a+1\), is larger than \(p\), and has valuation one at \(p\)
by lifting. It is congruent to \(p\) modulo \(Y+1\). Therefore
it has a prime divisor \(q\ne p\) that divides \(Y^p+1\) and does
not divide \(Y+1\). Its order for 2 is \(2bp^j\), since the order
divides \(2bp^j\) but does not divide \(bp^j\) or \(2bp^{j-1}\).
The resulting \(q\) are distinct simple seed roots. Hence
\(v_p(m)\le r\) and \(v_p(2^a+1)\le r+1\) by lifting again.

Consequently, one terminal's odd successor part \(x\) is at least
\(3^{\lceil(u-k-5)/4\rceil}\), since all terminal anchors multiply
to at least \(3^{u-k-5}\). Its terminal prime is at least \(2x-1\)
and the [chain abundance bound](erdos1052-direct-fermat-pure-forest.md#exact-abundance-and-leaf-bounds)
bounds the terminal and its ancestors by \(x/(x-1)\). Delete only
these vertices. A retained row has no deleted child, since that
would put it among the deleted ancestors. Thus no new terminal is
created, even at a fork. The retained forest has at most three
terminals and thus abundance
below \(3673/2000\) by the
[uncapped three-terminal certificate](erdos1052-one-terminal-chain.md#a-uniform-abundance-cap-for-powers-of-3).
But its abundance is at least \(W(1-3^{-u})(1-1/x)\), proving the
stronger restriction when the interior budget is bounded.

The same stripping argument extends the
[four-unary-arm exclusions at powers of five](erdos1052-four-pure-real-intervals.md#large-powers-of-five-in-the-three-arm-gap)
to four terminals with arbitrary forks and combined interior return
at most \(5^k\). The lower exponent cutoffs become \(u\ge k+22\) and
\(u\ge k+98\), respectively. The replay here verifies the two
three-terminal gaps with forks enabled in 84 and 846 states.
The original three-terminal cutoffs \(u\ge5\) and \(u\ge23\) also
hold with arbitrary forks and interior returns by the same abundance
comparison.
Deleting a terminal and its ancestors keeps the retained abundance
strictly below \(W\) and at least \(W(1-5^{-u})(1-1/x)\), with
\(x\ge5^{\lceil(u-k-5)/4\rceil}\). The lower-bound comparisons are
the same as in the unary proof, since increasing \(k\) and \(u\)
together preserves the bound on \(x\) and improves \(1-5^{-u}\).

At \(T=3^u\) with at most five terminals and interior return
at most \(3^k\), the same argument gives the exclusion
\[
 W(1-3^{-u})(1-3^{-\lceil(u-k-6)/5\rceil})\ge1979/1000,
 \qquad u>k+6.
\]
The deleted terminal has odd successor part at least
\(3^{\lceil(u-k-6)/5\rceil}\), and the retained forest satisfies
the four-terminal gap. For instance, \(u\ge k+27\) and
\(W\ge199/100\) suffice, since the deleted terminal's odd part
is at least \(3^5\).

## Powers of five and the position of 3

For \(T=5^u\), the replay also verifies gaps when 3 is
absent from the simple forest. These allow arbitrary forks and
returns to 5:

| Terminal cap | Abundance gap | States |
| ---: | --- | ---: |
| 4 | \([1469/1000,2)\) | 80 |
| 3 | \([1436/1000,3/2)\) | 33 |
| 5 | \([149/100,3/2)\) | 127 |
| 6 | \([299/200,3/2)\) | 268 |
| 7 | \([1499/1000,3/2)\) | 526 |
| 8 | \([3/2-2^{-14},3/2)\) | 1,798 |

If the exponent \(a\) is odd, 3 divides \(2^a+1\) and is a simple
seed root because transfer is supported on 5. It is an isolated
terminal, since its successor is 4. Delete it and apply the
three-terminal gap: the retained abundance is less than \(3/2\),
so it must be below \(1436/1000\). The original abundance is then
below \(718/375\). Thus \(W(1-5^{-u})\ge718/375\) excludes odd
\(a\) with at most four terminals. For arbitrary \(a\), the
four-terminal gap forces the presence of 3 as soon as
\(W(1-5^{-u})\ge1469/1000\).

Deleting the isolated seed root 3 costs one terminal. The larger
three-halves gaps therefore exclude odd \(a\) at the following
mantissas for every \(u\ge6\):

| Original terminal cap | Minimum \(W\) |
| ---: | ---: |
| 6 | 1.990 |
| 7 | 1.995 |
| 8 | 1.999 |

For nine terminals, \(u\ge7\) and \(W\ge1.99995\) suffice.

Without any terminal cap, the [sparse terminal tail](erdos1052-uncapped-terminal-tail.md#the-unseen-terminal-tail)
certifies \([151/100,2)\) when simple 3 is absent, in 1,495 states.
Thus \(W(1-5^{-u})\ge151/100\) forces simple 3 in the binary
forest with arbitrary terminal count, forks and return positions.

In particular, with \(u\ge5\) and \(W\ge99/50\), the exponent
\(a\) must be even. In this range the parent of 3 is one of
\(11,23,29,41,47,59\). To see this, delete 3 and its ancestors.
If its parent is \(q\), the deleted vertices contribute at most
\((4/3)(q+1)/(q-1)\). The retained forest has at most three
terminals and abundance below \(3/2\), so its abundance must be
below \(1436/1000\). For \(q\ge61\), the original lower bound
\(W(1-5^{-u})\) divided by the deleted upper bound exceeds
\(1436/1000\). This leaves only primes below 61 whose successor
contains exactly one factor of 3, with 5 excluded as a repeated
prime. The branch at 41 has the other simple child 7.

The replay further checks parent-specific gaps. In the increasing
row search, only the prescribed parent can consume 3, and a
sequence that has yet to include that parent cannot skip past it.
The search may still report a partial forest below the prescribed
parent. Allowing such prefixes only enlarges the search.

| Parent of 3 | Abundance gap | States |
| ---: | --- | ---: |
| 29 | \([1989/1000,2)\) | 56 |
| 41 | \([1979/1000,2)\) | 23 |
| 47 | \([1979/1000,2)\) | 48 |
| 59 | \([1979/1000,2)\) | 38 |

For \(u\ge5\), the actual abundance is at least \(1979/1000\)
when \(W\ge99/50\), and at least \(1989/1000\) when
\(W\ge199/100\). The former window therefore limits the parent
to \(11,23,29\), and the latter to \(11,23\).

## The small terminals forced at powers of three

Let \(T=3^u\) and let \(A=W/(1+2^{-a})\) be the simple forest
abundance. If \(A\ge1.979\) and there are at most five terminals,
there are exactly five and they include 5, 7 and 11. The terminals
5 and 11 each return one factor of 3; 7 has no odd return. The
parent of 7 is 13, and the parent of 5 is 19 or 29. If
\(A\ge1.990\), the parent of 5 is 19. At that threshold the two
parents cannot both be seed roots: 19 divides \(2^a+1\) only
for odd \(a\), while 13 divides it only for even \(a\), by their
orders 18 and 12 for 2.

For at most six terminals and \(A\ge1.979\), the terminals 5 and
7 are still forced. With no terminal cap, the sparse-tail replay
forces terminal 5 in 4,787 states. Any simple row at 5 is a terminal
in a power-of-three forest because its successor is 6 and 3 is
repeated. The bounded replay removes one candidate terminal at
a time by skipping its row when it has no simple children. To
force an early parent, it skips each row at or below the indicated
cutoff that would consume the child. In each stated case the
restricted enumeration excludes the upper abundance interval.
The lower bounds on \(A\) hold in particular for \(u\ge7\) and
\(W\ge1.980\) or \(W\ge1.991\), respectively.

The longer sparse-tail replay, enabled by `--deep`, forces terminal
5 already at \(A\ge1.900\) and terminal 7 at \(A\ge1.990\), with
no terminal cap. These two exclusions exhaust 273,242 and 1,000,141
states respectively. Since \(7+1=8\), any simple row at 7 is a
terminal, so the second search may omit 7 entirely.
