# Residual constraints for transfer 4033

For the semiprime exception \(a=18,\ D=4033=37\cdot109\),
the binary closure has simple primes \(3,5,7,13\). Any
completion must have at least four repeated odd primes.
Besides 37 and 109, one repeated base is below 15,000
and another is below \(10^{10}\). It must also have
at least one simple prime outside the binary closure.
Its least residual component must be \(67,73\) or \(121\).
The detailed prefix replays below further restrict it to \(73\).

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

At the larger catalogue bound, a replay over all second
components initially leaves 20 possibilities after 67, 30
after 73, and four after 121. The segmented replay below
excludes eleven after 67 and six after 73. The
five-repeated-base bounds below exclude all nine remaining
possibilities after 67 and also \((73,1297)\),
\((73,1237)\), \((73,1213)\), \((73,1051)\),
\((73,967)\), \((73,823)\), \((73,787)\), \((73,691)\) and \((73,631)\).
The five-base replay with
a segmented cap of 250 million also excludes \((73,1201)\)
in 6,959,529 prefix states. With a cap of 300 million it
excludes \((73,1033)\) in 22,280,934 prefix states, and with
a cap of 700 million it excludes \((73,1153)\) in 23,231,755.
At this stage the least residual component is 73 or 121.

The third-component replay initially leaves 25 triples
after 121. A strengthened segmented replay uses the
six-repeated-base bound below to exclude every continuation
of \((121,193)\) and \((121,277)\), six triples after
\((121,157)\), and five after \((121,241)\). The
seven-repeated-base bound then excludes \((121,157,1621)\)
and \((121,157,1753)\) with larger numerical caps. This leaves
eight triples after 121 before the fourth-component replay.
The strengthened fourth replay closes every continuation
of \((121,241)\) and every third component after \((121,157)\)
except 1093. The final replay below closes this last branch
after 121. The six-base replay also excludes \((73,1093)\),
leaving the following 11 second components after 73.
\[
541,547,577,613,661,673,733,757,841,877,997 .
\]

Within \((73,757)\), the
[fourth-prefix certificate](erdos1052-residual-4033-757-prefixes.py)
excludes 232597, 232633, 232753, 232801 and 233173 after
the third component 1753. These fourths already force six
repeated bases. The six-component
tail has too little abundance, so parity forces an eight-component
tail with all costs one. Exact successor supports and the return
budget at 109 exclude these prefixes. The same certificate
excludes fifth components 109528213 and 136522993 after
\((73,733,1933,70501)\). In both cases the five compulsory bases
alone have too little abundance, leaving two unit-cost slots.

The [three-slot certificate](erdos1052-residual-4033-232681.py)
closes the fourth components 232681, 232741, 233161, 233437, 233917 and 234217 after
\((73,757,1753)\). In each case five bases are compulsory
and eight unit-cost components remain. The return budget at 109
excludes zero or one repeated base among the three unforced
components. Segmented replays exclude three in 790, 574, 409,
347, 332 and 351 states, respectively. Separate exact searches exclude
the case of two additional repeated bases and one simple prime.
For 233437, the last check uses 158 first powers when the
additional bases are bounded and 142 possible first simple
primes when one base is large. The corresponding counts for
233917 are 124 and 87, and for 234217 they are 114 and 87.

The [six-support certificate](erdos1052-residual-4033-233641.py)
also closes fourth components 233641, 233881, 233941 and 234193 after
\((73,757,1753)\). Each fourth component forces six repeated
bases. The compulsory powers alone give too little abundance,
even after relaxing the dyadic costs. Parity leaves two more
slots, both with unit cost. Testing the least compulsory powers
against their successor support sharpens the abundance bound.
The final checks cover 144 first repeated powers and two
first simple candidates for 233641, 127 and four for
233881, 123 and three for 233941, and 116 and nine for 234193.

