# A global obstruction from the exponent-one abundance

This note gives an unconditional abundance reduction for Erdős 1052.
It uses every odd prime, rather than a chosen split prime or a bounded
supplier tree.  Its strongest finite conclusion is that, once
`a = v_2(n) >= 7`, exactly four exponent-one odd primes can occur only
as the familiar core

    3, 5, 7, 13.

The general conclusion is a dichotomy.  Either a positive amount of
the abundance of the exponent-one primes escapes to infinity, in which
case [CommonSupply](CommonSupply.md) forces a harmonic explosion among
primes of very large exponent, or the abundance is carried by a tight
limiting core of fixed prime powers.  The second alternative, and a
uniform upper bound on the harmonic mass of the large-exponent primes
in the first, remain open.

## The exponent-one product

Let `n` be unitary perfect, put `a = v_2(n) > 0`, and write

    X_p = p^e_p

for its odd full prime powers.  Let `S` be the set of odd primes with
`e_p = 1`, and define

    R(p) = (1 + 1/p)/(1 + 1/p^2) = p(p+1)/(p^2+1).

Then

    product_(p in S) R(p) > pi^2 / (6(1 + 2^(-a))).              (1)

Indeed the odd abundance is

    product_(p odd, p | n) (1 + p^(-e_p)) = 2/(1 + 2^(-a)).

For `p` outside `S` its factor is at most `1 + p^(-2)`.  Inserting
the missing factors at all absent odd primes gives the strict upper
bound

    2/(1 + 2^(-a))
      < product_(p odd) (1 + p^(-2)) product_(p in S) R(p)
      = (12/pi^2) product_(p in S) R(p).

Here

    product_(p odd) (1 + p^(-2))
      = (zeta(2)/zeta(4))/(1 + 2^(-2)) = 12/pi^2.

In particular

    sum_(p in S) 1/p > log(pi^2/(6(1 + 2^(-a)))),                (2)

since `log R(p) < 1/p`.  Thus the exponent-one primes carry at
least `log(pi^2/6) = 0.497700...` of reciprocal mass asymptotically.
This conclusion has no abc input and no restriction on splitting.

## Four simple primes and the 87360 core

The function `R(p)` is strictly decreasing.  The product of its three
largest possible values is

    R(3) R(5) R(7) = 504/325 = 1.550769...

whereas, using the elementary lower bound `pi > 333/106`,

    pi^2/(6(1 + 2^(-5))) > 1.595003....

It follows from (1) that **at least four odd primes occur to exponent
one whenever `a >= 5`**.  This is stronger than merely having four odd
prime bases.

There is an extra restriction which abundance by itself does not see.
An exponent-one prime has exactly one supplier.  Consequently, for
each `q in S`, at most one `p in S` can satisfy

    p = -1 (mod q),

because every such row `p+1` supplies a copy of `q`.

Suppose now that `a >= 7` and `|S| = 4`.  If one of `3, 5, 7` is
missing, monotonicity gives respectively the upper bounds

    R(5)R(7)R(11)R(13) = 1.496933...,
    R(3)R(7)R(11)R(13) = 1.556810...,
    R(3)R(5)R(11)R(13) = 1.603857....

All are below the right side of (1).  Hence `3, 5, 7` occur.  The row
at 5 already supplies the unique copy of 3, so the fourth prime cannot
be `2 mod 3`.  Its smallest possibility is 13 and, after that, 19.
But

    R(3)R(5)R(7)R(19) = 1.627879...,

while

    pi^2/(6(1 + 2^(-7))) > 1.632096....

Therefore the fourth prime is 13.  Conversely

    R(3)R(5)R(7)R(13) = 3528/2125 = 1.660235...,

so this last abundance comparison alone does allow the core.  We have
proved

    a >= 7 and exactly four simple odd primes
      implies S = {3,5,7,13}.                                    (3)

