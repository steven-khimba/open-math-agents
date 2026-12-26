# Copies of 3 forced by odd binary layers

Let n be unitary perfect with a=ν₂(n) odd. An odd prime splits
if it is supplied by two or more distinct rows X_v+1, including
the binary row, where X_v=v^ν_v(n). Start at 2 and follow all
odd payments, stopping at the first split prime. Count copies
with multiplicity. Write J₃ for the copies of 3 sent to these
stops and J_* for the copies of all other odd primes. This is
an elementary argument with a finite exact abundance check.

## Result

**At the minimum exponent.** Suppose 3 is the only split prime,
ν₃(n)=5 and a is odd. Then

    a is prime, a≥103, and 5,7,11,13,19,23 each occur once in n.

If (2^a+1)/3 is prime then a−2 is prime and
(2^(a−2)+1)/3 is composite. Moreover the exact powers
37,43,47 occur in one of the patterns described below.
If a≡2 modulo 3 then 43 occurs once and there is exactly
one full binary root other than 3 congruent to 3 modulo 8.
The [extension to other split primes](#other-split-primes)
forces 11,13,19 even with small additional split weight.

The proof is in [The minimum exponent](#the-minimum-exponent).

Suppose 3 is the only split prime and every prime factor of a
is at least 29. Write w=ω(a), h=Ω(a), T=τ(a). Then

    ν₃(n) ≥ J₃ ≥ 3T − 2^w − 2 − 3(h+w).                         (1)

The more precise count below uses actual lifting corrections
instead of the last term. In particular

* If a=p^k with p≥29 prime and k≥2, then ν₃(n)≥3k−1.
* If a=pq for distinct primes p,q≥29 and neither prime
  divides the other's binary factor 2^p+1 or 2^q+1, then
  ν₃(n)≥7.
* In both examples the bounds increase by one if the row
  at 3 pays 5, since 5 is then unavailable to the binary group.

The prime-power estimate concerns the **whole forest** below
each index, including arbitrarily many branches. It does not
rely on a bound on the number of Mersenne primes or on the
distribution of factors of 2^a+1.

## The disjoint groups

This part allows any odd a. Use the first-index convention of
[ClosedChains](ClosedChains.md#1-assign-even-the-split-seeds-to-a-single-index)
with k=1 there. For d|a let

    F_d=Φ_(2d)(2),    N_d=φ(d),    g=d/rad(d),    Λ=2^N_d/F_d.

Assign all copies of each prime r of 2^a+1 to its first index
ord_r(2)/2. The assigned product H_d equals F_d except at
indices gaining or losing copies by lifting. Each r|a with
first index i|a moves one copy from i r^j to i for every
1≤j≤ν_r(a). Hence at most h+w indices change. In particular
no index changes for a=p^k with p≥5 since p∤2+1.

Use the indices d>1 with H_d=F_d and all prime factors of d
at least 11. In the case g>1 require g≥29. For each d take
the nonsplit roots and their descendants until the first
split. The groups are disjoint by unique supply. Let j_d be
the number of copies of 3 sent to stops in this group, and
u_d the number of copies sent to other stops, counting also
direct payments from the binary row.

For u_d=0 the group contains no base 3, since 3 is already
supplied by 2 at index 1. Its odd payments are whole powers
of children or copies of 3. If S is its total binary output,
its abundance A satisfies

    1 ≤ A = 2^(S−N_d) 3^j_d Λ < 2.                               (2)

The value of S is fixed by this interval. In the following
table the bound is on j_d+3u_d. The last column assumes that
5 and 7 are simple in n, as they are when only 3 splits by
[ThreeChains](ThreeChains.md#forcing-5-and-7).

| Index | Always | If either 5 or 7 is absent from the group |
|---|---:|---:|
| Squarefree, ω(d) odd | 2 | 3 |
| Squarefree, ω(d) even, with 5 and 7 simple | 1 | 1 |
| Nonsquarefree, g≥29 | 1 | 3 |

With 5 and 7 simple, the last column can fail at **at most
one** index since all groups are disjoint. In particular if
N is the number of eligible indices and E the number of
them that are squarefree with even ω(d), then

    J₃ + 3J_* ≥ 3N − 2E − 2.                                    (3)

The two-unit deduction disappears if one of 5 or 7 is
unavailable to every group. If only 3 splits, add the direct
binary payment 1+ν₃(a) to the right of (3). For (1) use
N≥T−1−h−w and E≤2^(w−1)−1. For the two examples use
the exact count of indices, with a one-unit deduction if
the only possible exception is squarefree with odd ω(d).
For a=pq the condition on p,q is precisely what prevents
a move from pq to a prime index.

## Finite abundance gaps

Consider any finite collection of odd prime powers with distinct
bases other than 3. Each successor is a positive power of two
times a product of distinct whole children, times a power of 3.
No child is used twice. Let j be an upper bound on the total
number of copies of 3. The [exact search](check_three_layers.py)
excludes these half-open intervals for the product of abundance
factors.

| j | Additional restriction | Excluded interval |
|---:|---|---|
| 0 | None | [7/5,2) |
| 1 | None | [1.124,9/8) |
| 0 | No multiples of 25 or 49 | [4/3,2) |
| 2 | Either base 5 or base 7 absent | [8/5,2) |
| 1 | Either base 5 or base 7 absent | [1.49,1.51) |
| 2 | None | [(9/8)(1−2^−29),(9/8)(1+2^−29)) |
| 1 | No bases 31 or 61, no multiples of 25 or 49 | [3/2,(3/2)(1+2^−11)) |
| 2 | Same restrictions | Bₚ[1−2^−32,1+2^−32) for p=13,17,19,23 |
| 2 | Same restrictions | (27/16)[1−2^−37,1) |
| 3 | Same restrictions | (81/64)[1−2^−37,1) |
| 4 | Same restrictions, one specified power x missing | (243/128)[1−2^−37,1) for each x=11,13,19,23 |

Here Bₚ=(9/8)(1+2^−p).

For an interval [G,L) process the powers in increasing order.
Let P be the current abundance, R the unused powers and h the
remaining allowance of copies of 3. If P<G, the next power in
any completion reaching G is at most

    floor((2(|R|+h)+8)/(1−P/G))+1.

Indeed if all remaining powers exceed this cutoff H, link
each remaining row to one remaining child when available.
This partitions the remainder into chains. At most |R|+h
minima use a visible child or a copy of 3. Each such chain
costs at most 2/H in reciprocal sum by doubling the excess
over one. Other minima have the form 2^t−1 and their chains
cost at most 8/H altogether by geometric summation. The
reciprocal sum is then strictly below 1−P/G, impossible
for a completion reaching G. This is the cutoff argument
of [WholeGap](WholeGap.md#finite-gap-calculation) with the
extra allowance h.

Every successor must be a power of two times a subset
product from R times 3^i with 0≤i≤h. The search discards
a prefix reaching L and verifies every other prefix remains
below G. It uses the exact prime-power test in check_whole.py.
The thirty-eight runs visited 63,858 prefixes in total, with largest
cutoff 30,618,765,881,526. Run with assertions enabled.

## Applying the gaps

The Möbius product for Λ is

    ∏_{s|rad(d)} (1+2^(−gs))^(−μ(rad(d)/s)).

For a squarefree index with odd ω(d) it is strictly between
(3/2)(1−2^−11) and 3/2. For even ω(d) it is strictly between
2/3 and (2/3)(1+2^−11). Indeed after the first term the
smallest prime term determines the sign of the log remainder
and its absolute size is at most log(1+2^−11). This follows
by the alternating signs of the first two remaining terms
and domination by the geometric tail, since indices are odd.

For squarefree odd support the cases j_d=0,1,2 give respectively
A=Λ, 3Λ/4, 9Λ/8. The first two are impossible by the first
two gaps. The third needs both 5 and 7 by the fourth gap.
For squarefree even support j_d=0 gives A=2Λ>4/3, excluded
when 5 and 7 are simple. For g≥29 the same product gives
|Λ−1|≤2^−29, with Λ>1 for odd support and Λ<1 otherwise.
When j_d=0 the even case requires A=2Λ>7/5. In the odd
case A=Λ<1+2^−g and every row exceeds 2^g. The leaf
argument below excludes this case. When j_d=1 the target
is 3Λ/2, requiring both 5 and 7. When j_d=2 the target
is 9Λ/8, in the sixth excluded interval. This proves the
table, since a single other transfer contributes three.

## The small residual at even squarefree indices

Let d be squarefree with even ω(d), u_d=0 and j_d=1.
Write p<q for the smallest two prime factors of d and
x=2^p. For this estimate assume q≥2p+3. Then

    1+1/x < A = 3Λ/2 < (1+1/x)(1+2·2^−q),
    log_e A ≥ 1/x − 1/x² − 2·2^−q.

Here log_e is the natural logarithm. The first factor after
the cancellation of 2/3 is 1+1/x, and all later log terms
have absolute sum at most 2·2^−q. Their sum is positive
since the term at q dominates the rest. The upper bound
gives log_e A<1/x since log_e(1+1/x)≤1/x−1/(2x²)+1/(3x³)
and 2·2^−q≤1/(4x²). Every row exceeds x−1, hence
also x by oddness.
Keep paths upward from each leaf up to but excluding its first
parent with at least two children. Along each such path a row
has form

    X = b 2^t − c,    b∈{1,3},    t≥p−1,    c≥1.

The coefficient b is the product of the 3-parts along the path
so far. At a leaf c=1 and at a step X↦3^i 2^u X−1 the
relative correction c/(b 2^t) increases by the reciprocal of
the new leading term. Thus it is at most 4/x by geometric
summation. Put α=∑ x/(b 2^t) over all these paths.
Each retained log contribution is strictly above 1/(b 2^t)
and at most 1/((1−4/x)b 2^t). By linking each branching
parent to one child, the omitted part on a path starting
at a leaf z costs at most 2/(xz) since the first branching
parent has successor at least 2xz. Summing uses ∑1/z≤2 log_e A.
Hence

    0 < 1−α ≤ 10/x + 2·2^(p−q).

For the earlier case g odd, j_d=0, the identical estimates
with p replaced by g and no factor 3 give α≥1−10/2^g.
But the leaves are distinct Mersenne primes with odd indices
t>g. Each contributes at most 2^(1+g−t) along its path, so
α≤2/3 by summing the even offsets t−g. This is impossible.

In the case j_d=1 order the summands of α by increasing t.
For t≥p the remaining positive deficit after subtracting
each term is an integer multiple of 2^(p−t)/3. The term
subtracted is at most three times this unit. A term with
t=p−1 must have b=3, and is unique since there is just one
copy of 3 and only a leaf can have this t. It leaves 1/3.
Thus each term reduces the deficit by a factor of at most
four. The group has at least

    (p−5)/2

rows. This extra cost applies even when the sole transfer
occurs above a leaf. It leaves large forests possible.

## The minimum exponent

Assume the hypotheses of the first result. The binary row
pays 1+ν₃(a) copies of 3, leaving at most four for all other
indices. The rows at 3 and 61 force 61 and 31 respectively
since 3⁵+1=4·61 and 61+1=2·31. Both bases are therefore
unavailable to the binary groups. Also 5 and 7 occur once
by ThreeChains for a≥9. The small cases a=1,3,5,7 have
their entire supply of 3 fixed by the binary row and the
paths below, giving fewer than five copies.

### The largest prime divisor

Let q≥37 be the largest prime divisor of a. Its first
index is unchanged since a donor r would have 2q|r−1.
For j_q=2 or 3 the respective targets in (2) are

    (27/16)/(1+2^−q),    (81/64)/(1+2^−q).

Both fall in the new gaps. The first two gaps already
exclude j_q=0,1. Thus j_q=4, and the final four checks
force the exact powers 11,13,19,23 in this group by
applying the gap separately to the absence of each.

There are no copies of 3 left for the other groups and
3∤a. If a>q the remaining groups together have root
product (2^a+1)/(2^q+1) and abundance

    A = (1+2^−q)/(1+2^−a).

Indeed the abundance is a power of two divided by the
root product. This displayed value is in [1,2), so it
determines the power of two uniquely. In fact **no such
forest is possible for any odd q≥11 and odd a>q**.
Every row exceeds x=2^q. The leaf estimate above with
g=q, no copies of 3 and a≥3q gives α≥1−10/x, whereas
the distinct Mersenne leaves give α≤2/3. This proves
a=q and the claimed restriction on its rows.

### Smaller prime divisors

For q=23,29,31 the unchanged group at q already pays
five copies of 3 or forces two suppliers of 5, by the
small-index checks below. For q=11,13,17,19 it pays
exactly three. If 3|a, the binary row must pay exactly
two, leaving no further copies. The same residual
forest calculation applies since the remaining root
product is again (2^a+1)/(2^q+1).

Now let q=11,13,17,19 and 3∤a. If 5|a and 11|a
with q>11, the first index at 11 is unchanged since
683∤a. It pays three more copies. If q=11 and 5|a,
then 11²|a is impossible since the index 121 costs
at least two as proved below. Otherwise the binary
row forces 11², whose successor supplies 61 again.
Hence if 5|a it forces 11→3 without lifting, and if
7|a it forces 43→11→3. Both together are impossible.

In either single case put p=5 or 7 respectively.
The remaining groups receive no copies of 3, and their
root product is 3(2^a+1)/((2^p+1)(2^q+1)). Their
abundance is therefore

    (4/3)(1+2^−p)(1+2^−q)/(1+2^−a),

strictly between 4/3 and 2, excluded by the third gap.

For q≤7 all odd binary roots used in the following
paths exceed q and cannot lift. The exact divisions are
in the [checker](check_three_layers.py).

* If 35|a, both the binary row and 86171 supply 43.
  If 49|a, the root 4363953127297 supplies 19² and
  73→37→19. If 25|a, 251 supplies two copies of 3,
  11 supplies one, and 4051→1013 supplies another
  and forces 13²→5→3. With the direct copy this is
  at least six.
* If 21|a, 43→11→3 and 5419→5→3 together with
  5419→271→17→3² give four beyond the direct two.
  If 9|a, 19→5→3 adds one to at least three direct
  copies. This rules out 27|a and 45|a, the latter
  also forcing 11→3 and 331→83→3.
* The remaining a with q≤7 are 3,5,7,9,15. The
  indicated paths exhaust the odd successors apart
  from 3, including 83→7 at a=15. None pays five.

### Repeating the argument below a single root

The proof through the small-divisor cases only needs the
following forest data for an odd index m. The roots have
product the part of 2^m+1 coprime to 3, the bases 31
and 61 are absent, 5 and 7 are simple, and the number
of copies of 3 paid by the forest plus ν₃(m) is four.
All other odd successors are whole children with unique
suppliers. Indeed the proof uses the binary row only
to initialise the root product and the 3 count. It
therefore forces m prime and m≥37 for any such forest.

Write C_m=(2^m+1)/3. If C_a is prime it is the
only root and its successor is 4C_(a−2). Removing
this root leaves precisely the stated data at m=a−2,
because ν₃(C_m)=ν₃(m). Hence a−2 is prime. If C_(a−2)
were also prime, a second removal would force a−4
prime. One of these three indices is divisible by 3
and all exceed 3, a contradiction.

### Prime indices below 103

For each p in the following list, the [checker](check_three_layers.py)
verifies exact divisibility and that the starting factors
occur to the first power in C_p. A second supplier of an
already forced power, an excess at 5 or 7, or two further
copies of 3 suffice for a contradiction. Indeed 5,11,23
already pay three of the four available copies.

* At 37 the roots 1777 and 25781083 both pay 7.
  At 41 the root 83 pays 7, already supplied by 13.
  At 47 the root 165768537521 pays 49.
* At 53,59,89,97 the respective roots 107,1824726041,
  179,971 each pay at least two copies of 3.
* At 67 the root 7327657 pays 13 and 281833, both
  supplying 7. At 71 the path 56409643→14102411→131
  has its last two rows each paying 3. At 73 the path
  1753→877→439 ends with a second supplier of 5.
  At 83 the root 499 pays 25.
* At 43,61,79,101 the checker proves C_p prime using
  distinct prime factors of C_p−1 with product exceeding
  √C_p. For each such factor r a witness b satisfies
  b^(C_p−1)≡1 modulo C_p and gcd(b^((C_p−1)/r)−1,C_p)=1.
  Every prime divisor thus has multiplicative group
  order divisible by all the listed r, proving primality.
  The first two cases reduce to 41 and 59 by removal.
  For 79 and 101 the next index is composite.

### Additional forced powers

Eleven more runs use the same interval as the
four-copy tests, with the indicated sets of missing
exact powers in place of a single missing power.
Each set must meet the forest. In particular at least
one of 37 and 43 occurs. The product of the abundance
factors of the six mandatory powers and 37,43,47 is
already greater than 243/128, so all three cannot occur.

* Without 37 the powers 43,47,103,127 are mandatory.
* Without 43 and 47 the powers 37,131,367,523 are
  mandatory.
* Without 73 the powers 103 and 127 are mandatory.
  The power 73 itself requires 37.
* Without 43 the power 127 and at least one of 73
  and 103 are mandatory.

### The roots modulo 8

The only full odd powers congruent to 2 modulo 3
are 5,11,23 and one further power M, each paying
one copy of 3. This follows from the budget of four
and the three known suppliers. Of these only M can
be a binary root since every prime divisor of C_a
is at least 2a+1. As C_a≡a modulo 3, M is a root
exactly when a≡2 modulo 3.

All roots of C_a are 1 or 3 modulo 8 by the order
of 2 and its quadratic supplement. An odd number
of roots are 3 modulo 8 since C_a≡3 modulo 8.
Each such root X other than M is 1 modulo 3, and
(X+1)/4 is 2 modulo 3. It must pay at least one
of 11,23,M directly since 5 is already supplied by
19. These payments are disjoint, and a root M
cannot itself be a child. Thus the number of roots
congruent to 3 modulo 8 is one or three.

If 43 occurs as an exact power, 11 is unavailable
and the count is one. If both 43 and 47 were absent
then 131,367,523 would occur. Here M=131 and
the rows 131,367,523 supply 11,23,M respectively.
None is a binary root, since 131<2a+1, 367 is
7 modulo 8 and 523 has 522=2·3²·29. No root
congruent to 3 modulo 8 would remain. Hence at
least one of 43 and 47 occurs. If 47 occurs then
M=47, a nonroot, so a≡1 modulo 3. In particular
when a≡2 modulo 3 the power 43 occurs and the
unique root congruent to 3 modulo 8 is either M
or a direct supplier of 23. If there are three
such roots, a≡1 modulo 3 and they pay 11,23,47
in some order.

### Other split primes

Now suppose a≥11 is odd and ν₃(n)=5. Allow arbitrary
splitting and put T=∑ Z_r/(1+Z_r) over split r other
than 3, with Z_r as in [WholeGap](WholeGap.md).
Write S=∑1/r over the same primes, so T≤S.
If T≤1/3000, then

* 5,7,11,13,19 occur once and at least one of
  37 and 43 occurs as an exact power.
* 9∤a. If 3|a, then 23,37,43 also occur once,
  5∤a and with q the largest prime divisor of a,

      S ≥ 1/F_(3q),    F_(3q)=(2^(2q)−2^q+1)/3.

  If q≡2 modulo 3 this improves to S≥1/F_q
  where F_q=(2^q+1)/3.
* If a≥38 and T≤2^−42 then 23 also occurs once,
  whether or not 3 divides a.

Indeed [ThreeChains](ThreeChains.md#forcing-5-and-7)
forces 5 and 7. The small bases 31,61 are unsplit
since a split r contributes at least 1/(r+1) if
an odd supplier pays r once. Here those suppliers
are the rows at 3 and 61. The closed rows 243,61,31
survive deletion. Removing them and the odd rows
marked as in ThreeChains leaves a forest with at most
4−ν₃(a) copies of 3 and abundance in

    [(243/128)(1−9T/(1−T))/(1+2^−a), 243/128).

The last eight checks apply with relative width 1/128
for two or four copies and 1/256 for three.
The lower endpoint is above both thresholds. For
T≤2^−42 and a≥38 the width 2^−37 also suffices.
This proves the forced powers and excludes 9|a.

If 3|a, the binary row and 5,11,23 exhaust the
3 supply. The row at 43 already supplies 11, so
5∤a. Now q≥7. Each of F_q and F_(3q) is 3
modulo 8 and has only prime factors of respective
orders 2q and 6q. For the latter this follows by
factoring 2^(3q)+1 and removing the single extra
copy of 3. All these primes exceed q, so no lifting
occurs. Each group has a prime r≡3 modulo 8 of
odd valuation. If r is split then S≥1/r≥1/F_(3q).

If r is unsplit its full power X is 3 modulo 8
and 1 modulo 3. Its row must pay a power 2 modulo
3 in (X+1)/4. Apart from split payments this can
only be 23, since 5 and 11 are already supplied.
At most one of the two rows can supply 23. Thus
some split prime s divides a successor and satisfies
s≤(X+1)/4≤F_(3q), giving the bound on S.
When q≡2 modulo 3, F_q≡2 modulo 3, so one
prime factor has odd valuation and is 2 modulo 3.
It must split since otherwise it would pay another
copy of 3. This gives the stronger bound.

### Counting unchanged indices

The following independent count treats all a with least
prime factor at least 11. It also justifies the
square-index bound used above.

Use every unchanged index d>1, now allowing g≥11 in the
nonsquarefree case. Each such index costs at least one copy
of 3. The proof for j_d=0 above works down to g=11 since
1−10/2^11>2/3. Each prime index costs at least two, and
any two distinct prime indices together cost at least five
since only one can contain both 5 and 7.

An unchanged index p² costs at least two, and at least three
for p≥13. Indeed Λ=(1+2^−p)/(1+2^−p²). The seventh gap
excludes j_d=1. For j_d=2 the target 9Λ/8 lies in the sixth
gap for p≥29 and in the corresponding Bₚ gap for the four
intermediate primes.

Let p be the least prime factor of a. A prime r dividing a
can move copies only if its first index i divides a and
i<r. Here i>1 since r≥11. Thus p makes no move, and the
largest prime index is unchanged. At most h+w−2 indices
change. For w≥4 there are at least 2^w−1−2(w−1)≥9
unchanged indices above 1. This bound uses the squarefree
case, since increasing one exponent raises T by at least
2^(w−1) and h by one. For w=3 with any repeated factor
the same argument gives at least six unchanged indices.

If w=3 and a=pqr with p<q<r, both p and q must gain
copies to avoid two unchanged prime indices. This requires
q to move from pq to p and r from qr to q. The indices
r, pr, pqr then cost at least 2, 1, 2 respectively.

If w=2 and a=p^b q^c with p<q, the only possible moves
are from p^i q^j to p^i for a fixed i≥1. Necessarily
i=1 since otherwise p and q are both unchanged. If c≥2,
the unchanged indices q and q² cost at least five. If b≥2,
the indices q and p² cost at least five for p≥13. For
p=11 the move requires q=683, and the row at 683² is
impossible as explained below. For w=1 and a=p^b with
b≥2 the same prime and square costs apply. At p=11 the
unchanged first index already costs three by the path
683→19→5, leaving too little for 121.

It remains to check a=p or a=pq with q dividing F_p.
The [small-index check](check_three_layers.py) verifies the
following forced paths for p≤31 by exact division and
prime-power tests. For a=p the first index pays exactly
three copies for p=11,13,17,19, at least five for p=23,
and two distinct rows pay 5 for p=29,31. In the first
four cases the listed paths exhaust the odd successors
apart from 3, including the terminal row at 7 for 17,19.

For a=pq the power at q is q² in every case checked.
At p=11 the factor 46649 of 683²+1 forces 25 via
46649+1. For each remaining choice the group at p
contains 5 and pays at least two copies of 3. Thus
the group at q needs at least three more. This excludes
all the listed primes and proves the result.
