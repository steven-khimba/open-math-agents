# A finite budget search allowing arbitrary small seeds

Use binary logs. Let n be unitary perfect, a=ν₂(n)>0, Y=2^a+1,
and call the primes dividing Y seeds. For each odd prime p of n
write X_p=p^ν_p(n) and h(X)=oddpart(X+1). Put

    V = (∏_{p seed} X_p)/Y,       H = ∏_{p odd nonseed} h(X_p).

**Computer-assisted claim.** For every a≥19, and also for odd
a≥15, we have

    VH > 2^20.

There is no restriction on the size or number of seeds. In
particular, by [the exact size identity](ScaleDensity.md), for
s=ω(Y) and R=n/8^a this gives

    s+log R > 20     for even a,       2s+log R > 20     for odd a.

Thus n≤8^a would require at least 21 seeds in the even case or
11 in the odd case in this range. Indeed each seed contributes
at most two to the binary valuation of the product of successors,
and at most one for even a. A prime 7 modulo eight has odd order
for two and an even a requires the order divisible by four.

This adapts [Odd55](Odd55.md) and [Effective55](Effective55.md).
The search orders the odd **full powers** X_p, so a small seed
of unknown exponent can be deferred. The binary block itself
will be included in the tail bound. The proof uses no prime tables
or asymptotic threshold. The counting argument and program remain
subject to review.

## Counting only payments already seen

Suppose VH≤2^20. The identity ∏_{X full block}(X+1)=2n
makes the odd payments into p total exactly ν_p(n) copies,
including ν_p(Y) binary copies. In particular V is precisely
the product of all copies paid by odd blocks to seeds.

Select an initial segment of the odd blocks in increasing X.
At an assigned base p store the number of copies left after
subtracting the odd payments from this segment. Require this to
be nonnegative, and at least one for a seed. At an unassigned
base record as pending the positive number of copies already
received, if any. Charge to the budget

* h(X_p) at each selected nonseed, and
* p^t at each selected seed p, where t is the number of copies
  received from the selected blocks.

Charges multiply. Let b be the floor of 2^20 divided by the
product charged. When selecting a new seed, charge its pending
copies. When processing its successor, or that of a new nonseed,
charge any payments to previously selected seeds. No future
payments are needed to determine these costs.

Let N/D be the selected abundance product divided by two.
It is strictly below one, since the binary block is omitted.
For every unselected block y we also have N(y+1)<D y if y
is odd, since adding it still omits the binary block.

## Locating the next full power

Let r=floor(log₃ b) and k be the sum of the remaining copies
at selected nonseeds. Let Z be the smallest of 2^a and all
unselected odd full blocks. We claim

    1−N/D ≤ (k + 7r/2 + 6)/Z.                                  (1)

The left side is at most the sum of 1/(X+1) over missing blocks,
by multiplying their reciprocal abundance factors. Unselected
nonseeds have summed reciprocals at most (r+2)/Z. Indeed at
most r of them have h>1. The others have X=2^j−1 for distinct
j. If j₀ is the first integer with 2^j₀−1≥Z, then

    Σ_{j≥j₀} 1/(2^j−1) ≤ Σ_{j≥j₀} 2^(j₀−j)/(2^j₀−1) ≤ 2/Z.

For each unselected seed with a payment to an unselected simple
nonseed q, designate one such q. These are disjoint by simplicity.
The seed has X+1≥2q, so its loss is ≤1/(2q). Thus the nonseeds
and these paired seeds together cost at most (3r/2+3)/Z.

Of the remaining unselected seeds, at most k pay a selected
nonseed. Every other seed, apart from the possibility X=3,
makes an odd payment to a seed or to a repeated unselected
nonseed. The product of such payments is ≤b². In fact payments
to seeds use uncharged copies in V, and an unselected repeated
nonseed X=q^e satisfies X≤h(X)². For even e this follows from
h(X)=(X+1)/2. At odd e≥3 use q+1≤q^(3/2). These uncharged
parts of V and H jointly fit in b. Thus there are at most
floor(2 log₃ b)≤2r+1 such seeds. Add one for X=3 and one for
the binary block to obtain (1).

