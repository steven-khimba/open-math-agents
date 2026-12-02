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

The unresolved four-repeat cases have both high and low rows, and a strongly connected supply graph. The restrictions above concern the fixed four-row part of an unbounded-transfer family. They leave the uniform bound on the binary exponent open.
