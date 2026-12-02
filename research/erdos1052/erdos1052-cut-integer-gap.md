# An integer gap for a cut of physical rows

Let $n$ be unitary perfect. Choose any nonempty set $J$ of its odd prime-power rows. Let $C_J=\sum_{x\in J}v_2(x+1)$. Write $O_J$ for the product of odd successor factors sent from rows in $J$ to rows outside $J$, including multiplicity. Likewise write $I_J$ for the odd factors received by $J$ from outside, including the binary successor. Then
$$
2^{C_J}O_J-I_J\quad\text{is a positive odd integer},\qquad
\min_{x\in J}x<|J|\,2^{C_J}O_J.
$$
This works for any cut, whether or not its rows belong to one supplier group. The incoming binary factors in $I_J$ are those of the original successor $2^a+1$, before any cancellation through simple rows.

In fact the exact product identity is
$$
I_J\prod_{x\in J}(1+1/x)=2^{C_J}O_J.
$$
Both sides arise by cancelling all internal odd factors from $\prod_{x\in J}(x+1)$ against the corresponding valuations of $\prod_{x\in J}x$. The numerator $2^{C_J}O_J$ is even, $I_J$ is odd, and the product of abundances is greater than one. Moreover,
$$
1\le 2^{C_J}O_J-I_J
=2^{C_J}O_J\left(1-\prod_{x\in J}\frac{x}{x+1}\right)
<2^{C_J}O_J\sum_{x\in J}\frac1x.
$$
The strict upper bound follows from $1-\prod(1-t_i)\le\sum t_i$ and $t_i=1/(x_i+1)<1/x_i$.

For a growing residual family, let $I$ be an arbitrary group of rows to delete and $J$ its nonempty complement among the growing rows. Suppose the fixed rows can absorb at most an odd product $K$. Write $D_I$ for the contribution of the compressed binary group to the bases in $I$. If the fixed rows send nothing to the growing rows, column balance gives
$$
O_J
\le K\,\frac{\prod_{x\in I}x}
{D_I\,F_{I\to I}},
$$
where $F_{I\to I}$ is the total odd output on edges internal to $I$. Thus the minimum remaining row is bounded by the cost of the remaining rows and the *unused receiving capacity* of the deleted rows. The denominator matters when the smaller deleted rows are already supplied from the binary group or from one another.

For example, if there is just one high-cost row of cost $c$, the other growing rows all have cost one, and their number stays fixed, the cut of all growing rows first gives a row $x=O(2^c)$. If deleting $x$ leaves the high row and all the remaining row values are $\gg z^2$ for some $z/2^c\to\infty$, the bound on the new cut is $O(2^c x)=O(2^{2c})$, a contradiction. This is the integer gap used in the [four-growing-repeated exclusion](erdos1052-width6-all-repeated.md).

The cut identity and the integer gap were replayed on every nonempty subset of the odd physical rows in the five known unitary perfect numbers.