## Testing seed status

For each odd prime p let m_p=ord_p(2)/2 when this is integral,
zero otherwise. The seed criterion is

    m_p>0,     m_p | a,     a/m_p odd.

Run three searches for ν₂(a)=0, ν₂(a)=1 and ν₂(a)≥2. In each
search set the level of p to zero if m_p cannot have the required
binary valuation. Store a multiple L dividing a, initially 1, 2
and 1 respectively. On selecting a seed of nonzero level replace
L by lcm(L,m_p). Require all selected seeds to have the same
binary valuation of their levels. Once a seed has been selected,
a/L must be odd. This is automatic from the start in the first
two searches. In the third search until then L=1 and every
nonzero level is divisible by four. Thus whenever a positive
level divides L with odd quotient its prime must be a seed.
Reject any selected nonseed forced in this way, including when
L changes. This only uses necessary divisibilities.

## Pending copies and a second bound on the next block

Write x for the last selected value, taking 1 initially.
For any pending q with t copies take the first q-power y≥q^t
exceeding x. A pending nonseed costs at least h(y), as h(q^e)
increases with e≥1. For the even-to-odd step use
2(q^(e+1)+1)≥(q+1)(q^e+1). A pending seed costs at least q^t.
Use the smaller cost if either is possible, and multiply over
the pending list. This gives a necessary budget test after each
selection. On entry to a state increase y further until
N(y+1)<D y, for use in the following two bounds.

1. If q has zero level or q^t>b it must be a nonseed.
   Require h(y)≤b. Bound Z by the largest q-power with cost ≤b.
2. Suppose h(q) would overpay a selected recipient, counting
   one reserved copy at every seed. Then the pending exponent
   at q cannot be odd, since q+1 divides q^e+1 for odd e.
   If also h(y)>b or q is forced to be a seed by L, the
   pending block must be an even power at a seed.

In the second case let A be the product of the unused copies
at selected nonseeds congruent to 1 modulo four. Every odd
recipient p of the even power X_q satisfies p≡1 modulo four
since −1 is a square modulo p. Such a recipient at an unselected
nonseed costs h(p^i)=(p^i+1)/2≥(p^i)^(2/3). This holds at 5
by 3³≥5² and follows from p^i≥8 otherwise. Copies going to
seeds cost their full value in V. All these costs are separate
from the pending q^t already due at q. Therefore

    Z ≤ X_q < 2 A floor(b/q^t)^(3/2).

The code takes the floor of the power before multiplying by 2A,
which is valid since the product of odd payments outside the
selected nonseeds is integral.

## Exhaustiveness and replay

Take the minimum upper bound from (1) and the pending tests.
The replay bounds this by 295,688 for every case and by 20,718
for odd a. These are below 2^19 and 2^15 respectively. Therefore
in the claimed ranges Z must be an odd block, even if all the
pending lists are empty. In particular if the upper bound is
below the last selected block the branch cannot occur. This
uses induction from the empty prefix, whose subsequent selected
values remain below the binary block.

Try every odd prime power up to the bound exceeding both x and
N/(D−N), with a new base and enough copies for its pending count.
Try both possible seed statuses subject to the tests above.
Every genuine prefix can be extended in this tree. But all
extensions increase the full power strictly and the checked
tree is finite, giving a contradiction.

Run `python3 wiki1052-dec23/tree56.py` with standard Python 3.
The [script](tree56.py) uses a smallest-prime-factor sieve through
524,287 and exact integer arithmetic. Orders are checked by
modular powering and division by each prime factor of the order.
The [output](tree56.log) includes 7,200 direct comparisons of
the order criterion with divisibility, and the complete runs.

| ν₂(a) | Visited states | Largest upper bound |
|---|---:|---:|
| 0 | 102,305 | 20,718 |
| 1 | 167,677 | 295,688 |
| ≥2 | 27,917 | 264,560 |
