# First-six leaf menu after deleting the charged Fermat root

Take the pure Fermat \(3^{11}\) branch at \(t\ge94\). Delete its
unique charged terminal. The retained forest has gain at least
\(6561/4096-2^{-90}\). It contains leaves 5 and 11 and the forced
edge from 5 to 19. Five units of charge remain after these two
leaves. The six-leaf minimum and earlier leaf cutoffs survive
removal of the terminal.
[Terminal-charge proof](../fermat-e11-reserved-cuts.md) ·
[Earlier leaf bounds](../../cyclotomic/fermat-fixed-lane-small-leaves.md)

The replay gives these seven possible pairs for the third and
fourth leaves:

| Third leaf | Fourth leaf |
|---:|:---|
| 23 | 31, 47, 53, 71 |
| 31 | 47, 53, 71 |

It gives 50 first-five prefixes before enforcing the sixth rank.
The sixth-rank extension leaves 503 ordered choices across 49
distinct first-five prefixes. The fifth leaf is at most
7,421,703,487,487, below \(2^{43}\), and is at most 191 unless the
third and fourth leaves are 23 and 31. The sixth leaf is at most
108,086,391,056,891,903, below \(2^{57}\).

## Exact gain bound

Any mixed parent of an ordinary prime \(p\) has another child
at least 11, since 5 is already supplied by 19 and 7 is in the
fixed core. Its label is at least \(22p-1\). The unary multipliers
below 22 are \(2,4,6,8,12,16,18\). Follow up to four unary steps
with these multipliers, rejecting composite labels and known
forbidden labels. A larger multiplier or a mixed parent starts
at \(22p-1\) or above and contributes at most the ordinary
telescoping cap from that label. At depth four use the generic
path cap from the current label.

The explicit unary prefixes belonging to different leaves are
disjoint, since they can first meet at a mixed parent. Spend the
charges of these unary prefixes jointly with the leaf charges.
Unexamined continuation charges can be ignored in this upper
bound. Start the two forced paths at 11 and 19 and multiply
their gain by \(6/5\) for the supplied child 5.

For each fixed prefix of the ordered leaves, the remaining
leaves are strictly larger than its last label. A finite
knapsack covers every eligible charged leaf below \(2^{95}\)
and every neutral leaf with dyadic exponent below 128. No
charged leaf remains at or above \(2^{95}\). The remaining
Mersenne exponents are odd and at least 129, so the sum of
their path log gains is at most \(8/[3(2^{129}-2)]\).
Using \(1/(1-x)\) as the gain factor for this log bound
accounts for arbitrarily many additional neutral leaves.
Every comparison uses exact fractions.

## Replay

```sh
python3 leaf-prefix-menu.py > leaf-prefix-menu.out
```

[Exact output](leaf-prefix-menu.out). SHA-256
`e18c55742accfc3b2c77792d9612e83622638e36534f932618b7f630f63b542b`.
