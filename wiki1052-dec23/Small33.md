# A finite search by the number of composite head payments

Let n be unitary perfect. Use [the odd chains](Gaps32.md) with
heads x, ends y and common rule X ↦ 2X−1. Count a head as paid
when (x+1)/2 is composite, and let u count paid heads. We search
without restrictions on the size of n, the defect K, the number
of chains, or the number of factors in a composite payment.

The [search](small33.py) processes entire chains in order of increasing
head, placing the even block in this order as a singleton. On each
path through the search tree N/D is the product of abundance ratios
so far, without reduction, and the product of the selected blocks is D.
A proper prefix must satisfy N<2D. An equality is checked on distinct
prime bases with the even block present. The search may admit prefixes
that fail additional necessary conditions. This only costs time.

## A bounded number of paths

Use the special list 3,5,9,13. Every other unpaid head is 2p−1
for p prime ≥11. As in Gaps32 it requires a distinct chain ending
at p^e, e≥2. Direct an arrow to this chain. If its head is z then

    z−1 ≥ 3(p−1) = (3/2)((2p−1)−1).

Indeed for e≥3, 2^h≤e(p+1) by lifting, and
(p^e−1)/(e(p+1))≥3(p−1) for p≥11. For e=2 write
p=2^h t+σ, σ=±1 with 4 dividing p−σ, since 2^(h+1) divides
p²−1. Then z−1=t(p+σ). We have t≥3. In fact t=1,2 would
make p a prime of the form 2^k±1. In the plus case 2p−1 is
a power of 3, forcing p=5 as in Gaps32. In the minus case t=1
gives z=p, impossible with p². For t=2 it gives z=2p−1,
excluded by [the Mersenne calculation](LowPowerReturns.md#why-the-mersenne-list-stops)
for every p>7.

Arrows strictly increase and are injective. A suffix beyond the
last chosen head has at most S paths, where S is the remaining
budget plus the number of special heads still possible by order.
Indeed every path stops at a paid or special head. If the next
head is m, the sum of reciprocal blocks along any such path is
at most 6/(m−1), by two geometric series with ratios 1/2 inside
each chain and 2/3 along arrows. Add 1/(m−1) if the even block
is missing. Since 1−∏ X/(X+1) ≤ Σ 1/X on the suffix,

    m ≤ 1 + (12S + 2·[even missing]) D/(2D−N).

This is a local bound recomputed at every step.

## Outstanding primes and the final paid head

Each previously drawn arrow to a future chain reserves a distinct
path start in the suffix. More generally, before the even singleton
every odd prime in the reduced numerator must be supplied to a
future end p^e. An earlier head paid p, so p≤(last+1)/2. No future
head could be 2p−1 and e cannot equal one, since a future head
exceeds p. Thus these primes can also be put in the set of pending
starts, carrying them forward until their ends are reached.

When all S starts are reserved, the next odd head must be one of
these chains. For a pending p enumerate e≥2 while
p^e≤1+e(p+1)H, where H is the local head bound, then enumerate
the odd predecessors by halving y−1. The test follows from lifting
and once false stays false. Pending bases cannot occur inside a
chain before its end. At every end p^e more than e copies in the
numerator are forbidden. The analogous exact binary budget is
a+1, for 2^a the even block, and each pending start needs at least
one further binary copy.

Once the even block has passed, the last head is at least 13 and
there is at most one paid head left, no further unpaid head is
possible. Otherwise take the largest such head 2p−1. Its target
p^e must be the one later paid chain, with head z. Earlier odd
heads below 2p−1 cannot pay p. Nor can the even block, since
2^a+1<2p and equality to p would make 2p−1 a power of 3,
forcing p=5. Thus p^(e−1) divides z+1. As in Gaps32, this forces
2^(h+1)≡1 modulo p^(e−1). For e≥3 this is impossible since
2e(p+1)<p^(e−1) for p≥11. For e=2 it forces z=2p−1.
Hence the sole remaining head, if needed, must pay all odd factors
of the reduced denominator. The code restricts its progression
accordingly.

All limits in the implementation for wide scans or primality
range are aborts, never silent exclusions. A successful replay must
reach the final statistics line. The [guided controls](controls33.py)
only test that the known examples survive, not completeness.

## Results and replay

For u≤4 the only solutions found in the complete run are
6, 60, 90 and 87360. The [four-head output](small33-u4.log)
records the 6,211,919 recursive calls, the maximum local upper
bound and 6,140,400 odd-chain continuations. The large maximum
is not a scan through every smaller integer. Forced paths may
leave very few possible heads. The [three-head output](small33.log)
gives the same list. The [positive controls](controls33.log) include
146361946186458562560000 with u=5, which is outside the classification.

From this directory, with Python and SymPy installed, run

    python3 check_low_power_returns.py
    python3 small33.py 4 | diff -u small33-u4.log -
    python3 controls33.py | diff -u controls33.log -

The result is a computer-assisted classification. The search uses
integer arithmetic, SymPy primality and perfect-power checks and
factorisation. It has not been independently formalised.
