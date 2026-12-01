# Residual constraints for transfer 4033

For the semiprime exception \(a=18,\ D=4033=37\cdot109\),
the binary closure has simple primes \(3,5,7,13\). Any
completion must have at least four repeated odd primes.
Besides 37 and 109, one repeated base is below 15,000
and another is below \(10^{10}\). It must also have
at least one simple prime outside the binary closure.
Its least residual component must be \(67,73\) or \(121\).
The two replays below verify these restrictions.

## Necessary residual data

Write \(w\) for a residual prime power. Its base cannot
be \(3,5,7,13\), and its successor \(w+1\) cannot
supply any of them because their suppliers are already
in the binary closure. The residual components satisfy
\[
  \prod_w(1+1/w)=\frac{4096}{4033}=T,\qquad
  \sum_w v_2(w+1)=12 .
\]
In particular \(w>4033/63>64\). All \(w\equiv1\bmod3\),
so reduction of the abundance identity modulo 3 also
gives an even number of residual components.

The required repeated powers \(37^e\) and \(109^f\)
satisfy \(e\ge3\), \(e\not\equiv2\bmod4\), and
\(f\equiv0\bmod4\) with \(f\ge4\). The first restriction
comes from modulus 5. For 109, modulus 5 requires an
even exponent and modulus 13 rules out 2 modulo 4.
The multiplicative orders of 37 modulo 109 and 109
modulo 37 are 108 and 36. A mutual return would
require \(e\equiv54\bmod108\) or
\(f\equiv18\bmod36\), both forbidden. Thus components
other than these two must supply at least two copies
of 37 and three of 109, since the binary seed supplies
one of each.

The following further repeated bases are forced in
the listed dyadic exponent classes.

| Power | Dyadic valuation of its exponent | Additional repeated bases |
| --- | ---: | --- |
| \(37^e\) | 0 | 19 |
| \(37^e\) | 2 | 89, 10529 |
| \(37^e\) | 3 | 17 |
| \(109^f\) | 2 | 41 |
| \(109^f\) | 3 | 17, 97 |
| \(109^f\) | 4 | 1601 |

For a base \(q\) and exponent of valuation \(s\), the
prime factors of \(q^{2^s}+1\) also divide the
successor. Each listed prime would supply a reserved
prime if it were simple. The replay verifies both
divisibilities using modular arithmetic.

There must be a simple residual prime. Otherwise the
mandatory two powers and the ten smallest other
allowed repeated powers already give an upper bound
on the abundance, because the cost allows at most
twelve components. The replay exhausts powers up
to \(101^2\) to obtain the ten smallest, and their
product of abundance factors with those at \(37^3\)
and \(109^4\) is strictly below \(T\).

A related structural condition holds for any fixed
binary transfer. In the graph on residual prime bases,
put an edge from the base of \(w\) to each odd prime
dividing \(w+1\). Every base is reachable from the
prime support of the binary transfer. Otherwise an
unreachable set would receive no supply from outside
it and none from the binary transfer. Its product of
prime powers would divide the product of the odd parts
of their own successors, each strictly smaller than
its source power. Here every residual base is thus
reachable from 37 or 109.

## The least residual component

The replay leaves these possible values for the least
residual prime power:
\[
  67,73,121,127,151,157,163,193,211,241,271,277,283,
  313,331,361,373,397 .
\]
It first reserves the two mandatory bases and one other
component supplying 109. Such a supplier is at least
7411, or at least 13297 if its successor has
dyadic cost one. Both lower bounds are checked by
exhausting smaller prime powers with the requisite
successor divisibility.

The remaining dyadic cost gives a finite abundance
bound. For a proposed lower cutoff on components, a
knapsack uses each admissible power up to 2000 as an
option with cost \(v_2(w+1)\) and abundance \(1+1/w\).
It allows separate powers of the same base. There
are enough distinct cost-one options to replace every
possible larger component with a cheaper one at most
2000, so ignoring those larger components only
increases the upper bound. With the reserved supplier,
the upper bound already forces the least component
to be at most 421.

For each possible first component in this shorter
range, each odd factor \(p\) of its successor other
than 37 and 109 forces another component, at least
the least allowed power of \(p\) above the first
component with the required exponent. Those components
are reserved in the cost and abundance calculations.
The bound considers both a separate 109 supplier
and the case where a reserved component supplies
109. The same knapsack then excludes all starts
except the listed 18.

## Exact exclusions among the 18 starts

The [prefix replay](erdos1052-residual-4033-prefix.py) follows
components in increasing order and keeps the remaining abundance
and dyadic cost exact. After choosing a component, its successor
adds to the supplied exponent at each odd prime. A supply above
the exponent of a chosen component excludes the branch. A supply
at an unchosen base forces a future component with at least that
exponent. At an exact abundance match every supplied exponent
must equal its chosen exponent.

For a fixed prefix, the replay bounds the remaining abundance
by taking the least admissible power of each forced base. It
fills the other slots with the smallest available components,
reserving enough slots for the required repeated bases. This
upper bound allows overlap between the relaxed choices for
ordinary and repeated slots. Above the enumerated range each
unlisted component is bounded by the abundance of an integer
at the lower edge of the range. Parity and dyadic cost bound
the number of remaining slots. A branch whose next component
might lie above the enumeration bound stays open unless the
forced choices can be enumerated separately.

