# Closed trees at 3 and prime binary exponents

Let n be unitary perfect, a=ν₂(n) odd, and 3 the only
odd prime dividing more than one row X_r+1, counting
the binary row. Write X_r=r^ν_r(n) and e=ν₃(n).

**If e=7,11 or 13 then a is prime and a≥37.**
At e=7 the exact power 31 must occur. At e=19 the same
conclusion on a holds unless its largest prime divisor
q≥37 has a group paying six copies of 3, with seven
copies left for the other groups and extra direct supply.
In that exception one of the two collections contains
17 and the other contains all of 47,53,127. The
[classification below](#the-composite-case-at-19)
further restricts the possible shapes of a.

These are necessary conditions. The [checker](check_closed_three.py)
uses the finite gaps of [ThreeLayers](ThreeLayers.md)
and the exact prime-power test of [WholeGap](WholeGap.md).

## Removing the tree at 3

The full successors starting from 3^e force the following
rows, with 3 itself omitted from the table. At every
non-3 base the supplier is unique. The checker verifies
closure, distinct prime bases and the indicated total of
copies of 3 paid inside the tree.

| e | Other rows | Internal copies | B |
|---:|---|---:|---:|
| 7 | 547,137,23 | 2 | 4 |
| 11 | 67,661,17,331,83,7 | 3 | 7 |
| 13 | 398581,17,19,617,5,103,13,7 | 4 | 8 |
| 19 | 2851,101917,23,31,131,389,11,5,13,7 | 5 | 13 |

Here B=e−1−(internal copies). All other odd rows form
a forest with root product (2^a+1)/3^(1+ν₃(a)) and
3 payments totalling B−ν₃(a). Indeed each other row
has a unique parent unless supplied by the binary row.
Following parents strictly increases the power until
reaching a root. The bases in the table are unavailable
and 5,7 are simple by [ThreeChains](ThreeChains.md)
for a≥9. At a=1,3,5,7 the binary roots other than 3
are absent, absent, 11, 43 respectively, and 43 pays
11. These supply too few copies or repeat a tree base.

## Two abundance targets

Let q≥37 be the largest prime divisor of a. All prime
factors of F_q=(2^q+1)/3 have order 2q, hence exceed
q and cannot lift. Take these full powers as roots of
one group, and let j be the copies of 3 paid in it.
Write D(i)=3^i/2^⌊log₂(3^i)⌋. If a>q the other roots
have product (2^a+1)/((2^q+1)3^ν₃(a)). Cancellation
gives the two abundances

    A_q = D(j+1)/(1+2^−q),
    A_rest = D(B−j)(1+2^−q)/(1+2^−a).

Indeed each expression is in [1,2), which fixes its
power of two uniquely. The factors D(i) used here are
dyadic rationals and none is within 2^−37 of the
upper endpoint. The remaining group pays at most
B−j copies of 3, including the possibility of fewer
when 3 divides a.

If B=j then 3∤a and the residual abundance is
(1+2^−q)/(1+2^−a). The [leaf bound](ThreeLayers.md#the-largest-prime-divisor)
excludes this for a>q. Otherwise the targets are in
the one-sided intervals D(j+1)[1−2^−37,1) and
D(B−j)[1,1+2^−37). The [exact search](check_closed_three.py)
uses at most j and B−j copies, respectively, and
always excludes the bases in the corresponding tree.

* **e=7.** The first two gaps of ThreeLayers exclude
  j=0,1. For j=2,3,4 the first target forces 31 by
  testing its absence. With 31 unavailable to the
  other group, its target is excluded for B−j=1,2.
* **e=11.** The first target for j=2 would require
  both 5 and 7, impossible since 7 is in the tree.
  For j=3 it requires 5 and 31. Their absence in
  the rest excludes B−j=4. For j=4,5,6 the second
  target is excluded directly.
* **e=13.** Again j≥3 since 7 is in the tree.
  The first target excludes j=4, and the second
  excludes j=3,5,6,7.
* **e=19.** The first target excludes j=1 through
  5, and the first gap excludes j=0. The second
  excludes j=7 through 12. For j=6 both groups
  must meet each of {17,47}, {17,53}, {17,127},
  by separate absence tests. Disjointness gives the
  stated restriction.

## The composite case at 19

Retain q≥37 and suppose a>q. The group at q pays
six copies of 3. The other groups and extra direct
copies have budget seven.

* If q² divides a, then **a=q²**.
* If 3 divides a, then **a=3q**.
* Otherwise **a=pq with 37≤p<q**. If q divides
  2^p+1, it is a proper factor of (2^p+1)/3.
  If q∤2^p+1, at least one of **2^p−1 and
  2^(p+2)−1 is prime**. If q−p≥8, the first must
  occur in the mixed group and **q≤2p−3**. If it is
  absent then q−p is 2 or 6. The verified Mersenne
  search gives p≥3217 for all unlifted pq.

For e=7,11,13, a prime (2^a+1)/3 forces a−2
prime and (2^(a−2)+1)/3 composite. The same
restriction holds at either unchanged prime index
paying six copies in the composite case at 19.

### The square and the factor 3

At index q² the root product is (2^(q²)+1)/(2^q+1),
unchanged since no larger prime can lift into it.
For i payments the target is

    D(i)(1+2^−q)/(1+2^(−q²)).

The existing second-target checks exclude i=1 through
6. For i=0 the leaf bound at q applies directly.
Thus i=7, exhausting the budget with 3∤a. If a>q²
the other forest would have root product
(2^a+1)/(2^(q²)+1), excluded by the same leaf
bound at the odd index q².

If 3 divides a, the index 3q has unchanged root
product (2^(2q)−2^q+1)/3. In particular q cannot
lift from index 3 because q∤9. The budget there
is at most six. For i payments the target is

    D(i+1)/(1−2^−q+2^(−2q)).

The new upper-side tests exclude i=0 through 5,
since the multiplier is between 1 and 1+2·2^−37.
Thus i=6, ν₃(a)=1, and any remaining forest would
have root product (2^a+1)/(2^(3q)+1). Again the leaf
bound at 3q excludes a>3q.

For a=3q the two groups each meet {17,383} and
each of {17,47}, {17,53}, {17,127}. The group
without 17 therefore contains 47,53,127,383. The
other must contain 271 by testing the absence of
271 together with 47,53,127. If this latter group
is at 3q it must also contain 541 by the same test.

### Two distinct prime factors

Suppose 3∤a, q²∤a and p is the second largest
prime divisor. First take q∤2^p+1.
The first index p is unchanged since only q could
lift into it. It pays at least six copies. For
p≥37 this follows by the first-target tests. For
5≤p<37 the additional checks at D(j+1)/(1+2^−p)
exclude j=0 through 5. The index pq is unchanged as
well. No larger donor is possible, and loss of a
factor q would require q|2^p+1. Its target for
zero payments is

    (4/3)(1+2^−p)(1+2^−q)/(1+2^(−pq)),

excluded by the zero-copy gap. It therefore pays
one copy, leaving exactly six for p and none for
any other group. If a>pq the remaining root product
is (2^a+1)/(2^(pq)+1), again impossible by the
leaf bound. This proves a=pq in the unchanged case.

Now let q|2^p+1, so that q moves one copy from pq
to p. The product of the two assigned root products
is still (2^(pq)+1)/(2^q+1). The two groups together
must pay at least one copy, since otherwise the leaf
bound at q excludes their union.

In either case p<37 is impossible. The paths in
[ThreeLayers](ThreeLayers.md#smaller-prime-divisors)
and its [small-index checker](check_three_layers.py)
apply at p with exactly the same valuations, whether
or not q lifts. The paths force another supplier of
5 or 7 for p=11 through 31, including all the lifted
choices tested there. At p=5 the root 11 is already
in the closed tree and cannot lift since q≥37. At
p=7 the path 43→11 repeats that base, unless q=43,
when 43² supplies 25.

Take p≥37 in the lifting case. If p² divides a,
the index p² is unchanged since q has first index p
and p cannot lift from index 1. The square argument
used at q² gives at least seven copies there, leaving
none for p and pq. Thus p²∤a.

If another prime r<p divides a, both rq and rpq
are unchanged. A donor must exceed the index it
gains at. Neither q nor p can lose copies from these
indices since q lifts only from p and p cannot lift
from an index containing q. At rq the zero-copy
target exceeds 4/3 and is less than 2 as above.
At rpq the target for j copies is

    D(j+1) (1+2^−rp)(1+2^−rq)(1+2^−pq)
    / ((1+2^−r)(1+2^−p)(1+2^−q)(1+2^−rpq)).

For r≥37 this lies in D(j+1)[1−2·2^−37,1).
For smaller r it lies within relative error 2·2^−37
of D(j+1)/(1+2^−r). The corresponding gap tests
exclude j=0 through 5. Thus rq and rpq together
cost at least seven, again leaving none for p and
pq. This completes the proof of a=pq.

If q=(2^p+1)/3 the group at p has just the root
q². Its target for j payments is
D(j+2)/(1+2^−p)². It cannot exceed the combined
target D(7)(1+2^−q)/(1+2^(−pq)). For 0≤j≤7
this leaves only j=5. The lower-side gap for five
copies at D(7) excludes that case as well.

### A required Mersenne prime

Suppose q∤2^p+1. Put x=2^p, y=2^q. The mixed
index pq pays one copy of 3. Its abundance is
A=(1+1/x)(1+1/y)/(1+1/(xy)). If 2^p−1 occurs
then it is prime and y<2x², since otherwise
A<1+1/(x−1). Assume this power is absent.

Use the paths of the [small-residual estimate](ThreeLayers.md#the-small-residual-at-even-squarefree-indices).
Here log A≤1/x+1/y and log A≥1/x−1/x².
Every row exceeds 3x/4 since A−1<4/(3x).
Consequently t≥p−1, and the same leading terms
give the same relative correction at most 4/x.
In bounding omitted rows the first merger above
a leaf z has successor at least 3xz/2. Its chain
costs at most 2/(3xz/2−2), so the total omitted
cost is at most 4/x² using ∑1/z≤2 log A≤5/(2x).
Thus

    1−1/1024 < α < 1+2^(p−q).

The uncharged leaves are distinct Mersenne primes,
with odd prime indices p+2k, k≥1. Each contributes
at most 2·2^−2k counting its entire retained path.
This upper bound still holds if a later row pays
the single copy of 3. One of p+2 and p+4 is
divisible by 3. Thus the uncharged paths together
contribute at most 2/3−1/8.

There must be a charged leaf 3·2^t−1 with t=p−1
or p. Indeed if t≥p+1 its path contributes at most
1/3, and if no leaf is charged there is no extra
path. For the charged leaf the first upward step,
if present, has even cost u since its successor
is 2 modulo 3 and no further payment of 3 is
possible. All later costs on this path are odd.

If p≡1 modulo 3 the indices p+2 and p+8 are
composite, so the uncharged paths contribute at
most 1/6−1/128. For t=p the charged path gives
at most 1/2. For t=p−1 the first cost u=2 is
impossible since 3·2^(p+1)−5 is divisible by 7.
Thus u≥4 and the charged path contributes at
most 2/3+1/12. Both cases contradict the lower
bound. Hence p≡2 modulo 3. Now p+4 is composite,
and omitting p+2 would leave at most 1/24−1/512
from uncharged paths since p+10 is also composite.
For t=p the charged path gives at most 1/2, and
for t=p−1 with u≥4 it gives at most 2/3+1/12.
The remaining case t=p−1, u=2 starts with
3·2^(p+1)−5. Its next two steps cannot both cost
one. Otherwise the successive powers would be
3·2^(p+2)−11 and 3·2^(p+3)−23. The first is
divisible by 5 if p≡3 modulo 4, the second if
p≡1 modulo 4. Thus the charged path misses
at least the term 1/24 at offset p+3 from the
full geometric sum of one. This proves that the
Mersenne leaf at p+2 is required.

For q≥p+6 the upper bound is at most 1+1/64.
For p≡1 modulo 4 the leaf with t=p is divisible
by 5 and impossible. For p≡3 modulo 4 and t=p−1,
if the Mersenne leaf at p+2 exists, its contribution
1/4 forbids u=2. The step u=4 is impossible since
3·2^(p+3)−17 is divisible by 5. This leaves u≥6.
The first upward step from the Mersenne leaf cannot
cost one, as its 1/8 term would overshoot. It costs
an odd number since the 3 payment is used. Cost
three is impossible since 2^(p+5)−9 is divisible
by 7. Hence the total is at most

    2/3 + 1/48 + 1/4 + 1/64 + 1/24 < 1−1/1024.

The small divisors here cannot occur since 5 and 7
already belong to the closed tree.

### Forced parents

Continue with q≥p+6 and the power 2^p−1 absent.
In particular these hypotheses hold for q≥2p+1.
Write M=2^(p+2)−1. The preceding argument gives
M prime and p≡2 modulo 3. The two paths beginning
at M and at the charged leaf have the following
forced initial rows, in upward order.

* If p≡5 modulo 12, the charged path begins
  3·2^(p−1)−1 → 3·2^(p+3)−17.
* If p≡11 modulo 12, the charged path begins
  3·2^p−1 → 3·2^(p+2)−5 → 3·2^(p+3)−11.
  The other begins M → 2^(p+3)−3 → 2^(p+4)−7.

For the first case, u=2 and costs one and three
above M are excluded as in the preceding argument.
If u≥6 or the charged path ends at its leaf, the
same upper bound 191/192 applies. Thus u=4.
If p+6 is composite, the uncharged paths besides M
contribute at most 1/96, starting at p+8 or later.
If the next charged-path cost is not one, the
total is at most

    2/3 + 1/24 + 1/96 + 1/4 + 1/64 + 1/96 = 191/192.

So the additional row 3·2^(p+4)−35 is then forced.
The residue p≡1 modulo 5 makes the u=4 row divisible
by 31. The residue p≡4 modulo 5 makes p+6 composite
and the additional row divisible by 11. Both bases
are already used. Since p and p+2 are prime this
leaves **p≡17 modulo 60**.

For p≡11 modulo 12 the charged path must start
with cost two and then one. Without the first cost
its contribution is at most 1/3+1/24, and without
the second it is at most 1/3+1/12+1/48. Even adding
1/2 for the M path and 1/24 for all others falls
short. The M path must start with two unit steps.
Otherwise its contribution is at most 1/4+1/8+1/32,
insufficient even with 1/2 for the charged path
and 1/24 for the rest. The first charged leaf is
divisible by 19 for p≡23 modulo 36, and by 23 for
p≡47 modulo 132. The first parent of M is divisible
by 23 for p≡71 modulo 132. These residues are excluded.

All the displayed powers are primes. For a charged
leaf Z=3·2^t−1 with t≥36, its residue 7 or 5
modulo 8 forces odd exponent. If Z=b^k then b+1
divides Z+1 and has the same 2-adic valuation t.
Thus b≥2^t−1 and k≥3 is too large. For a unary
parent Z=2^u Y−1 with prime child Y and odd
exponent, the same reasoning gives b+1=2^u
or 2^u Y. The first is impossible for u=1,2,4
since b would be 1,3 or 15, and the second gives
k=1. The only possible even exponent among the
displayed parents is at 2^(p+4)−7, where a square
is excluded by [Nagell's theorem](https://archive.ymsc.tsinghua.edu.cn/pacm_download/116/6967-11512_2007_Article_BF02592006.pdf#page=1).

### Excluding every gap of at least eight

The following finite calculation uses only residues and
the early path weights. It applies for q≥p+6 with
2^p−1 absent. Set h=q−p and retain the notation
α for the leading sum. A sharper estimate is

    1+2^−h−10/x ≤ α < 1+2^−h.

Indeed log A≥1/x+1/y−1/x² by expanding its three
logarithms, since y≥4x. The upper bound on the
retained part is α/(x−4), and the omitted part
costs at most 4/x². The stated lower bound follows.

The mixed group cannot use any of
5,7,11,13,17,23,31,127 as a base. The closed
tree owns all but 17 and 127. Both groups at
p and q pay six copies, so both meet {17,127}
by the first-target checks. Hence both bases
are used outside the mixed group. If a row is
divisible by 19 then it is a power of 19. Its
exponent must be even, since 19+1 pays 5, so
the row is 1 modulo 8 and 1 modulo 5.

The [offset checker](check_mixed_offsets.py) uses
the period K=27720 for powers of two modulo those
odd primes and 19. Reduction modulo 8 is also
valid since every starting exponent exceeds three.
It tests the 1080 classes of p modulo K satisfying
the necessary conditions on p,p+2 and the preceding
congruences p≡11 modulo 12 or p≡17 modulo 60.
For h≤20 it also requires gcd(p+h,K)=1.

At offset e=t−p a retained row has weight b·2^−e/3
with b=1 on the charged path and b=3 elsewhere.
All further steps on the two forced paths have odd
costs. The same holds on new paths since their leaves
are Mersenne primes and the charge is spent. The
checker begins at offset 4 or 5 after the forced
prefixes. At each offset it tries every subset of
paths that can advance by an odd cost, checking
the actual successor residues. It also tries a new
leaf for even e if gcd(p+e,K)=1. This includes all
possibilities since distinct Mersenne leaves have
distinct prime indices. It allows arbitrary stopping,
including stopping at the first branch.

In units 1/(3·2^e) the outstanding target before
offset e is an integer deficit plus 3·2^(e−h)
when e<h, and just the integer deficit thereafter.
The initial integer deficits are 2 at offset 4
and 10 at offset 5. Each chosen row subtracts b.
After offset h−1 add 3 when doubling the deficit
for offset h. A negative integer remainder is
impossible except for −1 at h−1, where the extra
1.5 still leaves a positive remainder. For e≤20
the error in these units is less than one, since
3·2^20·10/x<1. Thus the integer deficit cannot
exceed the following integer upper bound for
the remaining weights.

For an existing path last seen at j the maximum
is 2b if e−j is odd and b otherwise, by the
geometric sum from the first permissible offset.
Each future leaf and its path contributes at most
six units at its own starting scale. Summing over
all even starts gives at most 8 for even e and
4 for odd e.
These bounds include the entire tail beyond offset
20. For h≥22 the same test works with no extra
term inserted through offset 20. The integer
remainder cannot become negative since the
extra term is at most 3/4 in these units.

The checker finds no surviving classes for
h=8,10,12,14,16,18,20 or h≥22. At h=6 it
leaves 18 classes, all p≡17 modulo 60.
This proves the claim without any bound on p.
If the leaf 2^p−1 is absent then p≡2 modulo
3 by the earlier argument, so h=4 is impossible
since q would be divisible by 3. If the leaf
occurs then q<2p as already shown. The
[40-offset refinement](SmallMixedGap.md) treats
both gaps 2 and 6, leaving eleven classes modulo
27720 for each.

### The boundary q=2p−1

Suppose 2^p−1 occurs in the mixed group and
q=2p−1. This leaf cannot be a root since its order
for 2 is odd. With x=2^p and y=2^q=x²/2,
remove its abundance factor. The remainder is

    R=(1−1/x²)(1+1/y)/(1+1/(xy)).

Thus 1/2−2/x < y log R < 1/2, by the logarithm
bounds or direct expansion. All other powers exceed
2y. Measure the retained paths on the scale y, using
the same convention as above. Treat the removed
leaf as a possible starting child, with its own
contribution omitted. If it has a unary parent,
that first row is

    3^i 2^u (x−1)−1,     i=0 or 1,

with leading term 3^i 2^(p+u). For i=0 the cost
u is odd since x−1 is 1 modulo 3. All other
ordinary leaves are Mersenne primes above 2y.
The single charge may be used on a leaf, on the
special parent, at a later unary step, or outside
the retained paths.

Write β for the sum of y divided by the retained
leading terms. Each relative correction is at most
1/x+2/y<2/x by geometric summation. To bound
omitted terms, at each merger choose a child other
than x−1 if present. For the leaf z on the resulting
path the first merger has successor at least
2(x−1)z, and the subsequent reciprocal sum is
at most 2/(xz) including the merger. The omitted
sum is at most 4 log R/x, using the other leaves
only. Hence

    1/2−10/x < β < 1/2.

The [parent checker](check_mersenne_parent_gap.py)
uses the same residues and forbidden bases as the
previous test. It starts at offset zero from q,
since a charged start at offset −1 would alone
give 2/3. At each offset e it allows any subset
of current paths to advance. On a path without
the charge the cost must be odd unless this step
uses the charge. The step immediately after the
charge has even cost, and later costs are odd.
In addition to new leaves it allows the special
parent, at most once. Its cost is q−p+e and
the parity condition for an uncharged parent
is therefore that e be odd.

The initial deficit is 3/2 in units of 1/3.
Each step subtracts its weight, one after the
charge or three otherwise, and the deficit
doubles at the next offset. A nonpositive
remainder is impossible by β<1/2. For each
existing path the remaining capacity is at
most twice its weight if eligible at the
current offset and its weight otherwise.
Future uncharged leaves and their paths add at
most eight units at even offsets or four at odd offsets.
The special path, if still available, adds
at most six at odd offsets or three at even
offsets before a possible charge. A charge
can add at most two further units, even if
it starts a new path. This includes all
later offsets. The deficit at every tested
scale is a multiple of 1/2, and the error
3·2^18·10/x is below 1/2. Thus a deficit
exceeding the integer capacity is impossible.

All 1,620 classes of p modulo 27720 with
gcd(p(2p−1),27720)=1 fail by offset 18.
This proves q≤2p−3 for unlifted pq.

### Single prime roots

The prime-index tests above also work for any odd
m with the same forest restrictions, root product
the part of 2^m+1 coprime to 3, and a total of
B copies of 3 counting the payments and ν₃(m).
No part of the proof needs the forest to start at
the binary row. In particular for e=7,11,13 it
forces m prime and m≥37.

For e=19 with budget six the same conclusion
holds. A largest prime divisor at least 37
requires all six payments by the first-target
checks. The leaf bound then excludes any
remaining groups. Smaller largest primes
are excluded by the paths below, since they
repeat a closed base. For 5 and 7 the
paths to 11 suffice, and for powers of 3
the divisor 9 forces 19→5. The indices
1 and 3 supply too few copies.

If a prime index t in either setting has a
single prime root C_t=(2^t+1)/3, its successor
is 4C_(t−2). Removing that root gives exactly
the same forest data at m=t−2, including the
budget because ν₃(C_m)=ν₃(m). Hence t−2
is prime. A second such removal would force
t−4 prime, impossible since one of three
consecutive odd indices is divisible by 3
and all exceed 3. Consequently C_(t−2) is
composite. In particular if a=pq and q=p+2
with q∤2^p+1, the group at q cannot have
prime C_q, since its successor would also
pay the already supplied roots of C_p.

### Numerical bounds for the remaining gaps

The [GIMPS milestones](https://www.mersenne.org/report_milestones/)
report verification of all indices below 84,535,393.
From the [GIMPS list](https://www.mersenne.org/primes/)
the [arithmetic check](check_mixed_parents.py) takes
all 43 Mersenne indices m in that range with m≥39.
Only eight have p=m−2 prime. The congruences leave
p=1277 alone, and 421 divides 3·2^1276−1. Hence
p≥84,535,391 for h=6 with 2^p−1 absent.
The same lower bound at h=2 follows from the
[separate short-gap check](check_small_mixed_gap.py).
The numerical bound uses
the published search coverage, while the path and
residue restrictions are independent of that search.

For the other alternative, 2^p−1 prime, the checker
uses the same 43 indices as p. At 61 and 127 the
quotient C_p=(2^p+1)/3 is prime by the order
certificates described in [ThreeLayers](ThreeLayers.md#prime-indices-below-103).
Its successor is 4C_(p−2), supplying 2833 at 61
and 11 at 127. The former supplies 13. Both 13 and
11 already belong to the closed tree.

For twenty more indices the checker exhibits a prime
root r with 2^p≡−1 modulo r but not r². Since
r>2p>q in this branch, the power at r is exactly r.
The verified paths from r either repeat a closed
tree base or, at p=21701, force four copies of 3
through 43403→3617. The group at p must also
contain either 17 and 383, or 47 and 53, by the
same absence checks as the group at q. These pay
at least three more copies, exceeding six. The
smallest surviving index is 3217. Thus throughout
the unlifted case p≥3217, with the larger bound
when the mixed group lacks 2^p−1.

For p below 84,535,393 the same check also excludes
2p−q=3,7,9,13,17. For these fixed odd distances d,
the parent calculation uses the target 1−2^−d in
place of 1/2, by the same expansion of log R. The
error is still less than 10/x. A charged start at
offset −1 is now possible, and the checker includes
both its placements, as a new leaf or above 2^p−1.
The only survivors among the 21 indices at these
five distances are p=2976221 at d=9 and p=11213
at d=17. The respective groups at q have simple
roots 142858393 and 44819 supplying 7 and 5,
already in the tree. The five exclusions use
the published search range, unlike the exclusion
of d=1.

## Smaller prime divisors

Here q<37. The same first-index argument holds for
q≥11. The [small-index paths](ThreeLayers.md#smaller-prime-divisors)
exclude 23,29,31 by at least five payments for 23
or two suppliers of 5 for 29,31. In the 23 case
the path also supplies 17 and 5, conflicting with
the tree at 17 for e=11 and at 5 for e=13,19.
For e=7 the budget is four.
At 11,13,17,19 the first group pays exactly three
copies, and includes either 5 or 7. Thus e=7 is
impossible for a=q. For a>q the remaining target
is (3/2)(1+2^−q)/(1+2^−a), excluded by the
one-copy gap with either 5 or 7 absent.

For e=13,19 the first group at 11,13,17,19 would
supply 5 or 7 again. At e=11, the indices 17,19
would supply 7 again. At 11 or 13 the three copies
are insufficient for a=q. If both divide a, the
two groups supply 683 separately since 683∤a.
For q=11,13 and a>q the following paths exclude
all other cases. Each starting factor exceeds q and
occurs to the first power at the displayed index,
so no lifting is possible. The checker verifies
the divisions.

| Divisor of a | Forced path or conflict |
|---:|---|
| 33 | 67 already in the tree |
| 39 | 22366891→10039→5, also supplied by 19 |
| 55 | 48912491→5749→25 |
| 65 | 409891→7 |
| 77 | 78233→17 |
| 91 | 224771→18731→7 |
| 121 | 117371→9781→67 |
| 169 | 4929910764223610387→17 |

The last prime r has a certificate using the prime
d=4651012967 dividing r−1 with d²>r. The witness
3 has order divisible by d modulo every prime divisor
of r, by the two modular tests in the checker. The
table excludes all composite a with q=11 or 13.

Finally for q≤7 the paths of ThreeLayers exclude
35 and 49 by duplicate suppliers. At e=7, divisors
21,25,45 already exceed the budget, and 27 forces
87211→21803→23, repeating a tree base. At e=11,13,19,
divisors 15,21,25 force 7 or a second supplier of 5.
At e=13,19 the divisor 9 forces 19→5, repeating a
tree base. At e=11 the divisor 27 forces
87211→21803→79→5 in addition to 19→5. For the
remaining a=9,15 the complete paths of ThreeLayers
give the wrong supply or a repeated base.

The 114 gap runs visit 57,558 prefixes with
largest cutoff 30,618,765,881,526. Run the checker
with assertions enabled.
