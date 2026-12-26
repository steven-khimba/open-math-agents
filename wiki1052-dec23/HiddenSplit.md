# Bounding a contribution to a second split prime

Assume n is unitary perfect with a=v₂(n) odd and at least 9.
Write X_p=p^v_p(n). A payment to an odd prime q from p means the
entire positive q-part q^k of X_p+1. A split prime receives payments
from at least two different rows. Starting from 2 follow all odd
payments up to, but excluding, the first split prime on each path.
The reached rows including 2 are the binary group. Let D be the
product of their payments to split primes, with multiplicity,
as in [DivisorBudget](DivisorBudget.md).

**Result.** Suppose D=5^j. The following ranges force a split prime
other than 5 receiving at least one payment at most the specified bound.
There is no restriction on the number of such primes or their exponents.

| Range | Upper bound on one payment |
|---|---:|
| 1≤j≤8 | 1,000,000 |
| 1≤j≤11 | 35,947,781 |
| 1≤j≤19 | 226,259,926,940,102,669 |
| 1≤j≤26 and v₅(n) ≡ 2 mod 4 | 1,481,293,874 |

The [full table](five_hidden.log) gives a separate bound at each j.
This is an implication. It does not assert that any of these transfers occur.

Consequently, for **every** odd a≥9 one has either D≥5^20 or a split
prime other than 5 receives a payment at most 226,259,926,940,102,669.
Indeed if D has a different prime factor it already gives such a payment
at most D. If D=1, reachability below implies there are no split primes,
which [WholeGap](WholeGap.md) excludes. The conclusion does not bound D
above or exclude small payments to many other primes.

## Counting the rows beyond the first split

Every row is reached from 2 if one continues through splits. Otherwise
the nonempty unreached set would supply all of its own prime powers,
so its abundance (the product of 1+1/X_p) would be an integer. It is
strictly between 1 and 2, since the total is 2 and 2 is outside it.

For D=5^j with j positive, all remaining rows form the residual group
reachable from 5. No odd payment enters the binary group from outside,
since every odd member already has its unique supplier there. The
contributions of the residual group give

    T = 2^v/5^j,       v=bitlength(5^j),

where v is its total output of copies of 2. This follows by cancellation
and 1<T<2. The group has at most v≤61 rows in the ranges considered.
The prime 3 is supplied by 2, so it belongs to the binary group and is
unsplit. Consequently every odd X_p other than X₃ is 1 modulo 3.

By [FiveResidual](FiveResidual.md) a second split prime must exist in the
indicated ranges. Let L be the smallest payment to any split prime other
than 5. Suppose L exceeds the bound for this j in the table, in particular
L>10^6. Call a residual row large if X_p+1≥2L. Each additional split
prime and all its suppliers lie in the residual group. Its full power
is at least L² and both of any two suppliers are large by evenness.
No self-payment is possible. Hence there are at least three large rows.
The row at 5 is large as well, possibly one of those suppliers. Follow
a shortest path from 5 to any additional split prime. Each intermediate
step is to a whole smaller power, and the final supplier is large.

## Keeping the forced chains

Remove the large residual rows. The abundance of all the retained odd
rows, including the odd binary rows, is at least

    2/(1+2^(-a)) · (1−61/(2·10^6−1)) > 1.99.

This follows by bounding the loss in the product of X_p/(X_p+1)
over the deleted rows by the sum of 1/(X_p+1). Every retained successor
has odd part a power of 5 times distinct smaller retained whole powers.
Indeed the binary group pays no other split prime, and the remaining
residual rows are too small to pay one. Whole children of the latter
are retained by strict decrease. No whole power is used twice and
the power of 3 cannot be used at all.

Therefore the q=5 omission tests of [SharedOdd](SharedOdd.md) force
3, 7, 13, 19, 31 as full powers. Now a=9,15 would give multiple copies
of 3 from 2. For a=11,13 the seed 2^a+1 is respectively 3·683 or
3·2731, and 2731+1=4·683. These prime powers are forced whole in the
binary group and 683+1 supplies 3 again. Thus a≥17 and the retained
abundance exceeds 1.999897.

The [chain omission bounds](five_chains.log) now force 37, 61, 73, 79.
For v₅(n) ≡ 2 mod 4, the unique 13 is paid by 5 and cannot be consumed
in the retained set. The additional omissions with 13 unavailable thus
force the longer list of [FiveChains](FiveChains.md). These upper bounds
apply to the retained set alone. They even allow an extra factor
1+5^(-6) which we do not need. The small power 121 in the longer list
is the full power of 11. All the forced tuples lie entirely in one
group each, by their whole edges.

## The finite test

Use the allocations and state of [FiveResidual](FiveResidual.md),
Section 3. Use the four common tuples with no reserved root for all
exponents (mode 3). For the additional range with v₅(n) ≡ 2 mod 4
use the longer list and reserve 13 for 5 (mode 1). The allocation
tests use only the two abundance targets and the payments of those
tuples. There is no lower bound on v₅(n) in this search.

At a prefix containing only retained residual rows, let N/B be the
remaining abundance and h the remaining copies of 2. Let y be the
least unprocessed residual power. The three large rows remain, so
h≥3 and

    N/(N−B) < y+1 ≤ H = floor(hN/(N−B)).

This bound needs only the abundance and the number of remaining rows.
Compute the largest H over the entire search at fixed j, counting
states with h≥3 and H greater than the last ordinary power. All
genuine prefixes meet those conditions. Set the payment bound to
max(10^6, floor(max H / 2)), taking the empty maximum to be zero.

Under our contrary assumption H<2L at every such state. Thus y is
retained and cannot be 5. Its successor has exactly the allowed
form 2^t 5^k times a subset of unused processed powers. No unseen
whole child is possible by decrease. The three large rows must still
remain after processing y, so t≤h−3. The [search](check_five_hidden.py)
includes every such step, using the same parity and permissive
prime-power checks as FiveResidual. Hence a true prefix always extends
to another true prefix with strictly smaller h, impossible. This
argument bounds the first possible large row without assuming any
rule for the factors of its successor.

Run from this directory with assertions enabled.

    python3 check_shared.py
    python3 check_five_chains.py
    python3 check_five_hidden.py

The result uses exact integer and rational computations and the
earlier written arguments. It has no complete Lean formalisation.

For a complementary test, the [residual abundance budget](ResidualBudget.md)
rules out j=1, 4, 7, 10, 13, 16, 19 in the first range outright, as
well as j=22, 25 in the extended range. Its proof is independent of
the forced chains and the search for L.