The rational comparisons above are rigorous with `pi > 333/106`.
For example the two positive margins are

    444204/10042175
    5992416/1421059055.

The appearance of this set is structural.  Its odd abundance and
dyadic cost are

    (4/3)(6/5)(8/7)(14/13) = 128/65,
    v_2(4) + v_2(6) + v_2(8) + v_2(14) = 7.

At `a=6` the binary factor is `65/64`, giving the known number 87360.

## The exact residual system in the four-prime branch

Assume the hypotheses of (3), but allow arbitrary other odd prime
powers.  The rows at 5 and 13 supply the unique copies of 3 and 7.
No binary or residual row can supply either prime.  In particular `a`
is even, and every residual full power `X` satisfies

    3 does not divide X+1,    7 does not divide X+1.               (4)

The primes 5 and 13 must each receive their sole copy from the binary
row or from exactly one residual row.  If `B_res` is the abundance of
all residual odd powers, cancellation of the four simple rows gives

    B_res = 65*2^a / (64(2^a+1)),
    sum_res v_2(X+1) = a-6.                                      (5)

The preceding uniqueness already makes `a` even, so this branch has
`a >= 8`.  Hence

    260/257 <= B_res < 65/64.

Every residual exponent is at least two.  Equations (4) and (5) are a
small-abundance repeated-power problem with unrestricted splitting.
They are a concrete target for the residual-abundance machinery.  A
classification of this residual system would settle the entire
four-simple-prime branch, not merely a fixed choice of split prime.

## Further exclusions with exactly four simple primes

The [exact residual check](check_four_simple.py) and
[search at a=20 and 24](check_twenty.py) give
the following unconditional restrictions in the four-prime
case for a≥7.

* The exponent of 11 is two, and a≥28.
* **4 divides a.** The unique supplier of 5
  is a square with one of 14 possible bases, all at most 197.
  Unless that base is 17 or 23, the supplier of 13 is 31².

To see this, for every prime r≥11 other than 13
let k_r be the smallest integer k≥2 with r^k+1
coprime to 3·5·7·13. It suffices to try 2,3,4
since fourth powers are allowed. The product
of 1+r^(−k_r) over all these primes is less
than 1.014627. The checker uses exact rational
arithmetic through N=100000 and bounds the tail
by the product of (1−1/j²)^−1 over integers
j>N, which telescopes to (N+1)/N.

At most one residual row can supply each of 5
and 13. A row supplying 5 can increase this
product by at most 1+1/17², since 11²+1
does not supply 5 and 11³+1 supplies 3.
A row supplying 13 can increase it by at most
1+1/31², since smaller bases at exponent two
do not supply it and 1/11³<1/31². The bounds
also work if the same row supplies both.
Without 11² the factor at 11 is at most
1+1/11⁴. Even with both increases this gives
less than 260/257, so 11² is mandatory.

At a=8 the binary row supplies 257 and 11²
supplies 61, leaving at least three residual
rows for a binary budget of two. At a=12 the
binary row supplies 17 and 241, so 11,17,61,241
are required and there are at most two other
bases. Even using the largest possible factors,
the abundance requires 19², as checked by
allowing 29 and 31 in its absence or 29 with
19 at exponent at least three. But 19² supplies
181, and these six bases together give too little
abundance. This proves a≥16.

## Excluding a twice an odd integer

Suppose a is twice an odd integer. Then 5 is supplied by
the binary row. In particular 5∤a by lifting
from 2²+1. If 3|a, then a≡6 modulo 12 and 13
is also supplied by the binary row. For a≥18
the unmodified upper product is too small.
Otherwise 13 must be supplied by a residual row.
The only sufficient increase at a≥14 comes from
31². Indeed the next possible base supplying
13 at exponent two is 47, and any exponent
at least three gives a gain bounded by 1+1/11³.
Both upper bounds fall short.

