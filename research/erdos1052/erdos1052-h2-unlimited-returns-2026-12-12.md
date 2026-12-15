# Nine possible repeated bases for H2, and two for odd exponents

**Local computer-assisted theorem, pending independent review and Lean
formalisation.** Suppose N is unitary perfect and its only repeated
odd prime power is \(z^e\), with \(e\ge3\) and \(z<1269\).
Then
\[
 z\in\{3,5,11,17,19,23,41,53,257\}.
\]
If e is odd, only 3 and 5 remain. No bound on e or on
\(A=v_2(N)\) is assumed. The list is necessary, with no assertion
of existence. It removes 195 of the 204 odd primes in the
[H2 statement](erdos1052-r49h2-assessment-2026-12-09.md).
The [earlier nine-base calculation](erdos1052-terminal-prime-bounds.md#nine-possibilities-for-the-sole-repeated-base)
already gave this list for A at least 14, with a wider base and exponent
range. Here we give a separate short replay in the H2 range including
the smaller A. The method strengthens the [earlier forest estimate](erdos1052-h2-simple-three-forest-bound-2026-12-10.md)
by allowing unbounded returns at every row and testing gaps on both
sides of the required abundance.

## Remove the simple factor 3 and its seed supplier

An odd unitary perfect number would have exactly one prime-power
component by the 2-adic valuation of the successor product, and
\(q+1=2q\) is impossible for a prime power q. The number 1 also
fails the defining identity. Assume \(z\ge7\). Each odd prime
other than z appearing in a successor must occur as a simple prime
of N and has capacity one. For odd A the binary seed \(2^A+1\)
supplies simple 3. No simple prime can then be 2 modulo 3.

For even A put \(t=v_2(A)\). The divisor \(F_t=2^{2^t}+1\)
of the seed is 2 modulo 3. Some prime factor r is 2 modulo 3.
If it is simple, the seed supplies r and its successor supplies 3.
Hence no other simple prime is 2 modulo 3. The possible exception
\(r=z\) requires \(\operatorname{ord}_z(2)=2^{t+1}\le z-1\).
Testing this finite range leaves only \((17,2),(257,3),(641,5)\)
for \(z\ge7\). At the last pair, the earlier calculation supplies a direct collision.
The seed contains \(2^{32}+1=641\cdot6700417\). Simple 6700417
forces 3350209, which forces both 5 and 335021. Each of these
supplies 3, a contradiction. This leaves 17 and 257 as exceptions. If e is odd in an exceptional
case then \(3\mid z^e+1\), so 3 is again supplied and no simple
prime is 2 modulo 3.

Remove 3 and, when present, the simple r. They cannot be supplied by
a remaining row. Every remaining simple prime p is 1 modulo 3 and
has the form
\[
 p+1=2^k z^b D,\qquad k\ge1,\quad b\ge0,
\]
where D is a squarefree product of smaller remaining simple primes.
No child can be used twice. We allow all b without tracking their sum.
The remaining abundance \(a=\prod_p(1+1/p)\) satisfies
\[
 a=\frac{3/2}{(1+2^{-A})(1+z^{-e})}
 \begin{cases}r/(r+1)&\text{if r was removed},\\
 1&\text{otherwise}.\end{cases}
\]

The two intervals used below have the form \([L,U)\). Set \(E=3\),
except at \(z=97\) where \(E=4\) since \(49\mid97^3+1\).
* For \(t=1\), the removed prime is 5. For \(A\ge28\) take
  \(U=5/4\) and \(L=U/((1+2^{-28})(1+z^{-E}))\).
* Otherwise, if a simple r was removed it is at least 17 by the
  order condition (for t = 2 use \(F_2=17\)). For \(A\ge6\) take
  \(U=3/2\) and \(L=(17/18)U/((1+2^{-6})(1+z^{-E}))\).
  This covers the case without r as well, whenever 3 is supplied.

## Why the enumeration terminates with no return cap

In ascending order, retain the set of free endpoints of the prefix,
its abundance a and last prime. A new row uses a subset of those
endpoints, removing them and adding itself. No skipped smaller
prime can be a child later. The strict upper bound requires the next
prime to exceed \(a/(U-a)\).

Suppose all future vertices exceed H. At each future vertex with a
future child, mark one such child. This partitions the future forest
into paths starting at vertices with no future child. Along a path
each parent is at least twice the child minus one. Its reciprocal
loss (one minus the reciprocal abundance) is at most \(2/(p+1)\)
for starting prime p, by induction. Losses of products are at most
the sum of the individual losses.

With m endpoints at most m starts consume a prefix endpoint. Every
other start has successor \(2^k z^b\). Write c for the number of
nonnegative b with \(z^b\le H\). For each of these b, sum
\(2/(2^k z^b)\) from the first successor above H to get at most
\(4/H\). For all greater b combined, summing over every positive
k gives \(2z/((z-1)z^c)<3/H\). Thus future loss is bounded by
\[
 (2m+4c+3)/H.
\]
While \(a<L\), double H until this is below \(1-a/L\).
This must occur since c grows logarithmically. The next prime must
then be at most H. Enumerate every admissible successor up to that
bound. A hit at L or a visit limit is always inconclusive. The finite
replay supplies termination of the full search for the excluded cases.

The [first implementation](../../experiments/h2_unlimited_returns.py)
uses exact rational arithmetic and trial division. It visited 7,412
states in the first case and 3,754 in the second, including attempts
that give no exclusion. The second case closes for all 202 bases
from 7 onwards whenever its hypotheses apply. The first leaves only
11, 17, 19, 23, 41 and 53. Adding the two remaining exceptional bases and
3 and 5 gives the displayed list.

An [independent enumeration](../../experiments/h2_unlimited_crosscheck.py)
uses dyadic blocks of successors, direct sums of geometric tails at
each block boundary, endpoint combinations and a numerator reconstructed
by cancellation. It verifies all 196 claimed exclusions for the first
interval in 5,211 visits and all 202 for the second in 2,360 visits.
Every candidate tested there is below \(2^{31}\), within the
deterministic primality range.

## Small binary exponents

For \(A=1\) the seed 3 and binary factor already give abundance two,
and for \(A=2\) the factors 5 and 3 together with the binary factor
also give two. The repeated component would increase it. For 3 the
seed contains 9. For 4 the seed 17 supplies 9 unless \(z=17\).
In that exception odd e makes \(17^e+1\) divisible by 9 itself.
For 5 the seed supplies 3 and 11, and 11 would supply 3 again unless
\(z=11\). In that exception the seed supplies simple 3
and no simple r is needed. The second interval still applies since
\(33/32<(65/64)(18/17)\).

For \(A=6\), after 3 and 5 the residual product including the
repeated component must be \(16/13\). At most three dyadic units
remain for simple primes since the binary budget is seven, 3 and 5
cost three and the repeated row costs at least one. Simple 7 would
use all three units. Without it the smallest possible remaining
simple primes are 13, 19 and 31. Both possibilities fall short since
\[
 (1+7^{-3})\max\{8/7,(14/13)(20/19)(32/31)\}<16/13.
\]
All remaining small cases have \(t=1\), so 5 supplies 3.
* At 10 the seed has two copies of 5.
* At 14 the seed forces both 29 and 113. At 26 it forces both 53
  and 1613. At least one in each pair is simple and supplies 3 again.
* At 18 the seed supplies 37, forcing the path to 19 and then 5
  unless z is 37 or 19. In these exceptions the seed also supplies
  13, which forces 7. If z is 19 then simple 37 already raises
  the abundance of 3, 5, 7 and 13 above two. If z is 37, the seed
  also supplies 109. Its successor supplies 5 again.
* At 22 the seed supplies 397 and 2113. The two paths
  \(397\to199\to5\) and \(2113\to151\to19\to5\)
  are disjoint before 5. At most one is interrupted by z.

Finally, for odd e, every remaining base above 5 other than 19 is
2 modulo 3 and supplies 3 directly. This rules out the first interval,
and the second excludes even the exceptional cases. At base 19,
\(5\mid19^e+1\) rules out the first interval by duplicate supply
at 5. This proves the odd-exponent assertion.

## Reproduction

~~~sh
python3 -B experiments/h2_unlimited_returns.py
python3 -B experiments/h2_unlimited_crosscheck.py
~~~

The first replay requires only the Python standard library. The second
also requires SymPy. Neither needs the long searches for repeated base 3.