The same certificate closes all 17 eligible prime fourth
components in the inclusive interval from 234194 to 238000
whose successor is twice a product of two distinct new
odd primes. A single support test determines which minima
can be raised at each fourth component. The replay checks
1,339 first repeated powers and 56 first simple candidates
across the interval.

The replay can start directly at a prefix beyond the small
catalogue. A ten-trillion factorisation cap excludes
\((73,841,1453,54517,35381377)\) in seven states. The replay
after \((73,841)\) uses that exclusion. The next stalled
prefix, \((73,841,1453,54517,45244117)\), is closed by the
[two-slot replay](erdos1052-residual-4033-757-prefixes.py).
The [lowest-power check](erdos1052-residual-4033-841-45244117.py)
excludes \(27259^2\), whose successor forces the additional
repeated base 371526541. The remaining component has no
permitted successor in the exact abundance band. With the
raised floor at 27259 the replay checks 225 first repeated
powers and two first simple candidates.

For \((73,1093)\), the
[six-base certificate](erdos1052-residual-4033-sixth-73-1093.py)
covers all 18 third components left by the five-base replay.
The third components 1297 and 1681 fix the two additional bases
in the exactly-five case. The other third components fix one base
and bound the remaining unknown base by deleting large simple
suppliers. The numerical replay with six repeated bases excludes
the two fixed-support thirds. The complete replay with this
bound excludes \((73,1093)\) in 11,724,670 prefix states.

The [967 certificate](erdos1052-residual-4033-fifth-73-967.py)
forces five repeated bases after \((73,967)\). The second
component costs three dyadic units and forces repeat base 11.
With exactly four bases, deleting simple suppliers bounds the
unknown base below 10000. Successor restrictions leave the
required 109 return to simple primes. The five-base segmented
replay excludes the branch in 70,286 prefix states.

The [691 certificate](erdos1052-residual-4033-fifth-73-691.py)
forces five repeated bases. The second component forces 173 to
repeat and uses two dyadic units. With four repeated bases,
parity leaves at most four further simple vertices. The fourth
base lies below 10000, and exact successor restrictions rule out
every repeated supply to 109. Deletion of a simple supplier of
at least eight copies of 109 then excludes the remaining supports.
The five-base replay closes \((73,691)\) in 338,872 states.

The [877 certificate](erdos1052-residual-4033-fifth-73-877.py)
also forces a fifth repeated base. With four repeated bases,
the low phases at 439 require too many new bases. Deleting the
unknown repeat and its simple suppliers bounds its base below
20000. Exact successor chains and the required return to 109
exclude the remaining supports. The two-slot certificate also
excludes \((73,877,1381,32041,28100833)\), where \(32041=179^2\).

The [1033 certificate](erdos1052-residual-4033-sixth-73-1033.py)
forces six repeated bases. In the exactly-five case the fifth base
must be below 200000. There are 17,973 supports to check. Exact
abundance and successor restrictions exclude all 107 supports
that pass the first check.

The [631 certificate](erdos1052-residual-4033-fifth-73-631.py)
forces five repeated bases. The second component forces 79 to
repeat and uses three dyadic units. With four repeated bases,
the last base lies below 10000. No surviving support contains
3121, so 79 cannot supply 109. Deletion of a simple supplier of
at least eight copies of 109 excludes the remaining supports.
The five-base replay excludes \((73,631)\) in 1,060,400 states.

The [823 certificate](erdos1052-residual-4033-fifth-73-823.py)
forces five repeated bases. At exactly four repeats the unknown
base is below 10000. Only 521 can supply 109, and that would
force a simple successor chain through 79 below the fixed second
component. The remaining return must come from simple suppliers,
which the exact forest bounds exclude. The five-base replay
then excludes \((73,823)\) in 54,544 states.