After replacing the factor at 31 by 1+1/31²,
the checker shows that for a≥14 the first eight
bases in the following list must occur squared,
and for a≥22 all twelve must occur squared.

    11,19,29,31,41,59,61,71,79,89,101,131

In each case it compares the product
with one specified exponent raised to three.
Since 31²+1 supplies 37, the first eight already
require nine residual rows, excluding a=14.
The twelve force the extra bases

    181,421,37,1741,1861,2521,3121,17,233,5101,8581.

These are distinct and outside the twelve, by
direct division of the successors. The resulting
23 rows require a−6≥23, excluding 22 and 26.
Since a≡2 modulo 4 and 3∤a, the first remaining
possibility is a≥34.

Now 41²+1=2·29² supplies the **entire** power
of 29. No other row can pay 29. Set k_31=2 in
the product above. For each r other than 41
whose least allowed exponent k_r gives
29|r^k_r+1, raise that exponent by one when
forming the upper bound. This is safe even if
the next exponent is itself forbidden.

For N=100000 the product through N is less
than 1.015622. For the tail, every base still
allowed at exponent two must be 1,11,19 or 29
modulo 30 since it is prime and cannot pay 5.
In each consecutive block of 30 integers above
N there are at most four such bases. The sum of
all omitted reciprocals is thus at most

    4/N² + 4/(30N) + 1/(2N²).

Indeed the first two terms bound the sum over
the four progressions by integration, and the
last term covers all remaining inverse cubes.
For a sum t<1 the corresponding product is at
most 1/(1−t). With this tail the exact upper
bound is less than 1.0156231, whereas

    B_res ≥ 65·2^34/(64(2^34+1)) > 1.0156249.

This contradiction proves 4|a.

## The suppliers of 5 and 13 when 4 divides a

Neither 5 nor 13 comes from 2^a+1 since the
orders of 2 modulo them are 4 and 12 respectively.
For a supplier of either prime at exponent at least
three the gain over the original upper product
is at most 1+1/17⁴. Indeed exponent three at
bases below 43 would either fail to pay the
specified prime or pay 3 or 7, and 43³>17⁴.
For exponent at least four the base 11 cannot
pay 5, since 11≡1 modulo 5. Nor can it pay 13
at exponent four, and 11⁵+1 pays 3. At 11 the
first possible exponent above four is thus at
least six, with 11⁶>17⁴.

If 5 were supplied at exponent greater than two,
13 would have to be supplied by 31². Otherwise
the two gains are bounded by 1+1/17⁴ and
1+1/47², too little at a≥16. With 31² supplying
13, both 29² and 41² are again forced by the
product test. Thus the same prohibition on paying
29 applies. If a≥20, the bound 1.0156231 would
only need adjustment for the row paying 5.
Its exponent cannot be four. If it is three,
it can increase the product only if the previous
least exponent at that base was four. This requires
a base at least 109 by the finite test. Exponents
above four cannot increase the product. Hence
the adjusted bound is at most

    1.0156231(1+1/109³) < 65·2^20/(64(2^20+1)).

At a=16 there are at most ten residual rows.
Use the ten largest factors before the 29
restriction, with 31 allowed at exponent two,
and again allow a factor 1+1/109³. This is
also insufficient. So 5 must come from a square.

If 13 comes from a square other than 31² its
base is at least 47, and two gains bounded by
1+1/47² would be insufficient. If 13 comes from
a higher power the gain is at most 1+1/17⁴,
and a supplier of 5 with base at least 37 would
give too little. These comparisons prove the
remaining restrictions.

## Excluding a=16

The binary row supplies 65537. Together with
11² and its recipient 61 this gives three fixed
bases of at most ten, since the residual dyadic
budget is ten. The [checker](check_four_simple.py)
uses the following upper products. In each, a
required base is allowed its largest possible
abundance factor, and an unfilled place may be
given the largest available factor. The target
is 65·2^16/(64(2^16+1)).