With at most one optional base, the optional component's odd
successor factors must come from the forced future bases and
the already chosen bases that still need supply. Its own base
cannot divide its successor. This gives a finite smooth-number
enumeration for that component once its value is bounded. With
two slots and a forced base, the exact remaining abundance
\(N/M\) gives
\[
 ((N-M)w-M)((N-M)x-M)=NM .
\]
The replay enumerates powers of the forced base in the resulting
finite interval and solves for the other component directly.

The prefix bound \(100000\) leaves \(67,73,121,157\). A separate
replay with bound \(1500000\) excludes \(157\) after 187,106
prefix states. Any candidate above the factorisation limit of
\(150000000\) leaves its branch open. The surviving starts are
necessary conditions for a completion of this binary closure.

## A third repeated base below 15,000

Suppose all other repeated bases are at least
\(H=15000\). Partition the residual simple vertices
into disjoint upward paths starting at terminals by
choosing one simple child at each nonterminal.
Along any path the next prime is at least twice the
preceding prime minus one, so a path starting at \(p\)
has log abundance at most \(2/(p-1)\).

A terminal with no additional repeated base in its
successor has the form \(2^t37^u109^v-1\).
Here \(t\) is odd, since 37 and 109 are 1 modulo 3
and the terminal's successor is 2 modulo 3. The two
mandatory repeated components leave at most ten
dyadic cost units for simple vertices. The replay
sums the path bounds for \(u,v\le4\) and uses the
geometric upper bound \(3/(p+1)\) outside this
rectangle. It handles terminals 73 and 127 separately.
They cannot coexist because \((74/73)(128/127)>T\).

Above terminal 73, the unary costs 1, 3 and 5 give
composite parents if no other odd factor is supplied.
With another odd factor the successor is at least
\(2\cdot73\cdot37\). Thus the total path bound is
\(1/73+2/(2\cdot73\cdot37-2)\). Above 127, cost one
gives 253, so the successor is at least \(8\cdot127\)
and the analogous bound applies.

A terminal using an additional repeated base has
\(p+1\ge2H\), so its path bound is at most
\((2H/(H-1))/(p+1)\). Over all such terminals the
geometric sum is bounded by
\[
 \frac{2H}{H-1}\frac{37}{36}\frac{109}{108}
 \left[\left(\frac H{H-1}\right)^c-1\right],
\]
where \(c\) is the number of additional repeated
bases. This allows all dyadic costs \(t\ge1\).
The additional repeated powers themselves contribute
at most \(c/H^2\) to the log. We have \(c\le10\),
or \(c\le9\) if either special terminal occurs.
Adding all bounds, including \(37^{-3}+109^{-4}\)
for the mandatory repeated components, falls below
\(y-y^2/2\le\log T\) with \(y=63/4033\).
Thus at least one additional base \(r<15000\) is
necessary.

## A fourth repeated base below \(10^{10}\)

Fix one additional base \(r<15000\) and suppose all
others are at least \(K=10^{10}\). Delete simple
vertices returning to these large bases and all their
simple ancestors. Every deleted simple vertex is at
least \(2K-1\). At most nine can be deleted, and there
are also at most nine additional repeated powers,
each at least \(K^2\). The loss in abundance is
therefore at most
\[
   L=\left(1+\frac1{2K-1}\right)^9
     \left(1+\frac1{K^2}\right)^9 .
\]
The remaining simple forest is closed under simple
children. Its odd return bases lie in \(\{37,109,r\}\).
It may have roots from any source; the search allows
them freely.

For each of those three bases, the replay first uses
the largest allowed abundance factor and takes a
simple-forest cost of at most nine. It narrows the
candidates for \(r\) to eight. It then tests all
admissible powers of each base up to \(150000000\)
individually and collects the larger powers into a
single interval. For a fixed power both its abundance
and dyadic cost are exact. For an interval the first
admissible power supplies an upper bound on abundance
and cost is at least one. With these bounds, the
post-deletion simple abundance lies between
\(T/(L A_{\rm rep}^{\rm upper})\) and
\(T/A_{\rm rep}^{\rm lower}\), where the two repeated
abundance bounds use those three bases.

Every odd factor from a fixed successor, except the
three repeated bases, forces a simple root. It is
below \(K\), so it cannot be one of the additional
repeated bases or be among the deleted vertices.
A duplicate supply invalidates the interval. These
forced simple roots cannot be used as children of
any simple vertex in the retained forest.

For each interval, grow the simple forest in increasing
prime order. Each next successor consists of a power
of two, a subset of the available simple children
and powers of the three allowed repeated bases.
If current abundance is \(P\) below the interval's
lower endpoint \(U\), there are \(r_0\) visible roots
and \(h\) available cost units, then an omitted
vertex above
\[
   \frac{2(r_0+h)}{1-P/U}
\]
cannot raise the abundance to \(U\), even after
adding all other omitted paths. This follows by the
same geometric path bound, with at most \(h\)
entirely unseen terminals. This gives a finite exact
horizon. The upper endpoint cuts off primes whose
abundance would overshoot. Any still-mandatory
simple root also caps the next prime by its value.
Every interval exhausts, even with the additional
loss \(L\) allowed.

Run the certificate with:

~~~sh
python3 erdos1052-residual-4033.py
python3 erdos1052-residual-4033-prefix.py
~~~
