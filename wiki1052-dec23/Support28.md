# Four simple primes at a=28

Use the notation of [GlobalObstruction](GlobalObstruction.md).
The simple odd primes are 3,5,7,13, the binary output is
17·15790321, and the residual binary budget is 22. The
[exact prefix calculation](check_28_prefix.py) excludes every
prefix with no spare place. The calculation also checks the remaining cases with one
or two spare places and the branches with supplier 23 or 37.

## Prefix calculation

Use the search of [check_twenty.py](check_twenty.py) through
10⁵, with integer lower and upper products at scale 10³⁶.
For each prefix, deduct the binary costs of the chosen powers
from 22, and then one unit for each required but still unchosen
base. The remainder is the number of spare places. This is
an upper bound on the number of additional distinct bases.

The search leaves the following prefixes before testing the
support of the remaining rows. Each has already paid 5.

| Spare places | Prefixes |
|---:|---:|
| 0 | 16171 |
| 1 | 11438 |
| 2 | 7676 |
| 3 | 5260 |
| 4 | 3033 |
| 5 | 1824 |
| 6 | 999 |
| 7 | 440 |
| 8 | 229 |
| 9 | 88 |
| 10 | 29 |
| 11 | 9 |
| 12 | 1 |
| 13 | 1 |

## No spare places

When there is no spare place, each remaining power p^e
must satisfy ν₂(p^e+1)=1 and every odd prime divisor of
p^e+1 must belong to the following set.

* The required but unchosen primes.
* Chosen primes that have so far received fewer copies than
  their exponents.
* The prime 13 if its copy is still outstanding.

For even e let t be its exact power-of-two part. Then
(p^t+1)/2 divides the odd output, and every prime r
dividing it has ord_r(p)=2t. Hence 2t divides r−1.
For each allowed r the checker examines all t consistent
with this condition and the congruence p^t≡−1 mod r.

For odd e≥3 we must have p≡1 mod 4, with (p+1)/2
supported on the allowed set. Take an odd prime l|e.
By Zsigmondy's theorem p^(2l)−1 has a primitive prime
divisor r, since p is odd and 2l≥6. It divides p^l+1
and has order 2l. Thus l is among the odd prime divisors
of r−1. The checker tests p^l≡−1 mod r and p≢−1 mod r.

For either branch each candidate t or l through 128 is
tested by division of the full odd output of the smaller
power by the allowed primes. Larger candidates are accepted
for this necessary condition. In every zero-spare prefix
some required base fails both branches. This excludes all
16171 such prefixes, without imposing an exponent ceiling.

Run with assertions enabled using
`python3 wiki1052-dec23/check_28_prefix.py`. The finite
checks are exact. The general support argument is written.

## One or two spare places

The [quadratic-character test](CharacterRank.md) works even
when the exact powers of required bases are unknown. Put D
equal to the chosen and required bases together with 3,5,7,13.
Choose moduli q in D for which the odd part of q−1 divides
2^24−1. This keeps the simultaneous squaring period short.
Every odd prime factor of a new output outside D is a new
base, so the binary character vectors of the parts outside
D must lie in a space of dimension at most the spare count.

For each required but unchosen p, skip the row if p≡1 mod 4
and p+1 avoids the already paid simple primes. Otherwise test
(p^t+1)/2 for t the exact power-of-two part of an even
exponent, starting with t=2 or t=4 if the square would pay
a forbidden prime. The checker removes all factors in D and
enumerates the resulting vectors using the finite cycles in
[check_four_simple.py](check_four_simple.py).

If p≡3 mod 4 and p+1 avoids the already paid simple primes,
an odd exponent is also possible. Its binary cost is at least
two. We include the vector for the odd part of p+1 after
removing D, since p+1 divides p^e+1 in this case. This
relaxes the budget by allowing the full spare count even
after an extra dyadic payment. A group containing zero
imposes no restriction.

With one spare place, all remaining groups must have a
common nonzero vector. Only one of the 11438 prefixes
with one spare place passes. For two spare places, choose x and y
from the first two groups. If distinct they span the only
possible space, with nonzero vectors x,y,x+y. If equal,
either that vector serves every group or a second generator
can be taken from the first group missing x. This covers
all spaces of dimension at most two. Of 7676 two-spare
prefixes, 174 pass this test.

## The square supplier