If the supplier of 5 has base at least 37, allow
one factor 1+1/37², the factor for 65537², and
the largest eight factors with 31 allowed as a
square. This upper product is too small. Here
the only possible increase for 13 is at 31².
Indeed a different square supplying 13 would
also have to supply 5 or have base at least 109.
In the first case its increase is already counted
and in the second the two gains are too small.
An exponent above two supplying 13 is likewise
excluded when the 5 supplier has base at least 37.

Thus 5 comes from 17² or 23². For a supplier
of 13 other than 31² its factor is at most
1+1/109². This follows for squares by testing
smaller bases, and for higher exponents from
the bounds above.

* **23² supplies 5.** It also supplies 53, whose
  exponent is at least four. If 13 does not come
  from 31², the full upper product with the two
  allowed gains forces 19² and 29². Their
  successors add 181 and 421, leaving just one
  place. Even adding 41² falls short. If 31²
  supplies 13 it also forces 37, whose exponent
  is at least three. In the three remaining
  places, omitting 19² allows at most the factors
  for 29²,41²,59². Including it forces 181,
  leaving at most 29². Both bounds fail.
* **17² and 31² supply 5 and 13.** They also
  supply 29 and 37. The factor at 37 has
  exponent at least three. Now 19² would make
  the product of 11²,17²,19²,31² alone exceed
  the target. If 29² occurs it supplies 421 and
  excludes 41², since the latter would pay two
  more copies of 29. The two remaining places
  give at most the factors at 59² and 71².
  Otherwise 29 has exponent at least four and
  the three remaining places allow at most
  41²,59²,71². Both upper products fail.
* **17² supplies 5 and 31² does not supply 13.**
  The full upper product now forces 19², which
  supplies 181. The four factors at 11²,17²,
  19²,29² would exceed the target, so 29 has
  exponent at least four. The supplier of 13
  must be a new base, as none of the seven
  required bases 11,17,19,29,61,181,65537 can
  pay 13 at an admissible exponent. The test
  through exponent 12 suffices by periodicity
  modulo 3,7,13.

In the last case, the two places besides the
supplier of 13 must include 41². Otherwise even
allowing the three factors at 59²,71²,79² in
addition to the supplier is insufficient. With
41² present, 61 must also occur squared, since
raising its exponent to three leaves too little
even with 59² in the last place. The last base
must be squared and smaller than 131. Indeed
the test with 131² fails, as does the test with
59³. Among smaller available squares neither
59² nor 71² fits since the lower product already
exceeds the target. The remaining choices are
79²,89²,101². Each forces a further base,
respectively 3121,233,5101. It must take the
place of the supplier of 13. Even the factor
for 233² together with 101² is insufficient
in the last case. For the other two, 3121 is
1 modulo 13, and 233 is −1 modulo 13 and 2
modulo 3, so neither can pay 13. This exhausts
a=16 and raises the general bound to **a≥20**.

## Excluding a=20 and a=24

The binary row supplies 17 and 61681 since 2²⁰+1=17·61681.
The residual dyadic budget is 14. The [search](check_twenty.py)
orders the possible powers X=pᵉ by size. It starts with the
464 powers up to B=10⁷ with e≥2, p≥11, p≠13 and
gcd(X+1,21)=1. For a=24 the binary row supplies 97, 257
and 673 since 2²⁴+1=97·257·673. The residual budget is
18 and the search starts with the 173 powers up to B=10⁶
under the same conditions. Each choice uses v₂(X+1) units of the budget.
The odd factors of X+1 add to the required multiplicities of
their primes. The search rejects excess payments to 5 or 13
or to any base whose exponent is already fixed.

With m units left and h required bases still unchosen, at most
m−h further bases can be new. For an upper bound, take each
eligible base at its smallest remaining power. Keep the largest
factors 1+1/X, using at most m−h new bases and at most m
factors altogether. Fill unused places with 1+1/B. This
relaxation ignores future obligations and any extra dyadic
cost. All products use integer bounds scaled by 10³⁶, rounded
outwards at each step.