The [997 certificate](erdos1052-residual-4033-fifth-73-997.py)
forces five repeated bases. In the exactly-four case the fourth
base is below 10000. Direct repeated supplies of 109 are
excluded, and deleting a simple supplier of at least six copies
of 109 closes the remaining supports. The
[39601 certificate](erdos1052-residual-4033-73-997-39601.py)
excludes the high prefix \((73,997,1153,39601)\) for each possible
repeat count from six through nine. The segmented replay uses
this exclusion when searching the rest of the 997 branch.

The [1153 six-base certificate](erdos1052-residual-4033-sixth-73-1153.py)
also raises the minimum for \((73,1153)\) to six. It first
bounds the smaller of the two unknown repeated bases below 2500,
then bounds the larger below 100000. Of 200,362 bounded supports,
105 need a finer exponent check. Exact abundance and delivery of
109 rule out all of them.

The segmented replay extends generic candidate enumeration
beyond the catalogue using an exact segmented prime sieve
and direct enumeration of higher prime powers. It uses
\(1-1/A\le\sum_w 1/(w+1)\) for a remaining product \(A\).
Rounded-up integer bounds on these reciprocals allow a
knapsack over dyadic cost. Strong connectivity also requires
every chosen vertex to be able to reach a future vertex and
to be reachable from one. The replay checks those conditions
through the known edges and remaining incoming valuations.
It keeps viable branches open at the generic cap of
20,000,000 or the separate factorisation cap of 50,000,000,000.
The larger replay after 67 and 73 uses caps of 100,000,000
and 1,000,000,000,000. After 121 it uses 200,000,000 and
500,000,000,000. When the remaining slots all
have forced bases, even larger candidates can be checked
exactly by dividing their successors by the known bases.
When one slot is unforced, the same division leaves at
most one unknown prime base. The replay verifies this
cofactor where possible and can certify large prime
components with a Pocklington witness. An inconclusive
factorisation or primality check leaves the branch open.

## The residual successor graph is strongly connected

Let \(S\) be a source strongly connected component of the
successor graph. There is no edge into \(S\) from the rest of
the residual graph. Multiplying the abundance factors in \(S\)
and cancelling the internal supplies gives
\[
 A(S)=\frac{2^{b}M}{D_S},
\]
where \(b\) is the dyadic cost in \(S\), \(M\) is the odd
product of supplies leaving it, and \(D_S\) is the product of
the seed primes in \(S\). Since \(1<A(S)\le4096/4033\),
an integer numerator is impossible for \(D_S=1\) or \(37\).
For \(D_S=109\) the numerator would be 110. Its dyadic cost
is one, so \(S\) would consist of the lone power 109, contrary
to the minimum exponent four. Thus both seeds lie in \(S\).

Suppose \(S\) is proper. It has at least three vertices since
the two seed powers cannot supply one another. The numerator
is a multiple of eight strictly between 4033 and 4096 and is
coprime to \(3\cdot5\cdot7\cdot13\). The possibilities are
4072, 4048, and 4064, of costs three, four, and five.

- At cost three there is only one vertex beyond the two seed
  powers. It must supply 109, so its value is at least 7411.
  The abundance of these three powers is below \(4072/4033\).
- At cost four, the two seed powers and a 109 supplier of cost
  at least two also exhaust the budget. The same abundance
  bound falls below \(4048/4033\). Hence the supplier has cost
  one and is at least 13297. With only three vertices the
  abundance is still too low. A fourth vertex must have cost
  one and a value between 269 and 275, by dividing the required
  abundance by the upper bound for the other three. No such
  power meets the cost and reserved-prime restrictions.
- At cost five the abundance of either side, \(4064/4033\)
  or \(4096/4064\), is smaller than the abundance of even the
  largest possible least component, 121.

Every finite directed graph has a source strongly connected
component, so the exclusions force the whole graph to be one.

## A fifth repeated base when the least component is 121

