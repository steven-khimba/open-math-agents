# Four fixed repeated rows at width eight

Suppose a width-eight family has unbounded binary transfer and all four of its fixed rows are repeated. The [width-seven limit argument](erdos1052-width7-fixed-triple.md) leaves a fixed closed set $S$, with four growing rows outside it. Let $C_S$ be the sum of the four fixed dyadic costs and let $D_S$ be the product of their exterior input. These satisfy $D_S A_S=2^{C_S}$, where $A_S$ is the product of the four fixed abundance factors. A row is high when its dyadic cost is at least two. Draw a directed edge to each distinct odd base in the successor of a row.

## Strong connectivity

Each row has an odd recipient, which cannot be itself. A proper terminal strongly connected component of order two would be a mutual pair. By [reciprocity](erdos1052-k3-all-repeated-exclusion.md), the costs would each be one, and its equations would be

$$
p^e+1=2q^h,\qquad q^f+1=2p^k,\qquad h\le f,\quad k\le e.
$$

If both receiving inequalities were strict, the equations would give both $p^e<q^f$ and $q^f<p^e$. By symmetry suppose $h=f$. Substitution gives $p^e+3=4p^k$ and therefore $p^k=3$. The resulting $q^f=5$ is impossible for a repeated value.

A proper terminal component of order three has exterior deficit product 7 or 15 by the [three-repeat classification](erdos1052-width7-fixed-triple.md#three-repeated-rows), without using the binary forest exclusion. The fourth row $b^g$ cannot send to itself, so its entire odd output divides that deficit product and is greater than one. If the product is 7, its odd output is exactly 7. A primitive prime divisor at order $2g$ [exists for an odd repeated base](https://zenodo.org/records/2131326), so $2g\mid6$, $g=3$, and $(b^3+1)/(b+1)=b^2-b+1=7$. Thus $b=3$. But the terminal triple already contains 3, since otherwise its abundance is at most $(26/25)(50/49)(122/121)<8/7$. If the deficit product is 15, a primitive recipient cannot be 3 and must be 5. This forces $2g\mid4$, hence $g=2$. An even power cannot supply 3 and the available exponent at 5 is one, so $b^2+1=10$. Again $b=3$ is occupied. These are all the proper terminal components, since no singleton is closed. The four-repeat graph is therefore strongly connected.

## Excluding all four high

In an all-high group, no edge can be reciprocal. A row with one recipient has a Mersenne base by the primitive-prime argument. There must be a directed edge between two rows with one recipient each. To see this, there are at most six edges, so at least two vertices have outdegree one. If exactly two do, the graph has six edges and is an orientation of the complete graph, so those two vertices are adjacent. If exactly three do and there is no edge between them, all three point to the remaining vertex. It would have no outgoing edge by reciprocity. If all four do, every edge joins two such vertices.

Apply the [singleton Mersenne-edge theorem](erdos1052-width8-three-repeats.md#a-singleton-edge-between-mersenne-bases). The edge just found has to be $3^3\to7$, and the row at 7 has only one recipient. In particular 3 and 7 are both occupied, and a recipient $q$ of 7 cannot be Mersenne. Denote the fourth base by $r$. If $r$ is Mersenne, only $q$ can supply 3, since Mersenne primes greater than 3 are $1\bmod3$. If $r$ is not Mersenne, then $q,r$ each have at least two recipients. There are again six edges and every pair is adjacent. In particular $q$ supplies 3 because the unique recipient of 3 is 7. Thus $q\equiv-1\pmod3$ in either case.

Since 7 has just one recipient, $(7^f+1)/8=q^h$ for odd $f\ge3$ and $h\ge1$. The left hand side is $1\bmod3$, forcing $h$ even. This would give a negative-base Nagell–Ljunggren solution with base $-7$ and exponent $h\ge2$. Proposition 1 of [Bennett and Levin](https://arxiv.org/pdf/1312.4037) excludes that solution because it is outside their four exceptions and $h$ is even. This contradiction excludes the all-high group.

If there is both a high row and a low row, some low row must have odd exponent. Otherwise every low row has even exponent and none can supply a base $3\bmod4$. There would be no directed path from a low row to a high row. Each odd low row needs at least two recipients, since an odd row with just one recipient has a Mersenne base and would be high.

## Excluding exactly three high

The low row has odd exponent. Write its base as $p$. It supplies at least two high rows and cannot supply all three, since each high row it supplies is forbidden by reciprocity from returning supply. Write $A,B$ for the high rows it supplies and $R$ for the third high row, which supplies $p$. Each of $A,B$ must supply at least one of the other high rows. If neither supplies the other, both have sole recipient $R$. By reciprocity $R$ then only supplies $p$. The two singleton edges into $R$ would each be $27\to7$ by the Mersenne-edge theorem, impossible with distinct bases.

Otherwise label so that $A$ supplies $B$. Then $B$ has sole recipient $R$. If $R$ has sole recipient $p$, the edge $B\to R$ forces $B=27$ and makes 7 the base of $R$. The edge from $p$ to 3 implies $p\equiv-1\pmod3$. But the alternating quotient at the row on 7 is $p^v$ for an odd $v$ by the negative-base square exclusion used above. The quotient is $1\bmod3$, a contradiction.

If $R$ has another recipient it must be $A$. Reciprocity now forces $A$ to have sole recipient $B$. The edge $A\to B$ gives $A=27$ and makes 7 the base of $B$. The base of $R$ is $-1\bmod3$ because $R$ supplies $A$. Since $B$ supplies only $R$, the alternating quotient at 7 again is $1\bmod3$ and would be an even power. This removes the last three-high configuration.

## When exactly one row is high

Let the high row be $z^g$ of cost $c$. The finite check below gives $c=C_S-3\ge13$, so $z\ge 2^c-1\ge8191$. The least repeated base cannot be $z$. If it were, the balance and the product inequality $1-\prod_i(1-t_i)\le\sum_i t_i$ would give

$$
0<2^{c+3}-D_S
=2^{c+3}\left(1-\frac1{A_S}\right)
<\frac{32\cdot2^c}{(2^c-1)^2}<1,
$$

contrary to integrality. The least base therefore has cost one and even exponent. An odd exponent at the least base would force its successor to contain the nontrivial odd part of the base plus one, whose prime factors are all smaller than the base.

Suppose in addition that $z^g$ has only one odd recipient. Then $z=2^c-1$ is Mersenne and $z$ must receive its entire demanded exponent from within $S$. To prove this, if $z\mid D_S$ then the bound

$$
A_S\le(10/9)(26/25)(50/49)(122/121)<8/5
$$

gives $5<D_S/z<9$. The quotient is odd, so $D_S=7z$ and the group contains the base 7. It also contains base 3 of exponent two. Indeed the target abundance is greater than $8/7$, while without 3 the abundance is bounded by $(26/25)(50/49)(122/121)(1+8191^{-3})<8/7$. If 3 appears with exponent at least four, replace $122/121$ by $82/81$ in that upper bound to reach the same contradiction. The exponent at 3 is even because its row is low.

The row $3^2$ supplies 5, so the four bases are $3,5,7,z$. The even exponent $e$ at 7 can send only to 5. Primitive order $2e\mid4$ forces $e=2$, and the row sends two copies of 5. Strong connectivity now forces 5 to supply $z$, since neither even row can do so. The sole recipient of $z$ cannot be 3 by primitive order, cannot be 7 by the singleton Mersenne-edge theorem, and cannot be 5 by reciprocity. This is a contradiction. Thus a surviving single high row with a lone recipient has no exterior demand at its base.

## Finite transfer check

The [ordered residual replay](erdos1052-four-row-transfer-replay.py) applies to $D_S$ directly, since the cancellation equation and the capacity at every base dividing $D_S$ are its only supply conditions. Every composite $D_S\le524289$ is covered by the [existing exact enumeration](erdos1052-four-row-transfer-range.md#exact-residual-enumeration), whose candidate tuples each contain a simple row. The additional replay below checks every odd $3\le D_S\le61439$, including primes, and finds no tuple of four repeated rows in 8,088,976 states. In particular a surviving four-repeat group has $C_S\ge16$.

```python
from runpy import run_path

replay = run_path("erdos1052-four-row-transfer-replay.py")
residuals = replay["residuals"]
base_of = replay["BASE_OF"]
states = 0
for transfer in range(3, 61440, 2):
    rows, visited = residuals(transfer, tighten=True)
    assert all(any(value == base_of(value) for value in row) for row in rows), transfer
    states += visited
assert states == 8_088_976
```

## Consequence for width eight

The remaining four-repeat cases have one or two high rows. For two high rows, the possibilities are [both branching](erdos1052-width8-four-repeats-two-high-branching.md), [both singleton with the same low recipient](erdos1052-width8-four-repeats-two-high-common-recipient.md), and [all other cases with a singleton](erdos1052-width8-two-high-singletons.md). The [one-high argument](erdos1052-width8-four-repeats-one-high.md) excludes the final configuration.

By the [width-seven limit argument](erdos1052-width7-fixed-triple.md), unbounded transfer at width eight requires exactly four fixed rows, including a repeated row. The [one-repeat](erdos1052-width8-one-repeat.md), [two-repeat](erdos1052-width8-two-repeats.md), and [three-repeat](erdos1052-width8-three-repeats.md) arguments exclude the other fixed sets as collected in the [research index](README.md). Hence the binary transfer is uniformly bounded through residual width eight. Bounding the binary exponent remains open.