Exactly 44 prefixes survive at a=20 and 12,204 at a=24.
The checker verifies that each has already supplied 5.
At a=24 the payment to 13 can still be outstanding.
For each prefix the checker enumerates the least remaining
power X. Write H for the scaled upper bound on the current
product and L for the scaled lower bound on the target.
The checker verifies H<L at every surviving node. Since

    H ≥ L(1+1/X)^(−m) ≥ L(1−m/X),

the next power satisfies X≤mL/(L−H). This gives a finite
enumeration even for a spare base.

At each node with all remaining powers above C, bound
the contribution of each required but unchosen base p by
1+1/x, where x is the smallest power of p above C with
exponent at least two and at least the number of copies
already supplied. For each of the m−h spare places allow
1+1/C. If no spare place remains, every prime divisor of
x+1 must belong to the chosen or required bases or be 2
or 13. Increase x to the next power whenever that support
test fails, stopping at the first power at least 10¹⁶
if necessary. This stopping rule only weakens the bound.

For each trial X, count the new base if any, the extra
dyadic cost v₂(X+1)−1 and each distinct new prime in
the odd output after paying 13 if applicable. These
consume separate spare places. Reject if their sum
exceeds m−h. Reapplying these tests exhausts every
prefix. Hence a≥28.

## A finite list for the supplier of 5

Write s² for the unique supplier. If s≥37, a common
supplier of 5 and 13 would give at most
1.014627(1+1/37²), below the target. For a different
supplier of 13 other than 31², the gain is at most
1+1/109². Every other square below that base paying 13
also pays 5, and the higher-power bound above is smaller.
Even 1.014627(1+1/37²)(1+1/109²) falls short.
Thus s≥37 forces 31². The base 43 is impossible since
25 divides 43²+1.

For s≥47 the product test forces 19², 29² and 41².
Indeed, replacing any one of these squares by a cube in
the bound 1.014627(1+1/31²)(1+1/47²) gives too little.
Since 41²+1=2·29², every other row must avoid 29.
Repeating the restricted upper product with cutoff 10⁶
gives less than 1.0156221 before the exceptional gain
at s. The [checker](check_four_simple.py) rounds each
factor product upwards and uses the same tail estimate
as above.

Suppose s≥223. Put U=1.0156221(1+1/223²) and
L=65·2²⁴/(64(2²⁴+1)). Replacing either 89² or
149² by a cube in U gives less than L, so both squares
are necessary. There are two cases.

* If 17⁴ and 251² occur, then 89²+1=2·17·233,
  149²+1=2·17·653 and 251²+1=2·17²·109 supply
  all four copies of 17. In the product already
  reserving 29 for 41, increase the minimum exponent
  by one wherever its power would also supply 17,
  except at these three bases. This gives an upper
  bound below 1.0156034 before allowing the exception
  at s. Even 1.0156034(1+1/223²) is below L.

* Otherwise the loss from the missing factor multiplies
  U by at most

      D=(1+1/17⁵)/(1+1/17⁴).

  Indeed replacing 251² by 251³ gives a smaller ratio.
  Replacing any one of 37³, 179² or 401² by its next
  power in UD gives less than L, so all three are
  necessary. Now 31²+1=2·13·37, 179²+1=2·37·433
  and 401²+1=2·37·41·53 exhaust the exponent of 37.
  Reserving 37 for those three bases in addition to
  reserving 29 for 41 gives a bound below 1.0156157.
  The increased exponent tests leave the factors at
  17 and 251 unchanged, so the loss D still applies.
  The resulting 1.0156157(1+1/223²)D is below L.

In both cases the exceptional factor at s is allowed
in full even when the restricted product already counts
a smaller factor for that base. Thus s<223. For s≥47,
require 5 to divide s²+1 and exclude divisibility by
7, 13, 25 and 29. The resulting list, including the
smaller cases, has 14 bases.