The successor of \(121=11^2\) supplies 61. The component at
61 must be repeated because 61 itself is smaller than 121.
With exactly four repeated bases, they would therefore be
\(11,37,61,109\). The forced successors in the table above
then require the exponent at 37 to be at least 16 and the
exponent at 109 to be at least 32. The exponent at 61 must be
at least four. Indeed \(61^2+1=2\cdot1861\), and the prime
1861 would supply the reserved prime 7 if simple. Also
\(61^3+1\) itself is divisible by 7.

Let \(T'=T/(122/121)\). The remaining repeated powers have
combined abundance at most
\[
 R=(1+37^{-16})(1+61^{-4})(1+109^{-32}).
\]
The simple forest must have abundance in \([T'/R,T']\), and
each simple prime exceeds 137 because \(138/137>T'\).
The four repeated powers leave at most eight units of dyadic
cost. The existing simple-forest enumeration allows all roots
freely and all terminal returns to \(11,37,61,109\). It checks
90 states and finds no abundance in the required interval.

With second component 277, the successor \(278=2\cdot139\)
also forces a repeated 139, since 139 cannot occur between
121 and 277. If there are exactly five repeated bases, the
same bounds on the exponents at 37, 61 and 109 apply, and
the bound \(R\) gains the factor \(1+139^{-2}\). There are
at most seven units of simple dyadic cost. The simple
forest starts with the terminal 277, which may supply a
later simple parent. The replay checks 24 states and
excludes this interval as well, forcing at least six
repeated bases after \((121,277)\).

The second components 157 and 193 also force at least six
repeated bases. With exactly five, the new base would be 79
or 97, respectively, and its exponent would be at least
four. For 79, odd exponents supply the reserved prime 5,
while exponent two forces 3121, which cannot be simple
because its successor supplies 7. At 97 the exponents two
and three supply reserved primes 5 and 7. The earlier
exponent bounds at 37, 61 and 109 still apply in both cases.

None of these repeated powers can supply 109. For 79, an
exponent that supplies 109 would be 54 modulo 108, hence
2 modulo 4, again forcing 3121. The other exclusions follow
from the orders and admissible residues checked in the
replay. At least 31 copies of 109 must therefore come from
at most seven simple vertices. One of them is at least
\(H=2\cdot109^5-1\). Delete it and its simple ancestors.
All \(j\) deleted primes are at least \(H\), so the loss
is at most \((1+1/H)^j\). The second component is a terminal
and remains in the forest. The replay checks every \(j\)
from one through six, reducing the cost by \(j\) and
allowing that loss. It excludes both intervals.

After \((121,241)\), the third-component replay leaves
361, 397, 421, 457, 577, 613 and 661. At \(361=19^2\),
the successor forces 181. That prime lies strictly between
121 and 241, so it must also be repeated, giving six
repeated bases directly. Each of the other third components
is a simple prime and forces a different repeated base,
respectively 199, 211, 229, 17, 307 or 331. The two simple
primes are terminals. The successor of 241 exhausts the
supply at 11, so no remaining simple or repeated component
may supply 11. For each fixed support, the replay uses the
least permissible repeated powers to bound their abundance,
starts the simple forest at the two terminals, and checks
the remaining interval. All six enumerations exhaust in
129 states altogether. Thus a least component of 121 always
requires at least six repeated bases.

### A seventh repeated base after 121 and 157

For each of the eight triples after \((121,157)\) left by
the six-repeated-base replay,
the third component is a simple prime and supplies a base
between 157 and that prime. This base must be repeated, as
must 79 from 157. If there are exactly six repeated bases,
the support is fixed by the triple.

The forced-successor checks in the replay give minimum
exponents 16 at 37, 16 at 61, 32 at 79, and 32 at 109.
For example, an exponent of dyadic valuation two at 61
forces the simple chain from 6922921 to 93553, which supplies
29 below the least component. At 79, valuations zero
through four force, respectively, 5, 3121, 41, 17 or 1021793.
Each is reserved, would supply a reserved prime if simple,
or lies below the range for a simple component. The checks
also bound the exponent at the sixth base.

The six repeated components and the two fixed simple
terminals leave at most four simple vertices to supply
the 31 copies of 109. The available repeated bases cannot
supply 109. The only additional residue class to check
is exponent 54 modulo 108 at 601, which forces 313 below
the third component and outside the repeated support.
One of the four simple suppliers must therefore be at
least \(2\cdot109^8-1\). Deleting that supplier and its
simple ancestors gives the same interval check as above,
with both fixed terminals kept. All eight intervals exhaust
after a total of 725 states over the possible deletion counts.
Therefore \((121,157)\) requires at least seven repeated bases.

The triple \((121,241,361)\) also needs seven repeated bases.
Exactly six would fix the support at \(11,19,37,61,109,181\).
The replay excludes exponent valuations zero through three
at 181. In particular valuation one forces the simple chain
from 16381 to 8191, whose last vertex alone has dyadic cost
13. The other excluded valuations force 7, 1777, or 17.
The admissible repeated powers cannot supply 109. Deleting a
simple supplier of at least six copies of 109 and its simple
ancestors reduces the case to 286 simple-forest states, all
excluded.

The other surviving triple, \((121,241,397)\), also needs
seven repeated bases. The [separate replay](erdos1052-residual-4033-seventh-397.py)
assumes a sixth base and first excludes all such bases at
least 5000 by deleting their simple suppliers and ancestors.
Below that bound it checks the prime supports and uses the
forced-successor restrictions to eliminate repeated suppliers
of 109. Deleting a large simple supplier leaves just one
possible visible forest. Abundance in that forest forces
the exponent at 61 to equal four, but \(61^4+1\) supplies
the prime 6922921, which cannot occur in that forest or in
the omitted tail. Thus all eight surviving triples after
121 require at least seven repeated bases.

The fourth-component replay after \((121,241)\) leaves
twelve values after 361 and six after 397. After 361 they
are 2797, 2857, 2917, 3061, 3481, 3517, 3721, 3733, 4057,
4177, 4513 and 4933. After 397 they are 1657, 1681, 1753,
2293, 2557 and 2917.

The [eight-base replay](erdos1052-residual-4033-eighth-361.py)
excludes exactly seven repeated bases after
\((121,241,361)\). It first bounds the seventh base below
100000, then uses the fourth-component list and the
[primitive-factor bound](erdos1052-compressed-suppliers.md#large-returns-force-non-supplying-vertices).
The latter forces a large simple supplier of 109 even if
the seventh repeated base also supplies 109. Deleting the
large supplier and its simple ancestors leaves a finite
forest enumeration. Only two support cases survive the
successor checks, both with fourth component 4513. An
exact split at exponent two for base 181 rules out both.
With at least eight repeated bases, the fourth-component
replay after \((121,241,361)\) also excludes 4057.

The [eight-base replay after 397](erdos1052-residual-4033-eighth-397.py)
excludes exactly seven repeated bases for all six fourth
values after that triple. With at least eight repeated
bases in both branches after \((121,241)\), the segmented
replay closes every remaining fourth prefix. Thus 157 is
the only surviving second component after 121.

After \((121,157)\), the fourth-component replay also
bounds the branches with third component 1153, 1201, 1213,
1237 and 1321. It leaves 13, six, six, three and three
fourth components respectively.
The larger segmented replay excludes seven of those fourth
prefixes with the seven-base bound. In the two remaining
cases with third component 1237 or 1321, fixing the fourth
component forces a known seventh repeated base. The
exactly-seven support cannot supply 109 except from simple
vertices. Deletion of a large supplier and its simple
ancestors excludes those supports in 18 and 75 forest
states respectively, and the eight-base replay closes the
last fourth prefix of each third component.
For third component 1093, a separate replay leaves 862
fourth values between 162601 and 325453.
The segmented replay also leaves only 18637 after 1153,
11617 after 1201, and 10357 after 1213. The supports after
\((1153,18637)\) and \((1213,10357)\) within this branch
require at least eight repeated bases, as checked by the
same large-supplier deletion argument.

The [1201 verifier](erdos1052-residual-4033-eighth-1201.py)
also forces eight repeated bases. The other two cases
require nine. With exactly eight there would be just one
new repeated base and one extra simple prime, with all
vertices of dyadic cost one. Deleting the new base and
its simple supplier, if any, first bounds the base below
100 million. Modular lifting bounds the baseline 109
return of such a base by five. The primitive-factor
argument permits at most one amplified copy, since no
known vertex is 1 modulo 109. The simple vertex must
then supply at least nine copies. Its negligible abundance
contribution confines the new power to a finite interval,
where every allowed candidate has a successor factor
outside the support. The strengthened segmented replay
therefore closes all three remaining fourth prefixes.

The [1093 eight-base verifier](erdos1052-residual-4033-eighth-1093.py)
forces at least eight repeated bases throughout \((121,157,1093)\)
using 893 deletion intervals and 4,957 forest states. With a
simple fourth component, the dyadic budget permits either eight
repeated bases and four simple vertices or nine repeated bases
and three simple vertices. Each vertex has dyadic cost one.

The [support verifier](erdos1052-residual-4033-1093-support.py)
excludes all 12 simple fourths from the original replay that
force two new repeated bases, as well as all six repeated
fourths. The repeated fourth 167281 needs nine repeated bases:
with eight, its fixed support forces a simple supplier of 109
whose deletion excludes the case in 11 forest states. The
nine-base replay excludes it in 110,322 prefix states.

The [1093 nine-base verifier](erdos1052-residual-4033-ninth-1093.py)
covers every simple fourth in the interval that forces exactly
one new repeated base. With exactly eight repeated bases there
is one further repeated base and one further simple prime.
Deleting the unknown repeated power and its possible simple
supplier bounds that repeated base below \(10^8\). Modular
lifting and the distinct primitive factors of repeated
suppliers force the remaining simple to supply at least five
copies of 109, apart from one low-valuation support that is
checked directly. The resulting abundance intervals exclude
the generic supports and reduce the fixed supports to nine
exact exponent splits. The nine-base replay then excludes all
938 admissible simple fourths forcing one new repeated base,
including all 842 on the original fourth frontier.

The last fourths are 167017 and 171757, both simple and
forcing no new repeated base. Their three fixed simple
vertices, the eight-repeat lower bound, and even parity
force every vertex to have dyadic cost one. The segmented
replay with that restriction excludes both in 466,430 and
123,943 prefix states, respectively. It uses factorisation
limits of 500 billion and 5 trillion. This closes the whole
branch starting at 121.

## A fifth repeated base when the least component is 67

The first successor is \(68=4\cdot17\), so 17 is repeated.
The second component 1681 forces two more repeated bases,
41 and 29. Each other second component left by the original
segmented replay is simple and forces one further repeated
base below itself. If there are exactly four repeated bases,
this fixes the support together with 17, 37 and 109. The
forced successors give minimum exponents 8, 8 and 32 at
those three bases. For example, an exponent of dyadic
valuation two at 17 forces 41761, whose simple successor
would supply 7. The replay bounds the fourth power by its
least admissible value and checks the resulting abundance
interval with the first two simple components fixed. Across
the eleven simple second components it exhausts 313 states.

For \((73,1297)\), the second successor \(1298=2\cdot11\cdot59\)
forces repeated bases 11 and 59. Exactly four repeated
bases would therefore fix the support at 11, 37, 59 and
109. The powers at 11 and 59 must each have exponent at
least eight. Odd exponents supply 3, and dyadic valuations
one and two force an extra repeated base. The other minimum
exponents are 16 at 37 and 32 at 109. The simple-forest
interval with the two fixed components exhausts in 149
states.

The [separate replay after 73](erdos1052-residual-4033-fifth-73.py)
also verifies the five-base requirement after 1237 and
1213. It first bounds any missing repeated base using a
large-supplier deletion, then checks the remaining finite
supports and exponent intervals.

Write the 61 component as \(61^b\). The four components at
\(11,37,61,109\) each have dyadic cost one. The 37 and 109
successors cannot supply either 11 or 61, as checked by
periodic residues. For all other components \(w_i\), put
\(\alpha_i=v_{11}(w_i+1)\), \(\beta_i=v_{61}(w_i+1)\), and
\(c_i=v_2(w_i+1)\). Then
\[
 \sum_i c_i=8,\qquad
 \sum_i\beta_i=b-1,\qquad
 \sum_i\alpha_i=2-v_{11}(61^b+1),\qquad
 w_i\ge 2^{c_i}11^{\alpha_i}61^{\beta_i}-1.
\]
Modulus 7 excludes \(b\equiv3\pmod6\). The 11 valuation is
zero unless \(b=5m\) with \(m\) odd, when LTE gives
\(1+v_{11}(m)\). In particular, if the second component is
241, its successor \(242=2\cdot11^2\) exhausts the supply at
11, and \(b\not\equiv5\pmod{10}\).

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
python3 erdos1052-residual-4033-prefix.py --second-components
python3 erdos1052-residual-4033-prefix.py --third-after-121
python3 erdos1052-residual-4033-prefix.py --segmented-prefixes
python3 erdos1052-residual-4033-prefix.py --segmented-after-121
python3 erdos1052-residual-4033-prefix.py --fourth-after-121-241
python3 erdos1052-residual-4033-prefix.py --fourth-after-121-157
python3 erdos1052-residual-4033-prefix.py --segmented-fourth-after-121-157
python3 erdos1052-residual-4033-prefix.py --segmented-fourth-after-121-241
python3 erdos1052-residual-4033-prefix.py --fourth-after-121-157-1093
python3 erdos1052-residual-4033-prefix.py --eighth-after-121-241-361
python3 erdos1052-residual-4033-fifth-73.py
python3 erdos1052-residual-4033-seventh-397.py
python3 erdos1052-residual-4033-eighth-361.py
python3 erdos1052-residual-4033-eighth-397.py
python3 erdos1052-residual-4033-eighth-1201.py
python3 erdos1052-residual-4033-eighth-1093.py
python3 erdos1052-residual-4033-1093-support.py
python3 erdos1052-residual-4033-ninth-1093.py --replay
python3 erdos1052-residual-4033-757-prefixes.py --replay
python3 erdos1052-residual-4033-232681.py
python3 erdos1052-residual-4033-232681.py --fourth 232741
python3 erdos1052-residual-4033-232681.py --fourth 233161
python3 erdos1052-residual-4033-232681.py --fourth 233437
python3 erdos1052-residual-4033-233641.py
python3 erdos1052-residual-4033-232681.py --fourth 233917
python3 erdos1052-residual-4033-232681.py --fourth 234217
python3 erdos1052-residual-4033-233641.py --block
python3 erdos1052-residual-4033-sixth-73-1093.py --replay-frontier
python3 erdos1052-residual-4033-fifth-73-967.py
python3 erdos1052-residual-4033-fifth-73-691.py
python3 erdos1052-residual-4033-fifth-73-823.py
python3 erdos1052-residual-4033-fifth-73-631.py
python3 erdos1052-residual-4033-fifth-73-877.py
python3 erdos1052-residual-4033-757-prefixes.py --replay-877
python3 erdos1052-residual-4033-757-prefixes.py --replay-841
python3 erdos1052-residual-4033-fifth-73-997.py
python3 erdos1052-residual-4033-73-997-39601.py
python3 erdos1052-residual-4033-757-prefixes.py --replay-997
python3 erdos1052-residual-4033-sixth-73-1033.py
python3 erdos1052-residual-4033-sixth-73-1153.py
~~~