The prefix search includes 36640 prefixes for 17², 10406 for
23² and 152 for 37². It leaves no other square supplier.
For every prefix with 23² or 37² the exact extension search
of [check_twenty.py](check_twenty.py) exhausts the possibilities
above 10⁵, using the bound on the next power from
[GlobalObstruction](GlobalObstruction.md#excluding-a20-and-a24).
Thus only 17² can supply 5 at a=28.

The same extension test excludes the one- and two-spare
survivors. Every remaining prefix contains 11²,17²,19²
and has at least three spare places. There are 10458
prefixes satisfying those conditions, leaving an explicit
finite search. Of those only two contain 31², namely the
three compulsory squares with 31², with or without 311².
The other 10456 must obtain the copy of 13 elsewhere.

## The next power bound

For an unchosen base p, start at the least p^e above 10⁵
with e≥2 and at least the number of copies of p received
so far. Skip powers that pay a forbidden simple prime,
overpay 13, or supply an additional copy of an already
saturated chosen prime. Stop skipping at 10¹⁶ if necessary,
which only weakens the bound. For each required base use
this minimum as an upper bound on its abundance factor.
For the free places take the largest factors from distinct
eligible bases through 10000, with a fallback of 1+10^−8
for larger bases. This reduces 10458 prefixes to 2354.

## Charging new successors

For the second bound keep the same estimate on required
bases. Enumerate the powers x strictly between 10⁵ and 10⁶
at free bases, with the same exclusions. Group them by
the largest prime factor r of x+1 if r>1000 and r is a
new base. All other powers belong to group zero.

If j>0 of these powers from one nonzero group are used,
they consume at least j+1 free places. The extra place is
for r, whose full power exceeds 10⁶. It is not a base of
any of the candidate powers below 10⁶. This extra place
is charged once even if several rows pay r. For group zero
use only j places. All unused places and extra places for
the large successors contribute at most 1+10^−6 each.

The dynamic calculation starts with the upper product for
the prefix and required bases, padded with factors 1+10^−6
for each spare count from zero to the available budget.
For each group, try zero choices and then the j smallest
powers for each feasible j, using the costs above. At
each total cost retain the largest upper product, rounding
upwards at scale 10³⁶. Relaxing the distinct-base condition
within and across groups is safe. Every actual completion
is covered, even if further outputs collide.

This second calculation leaves 1681 prefixes. The two
bounds are separate necessary conditions, so the survivor
count uses their intersection. The 646 with three spare
places are excluded by the exact extension search. This
leaves 1035 prefixes with at least four spare places,
including both with 31².

## The 311² branch and the fourth powers

A restriction valid beyond a=28 follows from the same
character calculation. Suppose a unitary perfect number
has exactly four simple odd primes and contains
11²,17²,19²,31²,311². Their odd outputs force the six
bases 29,37,61,181,137,353. For a base p in this list
write t_p for the exact power-of-two part of its exponent.

If all six t_p equal 4 then a≥32. If a=28, at most
four of the six can equal 4.

In fact t_p=4 forces (p^4+1)/2 to divide the odd output.
The factor blocks in the order of the six bases are

    {353641}, {89,10529}, {6922921}, {1777,301993},
    {41,1409,3049}, {7763701441}.

Together with the initial eleven bases this gives 21.
For each case with one block omitted, retain that source
among the unresolved rows, with all possible exponents
allowed. In the case omitting the 137 block use also the
binary factor 15790321 at a=28. The resulting known sets
have sizes 20,19,20,19,19,20, respectively.

The [exact replay](check_311_support.py) verifies the
factorisations, primality, and the absence of a common
character span of dimension at most three in each of
the seven cases. It uses the character groups described
above and the span search from [check_28_support.py](check_28_support.py).
The rows with fixed outputs are omitted from this rank
test, and the others have arbitrary admissible exponents.
The search branches on a group not yet met, adding one
of its vectors as a generator. Any covering space has
such a vector, so the search is exhaustive.

Thus all six blocks require at least 25 residual bases,
and five blocks at a=28 require at least 23. The residual
budget is a−6 and 4 divides a, yielding the claims.

For exactly four of the six t_p equal to 4 at a=28, the
same test excludes nine of the fifteen possible pairs of
omitted blocks. Here the binary factor 15790321 is included
throughout. Whenever the known support has at least 19 bases
the rank exceeds three. The only omissions left by this
test are

    {37,181}, or {137,p} with p in {29,37,61,181,353}.

## The power at 29

Every one of the 1035 prefixes has 17², so 29 is required.
The square 29² is absent and every odd exponent of 29 would
pay 3 again. If e_29=4 we insert 29⁴ and charge the extra
required prime 353641, since 29⁴+1=2·353641. Otherwise
e_29≥6, so we use 1+29^(−6) as an upper bound and ignore
the outgoing payments from 29. In either case we reserve
the base and one binary place. When testing later payments
to 29 we allow at least one further incoming copy, even
if the actual capacity is already used up.

Repeating both upper bounds with these two alternatives
leaves 977 prefixes, of which 966 contain 41². This
is a necessary condition only, with the remaining exact
extension search still in progress.

## Shared successor support below 1000

For the 15 medium powers whose greatest successor prime is
at most 1000, let B contain every base of a medium power and
let D contain the chosen and required bases plus 3,5,7,13.
For each such power x put T_x equal to the odd prime divisors
of x+1 outside B and D. If A is a set of selected powers
among these 15, they cost at least

    |A| + |⋃_(x in A) T_x|

spare places. Every prime in the union is a new required
base with power at least 10⁶, since it is absent from B.
The union counts a shared prime only once. These primes
are at most 1000, so they cannot coincide with the extra
bases charged by the groups indexed by primes above 1000.

For each subset A, use the earlier dynamic calculation on
the large groups with the remaining budget. Charge one
factor 1+10^−6 per prime in the union and the actual
abundance factors of A, again rounding outwards. This
leaves 902 prefixes after all the preceding tests.

| Spare places | Remaining |
|---:|---:|
| 4 | 408 |
| 5 | 233 |
| 6 | 149 |
| 7 | 58 |
| 8 | 34 |
| 9 | 14 |
| 10 | 4 |
| 11 | 1 |
| 13 | 1 |

## The binary root with four spare places

In all 408 four-spare prefixes, the exponent of
p=15790321 must be divisible by 16. Indeed, if the
exact power-of-two part t of that exponent is 1, 2, 4
or 8, the odd output contains (p^t+1)/2. The prime
factors in these four cases are respectively

    1361, 5801
    41, 233, 257, 50778401
    65537, 514859953, 921208994271281
    17, 97, 113, 10370473256229560952981482990365800156047441757484513.

The checker verifies each factorisation and uses trial
division for all but the last prime. For that prime it
uses a chain of three Pocklington certificates. Each
certified integer v has a known factor F of v−1 with
F²>v, and for each prime r dividing F the witness 2
satisfies 2^(v−1)≡1 mod v and gcd(2^((v−1)/r)−1,v)=1.
Thus every prime divisor of v is 1 modulo F, proving
primality. The bottom factors are checked by trial division. Adjoin the required primes and charge
one spare place for each new base. Treat p as an occupied
row whose remaining output is entirely ignored, allowing
additional payments to it. This makes no upper bound on
the actual exponent at p.

For t=1 the residual counts all have two spare places.
For t=2 there are 5, 282, 105 and 16 prefixes with
respectively zero, one, two and three spare places.
For t=4 every prefix has one spare place. Apply the
zero-spare support test or the character test of the
corresponding rank, using the general span search from
[check_28_support.py](check_28_support.py) for rank
three. All 1224 tests for t≤4 fail.

For t=8 the extra copy of 17 overpays 17² in 244 cases.
The remaining 164 cases leave one spare in 94 instances
and two in 70. All fail the corresponding rank test.
Thus all four-spare cases require t≥16. The calculation
imposes no upper bound on t.

## A new successor at every higher level

For the 408 four-spare cases above, t≥16. Every odd
divisor r of p^t+1 has order 2t for p=15790321.
For each candidate prime r, test powers of two t≥16
while 2t divides r−1. The replay shows that no such r
is among the following.

* The chosen or required bases, the four simple primes
  or 353641.
* Any prime through 1000.
* Any base of a medium power or any odd prime dividing
  the successor of a medium power.

Since (p^t+1)/2 exceeds one, at least one such r must
occur. It consumes a separate spare place, with abundance
at most 1+10^−6. It cannot be the place already charged
to a medium successor. Reserve this place without imposing
any conditions on its own output. Repeat the shared-support
bound and the split at 29 with one fewer place and the
additional factor 1+10^−6. The result is 308 of the 408
four-spare prefixes, leaving 802 overall.

## High-level character rank

For the 308 surviving four-spare prefixes, reinsert the
binary root among the character groups, with the additional
condition that its exact power-of-two part is at least 16.
The code starts the squaring cycle at t=16 and removes all
known factors as before. Use the full four-dimensional
span test, since the newly reserved prime can be one of
the generators. Exactly 200 prefixes pass. Together with
the 494 prefixes with five or more spare places this leaves
694 to be checked. These are necessary tests, not evidence
of solutions.