| Square base s | Lower bound on a |
|---|---:|
| 17, 23, 37, 53, 67 | 28 |
| 97 | 36 |
| 103, 113, 127, 137 | 40 |
| 163, 167, 173 | 44 |
| 197 | 48 |

For these last bounds, when s≥47 the checker starts
with s, 31 and 41. It adds every permitted square at
base r≤199 whose replacement by a cube in
1.0156221(1+1/s²) would give less than L. It then
counts the union of these bases and the odd prime
divisors of their outputs, excluding 5 and 13.
Each distinct base costs at least one of the a−6
remaining dyadic units. For each tested multiple of
four from 28 to 44, add all prime divisors of 2^a+1
by trial division. In particular at a=36 the binary
output is 17·241·433·38737. Counting all four factors
raises the bounds for s=163 and 167 to 40. At a=40
and s=197 the union already contains 36 bases, above
the budget of 34.

## One spare prime and two incompatible residues

The same argument works for an arbitrary set of fixed
bases when the following conditions hold. Suppose 17
is present with exponent divisible by four. Put
k=v₂(e₁₇)≥2. The odd integer

    Y_k = (17^(2^k)+1)/2

divides the odd part of the output at 17. Every prime
r dividing Y_k has order exactly 2^(k+1) for 17, and
therefore r≡1 mod 8. This allows a support test even
when the exponent at 17 is unknown.

For (s,a)=(97,28) and (137,36), the known bases
fill the budgets of 22 and 30. None can divide Y_k.
The [checker](check_four_simple.py) tests all powers
2^k with 2^(k+1)≤r−1 at each known prime r. In
these cases and the ones below, 17 is required by
89²+1. Its exponent is even since 17≡2 mod 3,
and an exponent 2 modulo 4 would supply 5 again.

For s=103,113,127 at a=32 there are 25 known bases
in a budget of 26. For s=173 at a=40 there are
33 in a budget of 34. In the first three cases no
known base can divide Y_k. In the last case the
only exception is 257 at k=4. But

    Y₄ = 257·1801601·52548582913,

where the last two factors are coprime to one another
and to every known base. This would require two spare
bases. Thus in all four cases Y_k=r^d for the one
remaining prime r and some d≥1.

Both 11² and 71² are forced. The binary row and
even powers cannot supply either prime, since both
are 3 modulo 4. The simple rows supply neither.
For each known base p with exponent still free,
the checker rules out odd exponents when p+1 would
supply 3, 5, 7 or 13. Otherwise it checks whether
p is a quadratic residue at both 11 and 71, which
also rules out supplying either prime. The exceptions
are excluded as follows.

* The odd parts of 421+1 and 5101+1 are 211 and
  2551, respectively. Neither is known or 1 mod 8.
* At s=173, 73 can supply 11 only with exponent
  divisible by 5, and cannot supply 71. But 73⁵+1
  has prime factor 19441. The odd part of 4278255361+1
  is the prime 2139127681. Neither prime belongs to
  the known set or has power-of-two order for 17.

Thus r must supply both 11 and 71. Its exponent
must be odd, so r is a quadratic nonresidue at both.
Consequently Y_k=r^d has the same quadratic character
at both primes, regardless of d. Yet the pairs
17^(2^k) modulo 11 and 71 repeat from k=2 with
period four. The characters of Y_k over this period are

    (+1,−1), (−1,+1), (+1,−1), (−1,+1).

This contradiction excludes all four one-spare cases.

## Counting additional bases by quadratic characters

The [rank argument](CharacterRank.md) excludes a=32 at s=97,
a=36 at s=103,113,127, a=40 at s=163,167 and a=44 at s=197.
It also forces at least four additional primes for every a
when s≥137, outside the union of the forced square bases
and the prime factors of their outputs.

