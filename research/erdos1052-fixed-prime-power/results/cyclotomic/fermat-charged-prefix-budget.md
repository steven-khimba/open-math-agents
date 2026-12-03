# Dyadic prefix cost forced by charged Fermat roots

Fix a core \(3^e\) and a pure Fermat witness with \(E=2^t\), \(t\ge4\). Let \(b_v=v_2(v+1)\) and \(j_v=v_3(v+1)\) for ordinary vertices. For a Fermat seed root \(r\), these satisfy \(b_r=1\) and
\[
 \frac{r+1}{2}=3^{j_r}\prod_{c\text{ ordinary child of }r}c.
\]
A root with \(j_r>0\) is charged. There is at least one, since \(F_t\equiv2\pmod3\) and the root product is \(F_t\).

Choose a group of root components whose total **root** charge \(J>0\). The normalized product \(3^J D\) of root shifts is 1 modulo \(2^{t+1}\). For the group of all Fermat roots the [squared root-product congruence](fermat-root-forks.md) strengthens this to \(1\bmod2^{2t+2}\). Let \(H\) be either available precision, or any greater precision independently known for the group. For every integer \(1\le h\le H\), there is a prefix of ordinary strict descendants, described below, such that
\[
 \boxed{\quad
 \sum_{v\text{ in prefix}}\log_2(2^{b_v}+1)
 \ \ge\ h-e\log_2 3+\log_2(1-2^{-h}).\quad}
\]
Only vertices with \(b_v<h\) can contribute. More precisely, the prefix does not reach past accumulated dyadic precision \(h\) on any path. This holds for arbitrary ordinary branching and does not assume any upper bound on the number of leaves.

## Truncation by remaining precision

For each ordinary child of a selected root, start with precision \(h\). At a reached vertex \(v\) with precision \(a>0\), use the proxy \(-1\) if \(b_v\ge a\). Otherwise expand
\[
 x_v=2^{b_v}3^{j_v}\prod_c x_c-1,
\]
using precision \(a-b_v\) for each ordinary child \(c\). Empty products are allowed. The expanded vertices are the prefix. All proxy values are odd nonzero integers. Induction gives \(x_v\equiv v\pmod{2^a}\): the replacement by \(-1\) is valid when \(b_v\ge a\), and the upstream shift supplies the missing \(b_v\) bits in every other case. Thus the product of the immediate child proxies, multiplied by \(3^J\), is congruent to 1 modulo \(2^h\). It is divisible by 3 since \(J>0\). Hence it cannot equal 1 and its absolute value is at least \(2^h-1\).

At each expanded vertex,
\[
 |x_v|\le 3^{j_v}(2^{b_v}+1)\prod_c|x_c|.
\]
Substituting these bounds throughout the group gives an upper bound \(3^e\prod_{v\text{ in prefix}}(2^{b_v}+1)\) for the absolute proxy product with its root charge. Comparing proves the inequality. The coefficient can be sharpened by accounting for the proxy signs. If \(A\) is the sum of prefix valuations, \(n_-\) counts negative expanded vertices, and \(c_-\) counts the nonempty paths described next, then
\[
 A+\min\{n_-\log_2(3/2),c_-\}
 \ \ge\ h-e\log_2 3+\log_2(1-2^{-h}).
\]
Positive proxy nodes have multiplicative error factor at most 1 relative to \(2^{b_v}3^{j_v}\prod|x_c|\); negative ones have factor at most \(3/2\). Also each negative expanded vertex has a negative child. Choose one such child and join along chosen edges. Unique ordinary suppliers make the resulting negative paths disjoint. Along each path, writing \(y_v=|x_v|\) and \(y_c\) for the chosen child's magnitude, we have \(y_v\ge2y_c+1\), whence
\[
 \frac{y_v}{y_v-1}\le\frac{1+1/y_c}{1+1/y_v}.
\]
The error factors telescope and have product at most 2 per nonempty path, including a possible frozen child of magnitude 1 at the bottom. This proves the sharpened estimate.

## How many small-valuation vertices are needed?

For every such precision \(h\), the total dyadic valuation of **all** strict descendants of the selected roots whose shift valuations are below \(h\) is at least \((h-O_e(1))/\log_2 3\). There must also be at least \(\log_2 H-O_e(1)\) distinct strict descendants with valuations below \(H\). To get the count, list those valuations in nondecreasing order \(b_1,\ldots,b_n\). Apply the prefix bound at \(h=b_i\), using \(\log_2(2^{b_j}+1)\le b_j+1\), to get
\[
 b_i\le C_e+\sum_{j<i}(b_j+1).
\]
For equal valuations this is still a valid upper bound. Iterating from the first value gives \(C_e+\sum_{i\le n}(b_i+1)=O_e(2^n)\). The same prefix bound at \(h=H\) forces this to be at least \(H\), as claimed.

If all leaves of the selected components have shift valuation at least \(H\), these are all **ordinary nonleaf** costs. For a single charged root with all leaf valuations at least \(t+1\), its internal dyadic valuation is therefore at least \((t+1-O_e(1))/\log_2 3\), with the sharper path estimate when applicable. Thus either a charged component contains a leaf of valuation below \(t+1\), or it spends this many units above its leaves. The all-root version provides the analogous joint bound at \(H=2t+2\). A lower bound on leaf size of \(2^H3^e\) suffices for the valuation hypothesis, whether or not a leaf is charged.

## Combining the new cost with the leaf and deficit budgets

For each root component let \(B_r\) be its span, \(L_r\) the sum of its leaf valuations, and \(k_r=\log_2(1+\text{least leaf prime})\). Define \(A_r\) to be any known lower bound on its internal dyadic valuation. Examples that may be used separately are:

- \(A_r=t+1\) for a pure neutral chain, from its final unit shifts.
- \(A_r=1\) if it has an ordinary fork.
- \(A_r=1+(t+1-O_e(1))/\log_2 3\) for a charged root with all leaf valuations at least \(t+1\), where the additional 1 is the root shift omitted by the prefix calculation.

Take the maximum when several apply to the same component. The [primitive deficit bound](fermat-unit-root-mass.md#aggregate-span-overhead-with-no-restriction-on-the-trees) gives independently \(B_r-k_r\ge B_r^2/(2(E+B_r))-O_e(1)\). The two constraints combine without counting the same internal vertex twice:
\[
 E+1\ \ge\ \sum_r L_r+
 \sum_r\max\left\{A_r,\ k_r-L_r+\frac{B_r^2}{2(E+B_r)}-O_e(1)\right\}.
\]
The first term includes the actual distinct prime exponents of all neutral Mersenne leaves, and may be lower-bounded by the [leaf counts in each residue class](fermat-component-budget.md). The root-charge alternative adds a mandatory precision cost when the charged trees are supported on high leaves. These bounds permit an unbounded number of roots and leaves and do not imply finiteness by themselves.
