# A small repeated base is required after a cost-14 Fermat source

For binary transfer \(2^{32}+1\), suppose the unique source component
at \(6{,}700{,}417\) has exterior output divisible by 641 and dyadic
cost 14. The [source cut](erdos1052-residual-f5-source-cut.md) gives
output exactly 641. The residual group downstream then has input
\(641^2\), dyadic cost 19 and abundance \(2^{19}/641^2\).
This forces **another repeated base strictly below 8,000** in the
downstream group. In particular 641 cannot be its sole repeated base.
The row-count refinement below improves the cutoff to 2,300.

Suppose all other repeated bases are at least 8,000. Remove the
repeated powers, and every simple supplier of a repeated base with
its simple ancestors. The remaining simple forest is pure, by the
[charged-path deletion argument](erdos1052-prime-transfer-spectrum.md#removing-charged-paths).
It omits simple 3 because the entire downstream abundance is below
\(4/3\). For a removed path starting at a supplier \(p\), the path's
abundance is at most \((p+1)/(p-1)\). Overlap between paths can only
lower their combined abundance. Charge a path at one receiver, using
641 whenever it divides \(p+1\). For all other receiver choices,
\(p+1\ge2\cdot8000\) and the loss factor is at most \(8000/7999\).

The only simple suppliers of 641 with \(p+1<16000\) are the primes
7,691 and 15,383, found by checking \(p\equiv-1\pmod{1282}\).
At these two suppliers use the exact path bounds \(7692/7690\) and
\(15384/15382\). For the other suppliers of 641 use the same bulk
bound \(8000/7999\). Apart from the \(641^e\) row there are at most
18 rows, including both repeated powers and simple supplier starts.
Each other repeated power also has abundance below \(8000/7999\).
The two exceptional bounds exceed the bulk bound. Thus the deleted
abundance is at most
\[
 \left(1+\frac{1}{641^2}\right)
 \frac{7692}{7690}\frac{15384}{15382}
 \left(\frac{8000}{7999}\right)^{16}.
\]

The [exact replay](erdos1052-residual-641-square-gap.py) divides the
target \(2^{19}/641^2\) by this bound to obtain a lower bound above
\(1.272926\) for the retained pure forest abundance. Its upper bound
is the target itself, below \(1.28\). The exact pure forest search
rules out the interval \([1.272926,1.28)\) with simple 3 omitted in
55 states. This proves the claimed small repeated receiver in that
downstream case.

## Tighter bounds when 3 is absent, and forced dyadic phases

If 3 is absent from the downstream repeated bases, then no downstream
simple row can be \(2\bmod3\): it would supply 3, and a downstream
component cannot send factors upstream. In particular no simple
supplier of 641 has \(p+1<15000\), since 7,691 is \(2\bmod3\) and the
other eligible prime, 15,383, is already above this threshold. Thus if
the remaining repeated bases are all at least 7,500, every removed
path uses the bulk factor \(7500/7499\). The bound on removed abundance
becomes \((1+641^{-2})(7500/7499)^{18}\), and the same exact gap
excludes this case. Without repeated 3, another repeated base below
\(7{,}500\) is therefore necessary.

Some phases also force a specific short list of repeated bases. Let
\(t=v_2(e)\) for the exponent \(e\) at 641. The odd-multiple
factorization gives \(641^{2^t}+1\mid641^e+1\). If \(t=0\), it
supplies 3 from \(641+1\), forcing repeated 3. If \(t=3\), the
successor supplies 17, and a simple 17 would itself supply \(3^2\).
Thus this phase forces repeated 3 or 17. If \(t=4\), the successor
supplies 1,153; if simple, it supplies 577; and a simple 577 supplies
\(17^2\). Hence this phase forces a repeat among 17, 577 and 1,153.
All these successor divisibilities are checked in the same replay.

## The row-count refinement

The same method gives a further repeated base below **2,300**, and
below **738** when there is exactly one additional repeated base.
Suppose all \(m\ge1\) additional repeated bases are at least \(Y\).
Then 3 is absent, whether as a simple prime or as a repeat. Every
simple donor is \(1\bmod3\), since otherwise its successor would
supply 3. Thus there are stricter spacing rules for the rows removed
by the deletion argument.

Let \(n\) count the retained simple rows and let \(s\) count the
simple donors charged to 641. With one row for \(641^e\), the other
simple donor starts number at most \(d=18-n-m-s\). These counts
refer to the starts of the removed paths, so the sets of counted
rows are disjoint even when the paths overlap. The replay lists
the first 18 possible simple donors charged to 641 in the
progression \(p=2\cdot641j-1\), \(j\equiv2\pmod3\), and uses the
product of the first \(s\) path factors to bound those donors.

For any other repeated receiver \(r\ge Y\), write a donor as
\(p=2rj-1\). The residue \(p\equiv1\pmod3\) restricts \(j\) to
one residue class modulo 3, either one or two. The \(i\)-th
distinct donor to this receiver therefore has path factor at most
\[
 f_i=\frac{Y(3i-2)}{Y(3i-2)-1}.
\]
The sequence \(f_i\) decreases, so the greatest product over \(d\)
donors distributed among \(m\) receivers is obtained by balancing
their counts. If \(d=mu+v\) with \(0\le v<m\), the resulting bound
is \((\prod_{i=1}^{u}f_i)^m f_{u+1}^{v}\). Along with the bounds on
the donors to 641 and on the repeated powers, this gives a total
deletion bound for each \((n,m,s)\).

The [row-count replay](erdos1052-residual-641-square-count.py) also
sharpens the pure gap when \(n\) is small. A retained forest with
at most \(n\) rows, at target deficit \(L/A-1>0\) after a partial
product \(A\), can reach \(L\) only if its next row is at most
\(hL/(L-A)\), where \(h\) is the number of row places left. The
replay uses this cap along with the ordinary pure-forest horizon.
For example it excludes \([1.270472,1.28)\) with at most three
rows, and \([1.272679,1.28)\) with at most six. Combining these
caps and deletion bounds excludes all 1,140 triples \((n,m,s)\)
at their tested thresholds \(Y\). The thresholds for
\(m=1,2,\ldots,18\), in order, are
\[
 738,1240,1623,1917,2112,2300,2195,1830,1501,
 1202,924,695,468,244,59,22,13,9.
\]
Thus \(Y=2300\) works without a restriction on \(m\).

## Seventeen or eighteen additional repeated bases are impossible

No group of cost 19 and abundance \(2^{19}/641^2\) can consist
entirely of repeated rows. Bound the compulsory 641 power by
\(1+641^{-2}\) and the other repeated powers by the factors
\(1+p^{-2}\) for the first 18 odd primes. Their product is still
below the required abundance.

In particular, eighteen additional repeated bases are impossible.
If there were exactly seventeen additional repeated bases, the
cost budget would leave room for at most one simple row \(x\).
There must be one, and then all 19 rows have dyadic cost one. Using
the first 17 odd prime squares as the abundance cap for the
additional repeated powers gives \(x\le19\). Since \(x\equiv1
\pmod4\), the only possibilities are 5, 13 and 17.

If \(x=5\), its successor supplies 3. The row at 3 must be repeated,
and \(3^2\) together with the simple 5 already exceeds the target.
Dyadic cost one requires its exponent to be even, so the power at 3
is at least \(3^4\). With that floor and with 5 unavailable as a repeat,
the 17 largest remaining repeated abundance factors cannot reach
the target. If \(x=13\) or 17, the same abundance-cap test forces all
three squares \(3^2,5^2,7^2\): omit any one square, allowing its next
possible power of dyadic cost one, and the maximum product falls
short. But \(3^2+1=10\) and \(7^2+1=50\) then supply a total of three
copies of 5 to the required \(5^2\), a contradiction. This excludes
seventeen additional repeated bases as well. The arithmetic caps
are checked in the row-count replay.

## Sixteen additional repeated bases with one simple row

With sixteen additional repeated bases and exactly one simple row,
there are 18 rows, allowing one extra unit of dyadic cost. The simple
row is at most 19 by the same abundance cap and cannot cost more than
two. Its only choices are 5, 11, 13, 17 and 19. The replay excludes 19
by its abundance and excludes 13 and 17 by the same oversupply of 5
from forced squares \(3^2\) and \(7^2\).

If the simple row is 5, its successor forces repeated 3. The cap
forces \(3^3\), since \(3^2\) would overshoot and all powers at least
\(3^4\) leave too little abundance. This row consumes the single extra
cost and it supplies 7. The exponent of 7 must be even, and \(7^2\)
would supply a squared 5 to simple 5, so it is at least four. With
these floors, the cap forces both squares \(13^2\) and \(17^2\),
another oversupply of simple 5.

The only remaining simple row is 11, of dyadic cost two, so all
repeats cost one. The cap forces \(3^2\) and \(5^2\). Since \(3^2\)
already supplies 5 once, \(7^2\) is forbidden, and at most one other
square can supply 5. The cap then forces at least one of \(13^2\) or
\(17^2\). If it were \(17^2\), raising the floors of all other
5-supplying squares makes the cap too small, so the required square
is \(13^2\). The cap with this restriction also forces \(19^2\).
Consequently 17 and 181 are mandatory repeated bases by the
successors of \(13^2\) and \(19^2\), respectively.

The exponent of 17 is at least four. Its square supplies 5, which
is already saturated by \(3^2\) and \(13^2\), and its cube supplies
three copies of 3 to the fixed \(3^2\). With the compulsory floors
\(17^4\) and \(181^2\), the abundance cap also forces both \(29^2\)
and \(31^2\). These give additional required bases 421 and 37.

After fixing the simple 11 and the six repeated squares, there are
eleven remaining repeated rows, all of dyadic cost one. The
[exact sixteen-repeat replay](erdos1052-residual-641-square-sixteen.py)
enumerates them in increasing order and tracks the odd factors of
each successor together with the original input \(641^2\). If the
remaining abundance is \(A>1\) and there are \(h\) rows left, the
next value \(x\) is bounded by \(hA/(A-1)\). The replay decreases
this upper bound by reserving the mandatory powers, whose floors
are determined by valuations already supplied and by the saturated
bases 3, 5 and 13. When every remaining place is needed by a
mandatory base, it examines only powers of those bases. Otherwise
it generates all prime powers below the resulting bound. The
replay visits 34 states, with largest next-value bound 251,897,
and exhausts the case. Thus sixteen additional repeated bases
require at least two simple rows.

## Two simple rows with first value at least 17

If sixteen additional repeated bases occur with exactly two simple
rows \(x<y\), there are 19 rows and every row has dyadic cost one.
Thus \(x,y\equiv1\pmod4\). Using the square abundance bound for the
repeats and \((1+1/x)^2\) for the simple rows gives \(x<41\). The
only choices at or above 17 are 17, 29 and 37. Bounding the product
before inserting \(y\) gives \(y\le53\) if \(x=29\) and \(y\le39\)
if \(x=37\), ruling out 37 as the first simple row. With \(x=17\),
if \(y\ge58\) the same caps force each of \(3^2,5^2,7^2\), whose
successors oversupply \(5^2\). Hence \(y\le57\).

The [two-simple replay](erdos1052-residual-641-square-two-simple.py)
checks the resulting seven pairs. Four pairs, \((17,29),(17,41),
(17,53),(29,53)\), supply at least three copies of 3 directly from
their two simple rows. The resulting exponent floor at 3 makes the
remaining abundance too small. Both \((29,37)\) and \((29,41)\)
force \(3^2,5^2,7^2\) by the square cap and fail by oversupply of 5.

This leaves \((17,37)\) as the sole possible pair with first value
at least 17. In this pair the square caps force \(3^2,5^2\). A
second upper bound incorporates the missing odd successor supplies
at the fixed rows. It allocates one slot per prime and tracks which
one-unit demands can be met by each prime power. Powers above 10,000
are still allowed and are granted unrestricted supply masks at their
maximum possible abundance. This relaxation forces \(11^2\); its
successor then requires repeated 61. The same replay shows that if
\(13^2\) is absent in this pair, \(19^2\) is necessary.

The [next ordered replay](erdos1052-residual-641-square-seventeen.py)
excludes this latter branch in 369 states, with largest next-value
bound 183,595,588. Along with the already fixed simple rows and
the squares at 3, 5, 11 and 19, it enforces exponent at least three
at the required 13 and at least four if base 7 occurs (\(7^2\)
would oversupply 5). It enumerates the rest by the rational
abundance target and exact odd successor supplies. If every prime
base slot is accounted for, candidate successors can use only
known, nonsaturated primes. The verifier divides out those primes
and rejects any remaining factor once the unassigned places run out. When only two rows
are left, the factored quadratic identity for the remaining target
gives all possible next rows. The replay with \(13^2\) fixed excludes
the other branch in 353,532 states, with largest next-value bound
37,712,643,526,508. These are bounds from the abundance equations,
with no external height cutoff. Thus \((17,37)\) is excluded as well.

Only first simple values 5 and 13 remain possible when sixteen
additional repeats coexist with exactly two simple rows. The same
exact initial caps bound their respective second simple values by
804 and 352. In the first case \(5+1\) supplies repeated 3, with
even exponent at least four. In the other, \(13+1\) supplies
repeated 7.

## The first simple row is 5

The [simple-5 replay](erdos1052-residual-641-square-five.py) applies
the square abundance caps and the known incoming odd factors to
all 66 eligible second primes through 804. Only 17, 37 and 41
survive that cap. The exact ordered searches exclude \((5,37)\)
and \((5,41)\) in 49 and 35 states, respectively. In the remaining
case \((5,17)\), abundance alone forces exponents at least five
on the mandatory base 3 and at least three on bases 7, 11 and 13
if present. The dyadic cost requires even exponents at 3, 7 and 11.

## The first simple row is 13

With first simple row 13, the second is a prime \(1\pmod4\) between
17 and 352. The [simple-13 certificate](erdos1052-residual-641-square-thirteen.py)
first prunes by upper abundance after any forced rows. At each
stage, each received factor of a new base requires a corresponding
prime power in a remaining place. Every already saturated base
among 3, 5 and 13 also forbids the residue \(-1\) at the successor
argument. The first feasible exponent of each base is therefore
obtained from its parity and a period dividing 12. For a required
base, cap its contribution by the abundance of this least possible
power. For the other places, use the smallest allowed powers at
distinct optional bases. If increasing one of these exponent
floors lowers the cap below the target, its old least prime power
is compulsory, and its successor supplies are then incorporated.
The cap also certifies that primes outside the table cannot improve
any of the optional entries used in the test.

This procedure excludes 19 of the 31 pairs with initial simple
13. The exact ordered search then excludes eight further pairs:

| Second simple row | States in ordered search | Largest next-value bound |
| ---: | ---: | ---: |
| 17 | 84,892 | 1,519,314,022,065 |
| 73 | 76,009 | 78,030,149,077,219 |
| 89 | 33 | 45,950 |
| 97 | 2,669 | 54,670,782,241 |
| 101 | 1,005 | 399,314,020 |
| 113 | 263 | 2,549,468 |
| 137 | 18 | 3,276 |
| 241 | 18 | 1,393 |

The remaining second simple rows are 29, 37, 41 and 61. Each of
these cases requires \(3^2\), and the cases 29 and 37 also require
\(7^2\). For 61, the simple row 13 supplies one factor of 5, so
the repeated base 5 is mandatory. Applying the same abundance cap
with exponent floor four excludes all exponents of 5 above three.
The ordered replay for \(5^3\) excludes that exponent in 15 states,
with largest next-value bound 1,134. Thus the remaining case with
second simple row 61 requires \(5^2\).

In each of the four remaining cases, the exponent on 641 differs
from three. The odd successor of \(641^3\) contains \(3^2\) and 13,
so for second simple row 29 or 41 it would overfill 3, and for
61 it would overfill 13 after incorporating \(5^2\). By divisibility
of odd successors, these three cases exclude every odd multiple of
three as the exponent on 641. With second simple row 37, the ordered
replay with \(641^3\) takes 80 states and largest bound 63,167.
With this second simple row, odd multiples of nine are also excluded
by \(v_3(641^e+1)=1+v_3(e)\) for odd \(e\), since 3 has exponent two.

For second simple row 41, base 5 is again mandatory. The power
\(5^3\) overfills 3, and ordered replays exclude \(5^4\) and \(5^5\)
in 33 and 40 states. To cover all larger exponents at once, reserve
the row for 5, allow it unlimited capacity, and omit all of its
outgoing supplies. Its abundance is between 1 and \(A(5^6)\),
so the exact target for the remaining rows widens to the closed
interval with these two divisors. The ordered replay excludes
this relaxation in 74 states, with largest next-value bound
63,004. The remaining case therefore uses \(5^2\). The odd successor
of \(7^2\) would supply \(5^2\) in addition to the 5 from the simple
row 13. In both pairs with \(5^2\) fixed, 7 is mandatory and its
exponent is divisible by four. Any exponent congruent to two modulo
four has an odd successor divisible by the odd successor of \(7^2\).

For second simple row 29 the exact replays exclude exponents 5
and 6 on base 5. For second simple row 37, the input ledger already
requires exponent at least three. The exact replays exclude exponents
4 through 8 and 10 through 13. Exponent nine overfills 3. Reserving
base 5, omitting its outgoing factors, and using the interval between
1 and \(A(5^{14})\) excludes all exponents at least 14 in 3,727
states, with largest bound 29,006,418,872. Thus \(5^3\) is mandatory
for this second simple row. With this power frozen, excluding
\(11^2\) from the optimistic abundance cap puts the cap below the
target, forcing \(11^2\) as well.
The fixed rows now saturate 3. Since \(641\equiv-1\pmod3\),
its exponent must be even. The simple row 37 forces base 19, and
the abundance of \(19^2\) alone exceeds the abundance left for
all unassigned rows. Its exponent is therefore at least four.
The successor of \(11^2\) forces base 61. The exact ordered
replay with \(61^2\) excludes that square in 711 states, so 61 has
exponent at least three. Base 7 is saturated, and \(61^3+1\) is
divisible by 7, so 61 has exponent at least four and no exponent
congruent to three modulo six. Further replays exclude \(17^4\) and
\(31^2\) in 929 and 8,661 states respectively. If base 17 occurs,
it must have even exponent at least six, since \(17^2\) already
exceeds the abundance available to the unassigned rows. If base 31
occurs, it must have even exponent at least four.

### The source among the thirteen unassigned rows for \((13,37)\)

Deleting the six fixed rows leaves thirteen rows with dyadic cost
one each. They receive external input \(19\cdot61\cdot641^2\),
have external output into the fixed rows exactly \(11^2\cdot13\cdot37\),
and have remaining abundance \(476782592/476211079\). For a source
strongly connected component of size \(k\), let \(I\) be the
product of its external inputs from the fixed rows and the seed,
and let \(O\) be its odd outgoing product. Then its abundance
is \(2^kO/I\), strictly greater than 1 and at most the remaining
abundance. The outgoing product is coprime to \(3\cdot5\cdot7\)
because those fixed recipients are saturated.

No source can have \(I=1,19,61,19\cdot61\). In the last case the
only odd outgoing product in the abundance window is 145 at
\(k=3\), which violates saturation at 5. Thus the source component
is unique and contains 641. If it receives only \(641^2\), it is the
singleton \(641^2\), with sole outgoing prime 205441. A multi-row
source would have an internal return to 641 and hence an even
exponent at least four there. With two rows the other row must
supply at least \(641^2\), making that row at least \(2\cdot641^2-1\).
The product of these two abundance caps lies below the first odd
outgoing product in the size-two window. For sizes at least three,
the standalone ordered replay exhausts 29 outgoing products in
1,885 states. Every such search reserves a row of value at least
237,169 while an internal return remains outstanding. This lower
bound follows by checking all smaller prime powers with odd
successor divisible by 641.

If the source is the singleton, remove it too. The new external
input is \(19\cdot61\cdot205441\) and the remaining abundance is
\(238391296/238106119\). Its unique source contains 205441 by the
same dyadic window. The lone input 205441 is insufficient. A
singleton cannot supply itself, and a two-row source would need
a row of value at least \(2\cdot205441-1\) to return a factor to
205441, again below the next odd outgoing abundance window. For
sizes at least three, the same verifier exhausts 14 outputs in
243 states. Consequently the component containing 205441 in this
case also contains at least one of 19 and 61. If 641 is in a
multi-row source, its component already contains at least one of
19 and 61.

A source containing the central seed and just one of 19 and 61
has at least three rows. The seed 19 or 61 cannot return to
641 or 205441 at any exponent below 64, so a two-row source
would have too little abundance for its first odd outgoing
value. A source containing all three seeded bases has at least
four rows. In a three-row source, one of 19 and 61 must return
to the central seed, with exponent at least 64. If the other
has exponent above four, the abundance is again too small. At
exponent four, the entirety of its odd successor must leave
the component, and no outgoing value in the window is divisible
by that successor.

The ordered replay excludes every source containing the central
seed and exactly one of 19 and 61, over all sizes from three up to
one short of the entire graph. It also excludes sources with all
three seeds and size four through eight.

For each larger proper source containing all the seeds, replay the
at most four rows outside it. Every factor of the source output at
an unfixed recipient must enter this complement. The complement must
deliver the difference between the fixed rows' remaining demands
and the source output they have already received. This determines
both the input and the output of the complement. The replay excludes
all these complements, using the earlier exclusion of \(31^2\).
Without that earlier exclusion the only surviving complement is the
singleton \(31^2\), for source output 116281.

If \(641^2\) is the source singleton, all twelve rows after it must
make up one strongly connected component with odd outgoing product
\(11^2\cdot13\cdot37=58201\). The exact replay for this target
excludes it in 66,627 states, with largest next-value bound
1,231,518,426,605.

The ordered replays with \(641^4\) and \(641^6\) also fail, in
5,827 and 5,824 states respectively. To cover the remaining
exponents congruent to two modulo four, reserve the 641 row, cap
its abundance by \(A(641^{10})\), leave its capacity unbounded, and
retain the factor 205441 in its outgoing successor. It is mandatory
because \((641^2+1)/2\) divides the odd successor for every exponent
in this class. This relaxed replay excludes the class in 26,020
states. For exponents congruent to four modulo eight, the same
method uses cap \(A(641^{12})\) and both successor factors at
\(641^4\), excluding the class in 5,826 states. The replays with
certified successor factors at \(641^8\), \(641^{16}\) and
\(641^{32}\) exclude the corresponding odd-multiple exponent classes
in 1,634, 254 and 5,824 states. The two large factors for the last
of these were identified in FactorDB. The verifier checks the
factorization and certifies primality recursively using Pocklington's
criterion. [FactorDB entry for the odd successor of \(641^{32}\)](https://factordb.com/index.php?id=1100000000008457405)

If the exponent \(e\) on 641 is divisible by 64, any odd prime
\(q\) dividing \((641^e+1)/2\) has multiplicative order of 641
with 2-adic valuation \(v_2(e)+1\). Thus \(q\equiv1\pmod{128}\).
The two mandatory bases 19 and 61 do not meet that congruence,
and neither does any fixed base. At most ten other rows can
therefore receive the successor of 641. With
\(M=858595067816644669\), the exact inequality
\(2(M-1)^{10}<641^{64}+1\) implies that at least one recipient row
has value at least \(M\). Otherwise the part of the successor
assigned to each prospective recipient would be at most \(M-1\).
The companion Lean proof verifies the order congruence and this
exact threshold. [Lean large-recipient theorem](erdos1052-large-fermat-recipient.lean)

Reserve the 641 row and one such recipient row. Leave their
incoming capacities unbounded and ignore their outgoing supplies.
Widen the abundance interval using their two caps \(A(641^{64})\)
and \(A(M)\). The recipient prime need not be known at the start.
If it appears as a successor of a searched row, the replay
branches on designating it at its first appearance. The other
branch leaves the recipient anonymous. No seeded or fixed base
can be designated. This relaxation fails in 47,833 states, with
largest next-value bound 1,607,624,015,914. Together with the
previous classes, this excludes the pair \((13,37)\) completely.
The [separate replay for the pair (13, 61)](erdos1052-residual-641-square-pair-13-61.md)
also excludes every exponent of 641. With first simple prime 13,
29 of the 31 possible second simple primes are excluded. The
remaining choices are 29 and 41.

### Excluding \(5^4\) for \((13,29)\)

If the repeated row on base 5 is \(5^4\), its ledger is saturated.
The ordered abundance cap forces \(11^2\), leaving input
\(61\cdot313\cdot641^2\) and abundance \(7847583744/7844950933\).
The exact replay at \(641^2\) fails in 28,782 states. At \(641^3\),
the successor overfills 3. The known-successor relaxation then
excludes all remaining odd exponents and all exponent classes with
2-adic valuation one through five.

For exponents divisible by 64, the odd successor of 641 has only
prime factors congruent to 1 modulo 128. None of the fixed or
mandatory bases qualifies, and 641 cannot supply itself, so at most
ten rows are possible recipients. The Lean-checked threshold from
\((13,37)\) therefore applies here too. The anonymous-recipient replay
excludes this last exponent class in 26,318 states, with largest
next-value bound 4,167,852,659,283. With the earlier exclusions of \(5^5\) and
\(5^6\), the pair \((13,29)\) therefore requires the exponent
on 5 to be at least seven.

With that exponent floor, forbidding both \(11^2\) and \(17^2\)
puts the optimistic abundance bound below the target, while using
both already exceeds the target. Exactly one of these rows is
mandatory. The row \(11^2\) also rules out \(19^2\) by abundance.
The row \(17^2\) saturates the simple base 29. Since \(5^7+1\)
is divisible by 29, every odd multiple of seven on base 5 must
therefore use \(11^2\).

In fact every exponent on 5 forces \(11^2\). With \(17^2\)
fixed, reserve the 5 row and retain the factor 3 that every odd
exponent sends. When the lower endpoint of the remaining abundance
interval falls to 1 or below, any unassigned row has abundance
strictly greater than 1. This raises the least possible integer
exponent of the reserved row, since its abundance must be strictly
below the current upper endpoint. Recompute the interval from that
higher exponent. At a terminal state, check that the required
abundance is exactly that of a power of 5. This refined replay
excludes all odd exponents in the \(17^2\) shape in 2,504 states,
with largest next-value bound 9,788,973,706.

For even exponents, the same discrete replay keeps the known
factors of \((5^d+1)/2\) at the appropriate power of two \(d\).
It excludes every exponent of 2-adic valuation one through seven.
For multiples of 256, the possible recipient primes are 1 modulo
512. At most twelve of the thirteen unassigned bases qualify
because 641 does not, so at least one recipient row is greater
than \(5^{20}\), using \(2(5^{20})^{12}<5^{256}+1\).
The anonymous-recipient replay excludes this class in 487 states.
Hence \((13,29)\) requires \(11^2\) and exponent at least seven on
base 5. It excludes both \(17^2\) and \(19^2\).

With \(11^2\) frozen, the fourteen unassigned rows receive
\(5^4\cdot61\cdot641^2\) and have abundance
\(15695167488/15664838125\). A source without 641 cannot receive
1 or 61 alone. Its window for \(5^4\) alone only admits the
singleton at \(5^4\), already excluded. A source containing both
5 and 61 has input \(5^4\cdot61\) and needs at least two rows.
The ordered replay excludes all sixteen outgoing products for
this input in 652 states, using no saturated-prime restriction.
Thus the unassigned graph has a unique source containing 641,
and this source reaches both 5 and 61.

If the source receives only \(641^2\), it must be the singleton
with outgoing prime 205441. The two-row abundance argument from
\((13,37)\) still applies: an internal return would require
exponent at least four on 641, since \(641^3\) overfills 3.
The ordered replay for larger sources excludes all 85 output
products in 332 states. After removing the singleton, the new
unique source must contain 205441, since the windows without it
are no larger than before. The same two-row bound and the ordered
replay of 42 larger targets in 143 states exclude a source with
lone input 205441. Thus the relevant source contains at least one
of 5 and 61, either in the component of 641 or, if \(641^2\) is
the singleton, in the component of 205441.

In both cases that source must contain 5. A source containing
only the central seed and 61 would leave 5 in its complement.
When at most five rows lie in the complement, direct replay of
that complement excludes all 81 possible output products for
each central seed. For the other source sizes the ordered replay
excludes 5,886 targets in 34,486 states for central seed 641, and
2,893 targets in 11,573 states for central seed 205441. Therefore
5 belongs to the source component in either stage.

The source must also contain 61. If it contained only the central
seed and 5, the central seed could not supply any factor of 5, so
the source would have too few incoming factors for the required
exponent on 5. For source sizes three through six, the residue and
return bounds allow the exact ordered replay to exclude 40,207
targets when the central seed is 641 and 20,078 when it is 205441.
For larger proper sources of that input type, the complement
replay rejects all 2,657 and 1,316 windows respectively. Hence all
three seeded bases are in the same source component, after removing
the possible 641 singleton.

Such a component has at least five rows. Neither the central seed
nor 61 can supply 5, so with only four rows the fourth must supply
at least three factors of 5. It has value at least \(193^2\), as the
verifier checks by enumerating the smaller repeated powers with the
necessary residue. If 61 has exponent two, its successor is the
prime 1861. That prime also cannot supply 5, so in the four-row
case it must occur in the outgoing product. With larger exponent
on 61, its contribution is bounded by the abundance of \(61^3\).
The resulting windows for size four are all excluded by the
ordered replay.

At the other end, the source cannot be proper and leave at most
six rows outside. The ordered complement replay rules out all
79,160 possible outgoing products in this range. After the
possible 641 singleton, the new output windows are subsets of the
same windows for a fixed complement size, and the complement has
the same abundance target and an additional forbidden base. The
same replay therefore applies. At this stage the source must
either be the entire component under consideration or have size
five through seven before a singleton, or five through six after
one.

The [exponent-layer bounds for the row on 5](erdos1052-fermat-five-layer-budget.md)
limit the number of divisors of its odd exponent part and give
large internal recipient and donor bounds when that part has a
large odd prime factor.