## The two smallest suppliers of 5

The [product check](check_four_simple.py) gives a sharper
ordinary upper bound 1.014618, using the cutoff 10⁵ and
the residue-class tail with no reservation at 29. If 13
is supplied by a row other than 31², its gain is at most
1+1/109². For s=17 this forces 19², since 19³+1
is divisible by 5 and 7 and even allowing 19⁴ gives
too little. Then 29² is impossible because the four
squares at 11, 17, 19 and 29 already exceed 65/64.
The base 29 is required by 17²+1, and its exponent
is at least four since 29³+1 is divisible by 3.
For s=23 the same upper product forces both 19² and 29².

Now let s=17 with 31² supplying 13. If 19² occurs,
the four factors at 11, 17, 19 and 31 already have
product greater than (65/64)/(1+1/76002).
Every other residual power must therefore exceed 76002.

Otherwise use 19⁴ in the upper product. This forces
29². Since 17²+1 already supplies one copy of 29,
41²+1 would overpay it. Also 41³+1 is divisible by 3,
so the bound becomes

    1.014618(1+1/17²)(1+1/31²)
        · (1+1/19⁴)/(1+1/19²) · (1+1/41⁴)/(1+1/41²).

Replacing any of 59², 61², 71² or 79² by a cube
now drops below the target, forcing all four squares.

In every four-simple-prime branch, 11² requires at least
one further odd exponent of size at least three. Neither
the binary row nor any even power can supply 11, since
−1 is a nonsquare modulo 11. The four simple rows
contribute no copies of 11. The same restriction applies
to every residual base congruent to 3 modulo 4.

## What escaping abundance forces

Use natural logarithms in this section.  For a family of unitary
perfect numbers suppose there are cutoffs `T -> infinity` and a fixed
`delta > 0` such that

    sum_(p in S, p >= T) log(1 + 1/p) >= delta.                   (6)

The full tail `A(T)` in [CommonSupply](CommonSupply.md) is then at
least `delta`.  Its global estimate implies that, for every fixed

    1 <= b < exp(delta),

the primes `q` receiving payments from at least `T^b` distinct simple
odd suppliers satisfy

    sum 1/q >= log log T - O_(delta,b)(1).                        (7)

Every distinct supplier contributes at least one copy, so these same
primes have

    e_q >= T^b.

Consequently (7) gives the more intrinsic necessary condition

    sum_(q : e_q >= T^b) 1/q >= log log T - O_(delta,b)(1).       (8)

This turns escaping exponent-one abundance into divergent harmonic
mass at enormous exponents.  It is stronger than a statement that one
large exponent or one highly split prime must occur.

If (6) fails for every positive `delta`, diagonal extraction leaves a
tight limiting collection of fixed simple primes carrying the lower
bound (1).  This is the alternative described in CommonSupply as an
infinite product concentrated on fixed powers.  The calculation here
shows that it cannot be dismissed as a negligible part of the total
abundance.  In the smallest-support case it is exactly the
`{3,5,7,13}` core.

## The remaining global lemma

There are now two precise routes for a general obstruction.

1. Prove a uniform high-exponent harmonic bound contradicting (8),
   for example

       sum_(q : e_q >= M) 1/q = o(log log M)

   uniformly over unitary perfect numbers.  Even a coefficient
   strictly below one at `M=T^b` would close the escaping arm after
   matching the constants.

2. Prove that a sequence with `a -> infinity` cannot have its simple
   abundance tight on fixed primes.  Equivalently, force a positive
   tail as in (6).  In the first finite case this reduces to the exact
   residual system (4)--(5).

Neither assertion is proved here.  The gain is that these are global
targets.  They do not assume one split prime, bounded support, bounded
exponents, or a prescribed supplier tree.  The first is naturally
suited to the exponent-product and height estimates, while the second
is naturally suited to exact abundance gaps and fixed-core
cancellation.
