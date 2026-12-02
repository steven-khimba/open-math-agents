# Two large children in the charged Fermat subtree for sole $3^{11}$

Let $a=2^t$ be a remaining binary exponent for a unitary perfect number whose sole repeated odd component is $3^{11}$. Set $H=3\cdot2^{81}$. The [charge cutoff](erdos1052-three-v11-sharper-charge-cutoffs.md) gives, at every surviving stage $t\ge63$, a unique charged simple seed root $q>H$ and at most two copies of $3$ supplied by all simple rows greater than $H$.

For each cutoff $B$ below, when $t$ reaches the displayed threshold, some row above $H$ in the subtree of $q$ has two simple children greater than $B$. The statement applies within the charged root's own subtree, with no restrictions on any other seed subtree.

| $B$ | Possible small children of a row above $H$ | Maximum path cost $C$ | Maximum product $K$ | Stage $t$ |
|---:|:---|---:|---:|---:|
| 17 | $11$ | 16 | $6488064$ | 104 |
| 19 | $11,19$ | 27 | $252463546368$ | 119 |
| 23 | $11,19,23$ | 47 | $6088725958716555264$ | 143 |
| 29 | $11,19,23,29$ | 53 | $594772388388311924736$ | 150 |
| 31 | $11,19,23,29,31$ | 68 | $604174550303954359642226688$ | 170 |

## The hypothetical path

If the asserted fork does not occur, start from $q$ and follow the unique simple child above $B$ until it drops to at most $H$. If there is no such child, insert the value $1$ to end the path. Just before an edge the prime $p>H$ satisfies

$$
p+1=2^c3^j U p',
$$

where $U$ is the product of the other children and the total of the exponents $j$ along the path is at most two. The allowed prime factors of $U$ are listed in the table. The repeated $3$ is counted in $j$, the core already accounts for $7,17$, and $13$ would supply the already supplied prime $7$. A row above $H$ cannot supply $5$, whose supplier is [at most $79$](erdos1052-three-v11-final-phase-anchors.md#the-forced-rows-and-their-suppliers). Every prime in $U$ can be used at most once along the path. In addition $19$ and $29$ both supply the simple prime $5$, so they cannot both occur anywhere along its sides.

As in the [unary residue method](erdos1052-three-v11-charged-fermat-root-fork.md#the-unary-residue-test), start with $q\equiv1\pmod {2^{t+2}}$ by the seed order, and with one of its possible residues $2,5,8,11,14,17,20,23\bmod27$. Transport the two congruences along the path. The current two-adic congruence is to a rational $x$ with odd denominator, initially $x=1$. If its remaining precision exceeds $v_2(x+1)$, the next dyadic cost is exactly $c=v_2(x+1)$. The updated reference is $(x+1)/(2^c3^j U)$ and its precision loses $c$ bits. If $b$ copies remain, the residue modulo $3^{b+1}$ determines $j$ up to the impossible case $j>b$. After dividing the successor by $3^j$ and by the units $2^c U$, this residue determines the child's residue modulo $3^{b-j+1}$.

The exact finite calculation below bounds the total dyadic cost $C$ and the product $K$ of the factors $2^c3^j U$ before the first forced excess of charge. Every possible side product is included. The calculation checks that the visited state graph has no cycles before charge fails. It includes the residue $26$ as a zero-step failure. If $t+2>C$, every predicted dyadic cost is justified. On a path without the asserted fork, there can only be at most this much computation while the actual rows exceed $H$. At its last edge the next value is at most $H$, so the strict inequalities $p<2^c3^j U p'$ along this path give $q<HK$. The seed order also gives $q\ge2^{t+2}+1$. The stage thresholds in the table satisfy $2^{t+2}\ge HK$ and $t+2>C$, which contradicts a path without the asserted fork.

## Exact replay

```python
from fractions import Fraction
from functools import lru_cache
from math import prod

def valuation(value, prime):
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent

def bound(sides):
    conflict = sum(1 << i for i, p in enumerate(sides) if p in (19, 29))
    possible = [(mask, prod(p for i, p in enumerate(sides) if mask >> i & 1))
                for mask in range(1 << len(sides))]
    active = set()

    @lru_cache(None)
    def traverse(reference, residue, left, used):
        state = (reference, residue, left, used)
        assert state not in active, state
        charge = min(valuation(residue + 1, 3), left + 1)
        if charge > left:
            return (0, 1)

        active.add(state)
        cost = valuation(reference.numerator + reference.denominator, 2)
        assert cost >= 1
        modulus = 3**(left - charge + 1)
        bounds = []
        for mask, side in possible:
            if mask & used or ((mask | used) & conflict).bit_count() >= 2:
                continue
            unit = 2**cost * side
            multiplier = unit * 3**charge
            child_residue = ((residue + 1) // 3**charge) * pow(unit, -1, modulus) % modulus
            rest_cost, rest_product = traverse((reference + 1) / multiplier, child_residue,
                                               left - charge, used | mask)
            bounds.append((cost + rest_cost, multiplier * rest_product))
        active.remove(state)
        return (max(c for c, _ in bounds), max(k for _, k in bounds))

    result = [traverse(Fraction(1), r, 2, 0) for r in range(2, 27, 3)]
    return max(c for c, _ in result), max(k for _, k in result), traverse.cache_info().currsize

H = 3 * 2**81
for cutoff, sides, expected in (
    (17, (11,), (16, 6488064, 45, 104)),
    (19, (11, 19), (27, 252463546368, 197, 119)),
    (23, (11, 19, 23), (47, 6088725958716555264, 1536, 143)),
    (29, (11, 19, 23, 29), (53, 594772388388311924736, 2933, 150)),
    (31, (11, 19, 23, 29, 31), (68, 604174550303954359642226688, 27337, 170)),
):
    cost, product, states = bound(sides)
    stage = (H * product - 1).bit_length() - 2
    assert 2**(stage + 2) >= H * product and stage + 2 > cost
    assert (cost, product, states, stage) == expected
    print(cutoff, cost, product, states, stage)
```
