# An acyclic physical-packet budget in the transfer determinant

Let $S$ be a nonempty downstream-closed set of repeated origins. Use the actual grouped transfer ledger of a unitary perfect number. For each receiver $q\in S$, let $u_q$ be the aggregate exterior valuation, $V_{pq}$ the aggregate valuation sent by group $p$ to $q$, and $e_q$ its full exponent. After self-return cancellation put

$$
d_q=e_q-V_{qq}=u_q+\sum_{p\ne q}V_{pq},\qquad
g_q=\gcd\big(u_q,(V_{pq})_{p\ne q}\big).
$$

Both $d_q$ and $g_q$ are positive. Let $M=\operatorname{diag}(e)-V$ and $M'=M\operatorname{diag}(g_q^{-1})$. The reduced two-logarithm denominator at a chosen $p\in S$ divides $g_p\det M'$ by the primitive-column reduction. In particular at the near-ceiling scale $h=\log(D/G_*)$, the downstream determinant estimate gives

$$
 \frac{h}{C\log p}-1\le\log g_p+\log\det M'                 \tag{1}
$$

for an absolute effective constant $C$. The statements below refine the right-hand side using actual physical suppliers and do not assume bounded branching or packet-band count.

## Physical parallel options and the exact entropy cost

For each receiver $q$, make one parallel directed edge from $p$ to $q$ for every actual row of group $p\ne q$ paying a positive valuation $v$ at $q$. Give that option weight $v/g_q$. Add one exterior edge $0\to q$ of weight $u_q/g_q$ when $u_q>0$. Exterior may instead be split into physically known distinct options, with no change to the weighted determinant. The column scaling divides the aggregate valuations (V_{pq}). It need not divide an individual packet, so weights can be positive fractions below one.

A rooted choice uses one incoming option at every vertex of $S$ and contains no directed cycle in $S$. Thus following its edges backwards always reaches $0$. Let $\mathcal F$ be the set of such choices and $W_F$ the product of its selected weights. Expanding one column at a time gives

$$
 \det M'=\sum_{F\in\mathcal F} W_F.                          \tag{2}
$$

Indeed an exterior option supplies its weight times the column vector $\mathbf e_q$. A packet from $p$ supplies its weight times $\mathbf e_q-\mathbf e_p$. The unweighted columns around a cycle sum to zero. A choice reaching $0$ has unweighted determinant one, by ordering vertices along the resulting trees. These statements include parallel choices, which are kept distinct. Aggregating them by donor gives back the original integer determinant.

Write $A_{pq}$ for the number of packet options from $p$ to $q$, and $m_q$ for the number of all options at $q$, including its exterior option when present. The exact count $N$ of rooted choices has the inexpensive formula

$$
 N=|\mathcal F|=\det(\operatorname{diag}(m_q)-A),             \tag{3}
$$

obtained by setting every option weight to one in (2). In particular $0<N\le\prod m_q$. If $\mathcal P=\sum m_q$ is the total number of distinct packet-and-recipient choices, then

$$
 \log N\le\sum_q\log m_q\le |S|\log(\mathcal P/|S|).
$$

With aggregated exterior choices there are at most $a+2$ choices per recipient, since every residual physical row spends one dyadic unit and total cost is at most $a+1$. The exact determinant count can give a much smaller result. One can also apply the closed-walk discounts from `erdos1052-primitive-transfer-forest.md` to the count fractions $A_{pq}/m_q$, separately from the transfer fractions $V_{pq}/d_q$.

There is a direct maximum-forest consequence:

$$
 \log\det M'\le\log N+\max_{F\in\mathcal F}\log W_F.         \tag{4}
$$

An optional interpolation is to replace every primitive weight $w$ by $w^\beta$ in (2) to form a matrix $M_\beta$, with the diagonal reset to the sum of incoming powered weights. For $\beta>1$, Hölder gives

$$
 \log\det M'\le(1-1/\beta)\log N+(1/\beta)\log\det M_\beta.
$$

The limit as $\beta$ tends to infinity yields (4). This permits a finite weighted determinant if a direct maximum forest optimisation is inconvenient. Equivalently, a maximum in (4) is a maximum weight arborescence rooted at $0$, assigning each option the cost $\log w$.

## Threshold correction for heavy cyclic packets

Fix a real threshold $t$. Keep only options of weight at least $e^t$. Compute SCCs on the repeated vertices using these heavy cross options in their forward direction. Let $s(t)$ count the source SCCs of that graph which have **no** heavy exterior option. Every rooted choice must have a light incoming option at some vertex in each of these SCCs. Otherwise the chosen parents would remain inside that SCC and would eventually cycle. The SCCs are disjoint, so any rooted choice has at most $|S|-s(t)$ heavy options. This is an upper bound even when a maximum heavy partial forest cannot be extended while keeping all its heavy arcs. For an exact bound at one threshold, minimise the number of light options in a full rooted arborescence.

Take $t_0$ to be the logarithm of the smallest option weight, possibly negative. Integrating the heavy-choice count gives

$$
 \max_{F\in\mathcal F}\log W_F
 \le |S|t_0+\int_{t_0}^\infty(|S|-s(t))\,dt.                \tag{5}
$$

The integrand is zero above the largest option and changes only at distinct option weights. One can also start the integral at zero and drop all negative log contributions for a less sharp upper bound. This correction catches high packet weights that occur chiefly within closed cycles. In contrast, summing the largest packet at each target can spend all members of such a cycle simultaneously.

Combining (1), (4) and (5) bounds near-ceiling complexity by actual options that can coexist in a rooted supply network. In the exponential near-ceiling range $h\ge\gamma a$, take a small indirect binary receiver $p\le(\log(a+3))^{O(1)}$ and its downstream set $S$. Its genuine binary receipt gives $g_p\le u_p$ and $u_p\log p\le\log D=O(a)$. If $|S|=o(a/(\log a\log\log a))$, the two overheads $\log g_p$ and $\log N\le|S|\log(a+2)$ are negligible on the scale $a/\log\log a$. Hence there must exist one rooted forest of actual packet options with

$$
 \sum_{\text{selected packets into }q}\log(v/g_q)
 \gg_\gamma a/\log\log(a+3).
$$

Here selected exterior choices contribute at most $O(|S|\log a)$ in total and may be discarded at that scale. This is a joint acyclic constraint on the heavy packets. It does not imply that different chosen packets have different physical suppliers: a branching simple row can pay different receiver bases. If one row of full value $x$ supplies $k$ of the selected packets, its contribution is at most

$$
 k\log(\log x/k)-\sum_{q\text{ selected from that row}}\log(g_q\log q),
$$

by AM–GM on its $k$ chosen odd logarithmic weights. Thus physically concentrated fanout incurs a $k\log k$ penalty rather than permitting every selected child to use the row's entire height. A further step would be needed to bound the number of packet bands from this constraint alone.

## Exact three-vertex replay

For a reproducible example it suffices to give the exterior valuation array and the list of physical cross packets $(\mathrm{origin},\mathrm{receiver},\mathrm{valuation})$, with repeated list entries if distinct physical rows have the same weight. The column sums supply $d_q$ and the grouped gcds supply $g_q$. To recover the actual rational coefficient at a chosen receiver one additionally needs the dyadic cost vector, but it is unnecessary for the forest sum, count and threshold.

Take $u=(4,0,0)$ and physical option list

```
(1,2,10), (1,2,2), (2,1,9), (2,1,3), (2,3,10), (2,3,2), (3,2,4)
```

Then $d=(16,16,12)$, $g=(4,4,12)$, and option counts are $(3,3,2)$. There are four rooted choices among the 18 unrestricted choices. Each rooted choice must use $0\to1$, one of the two $1\to2$ packets, and one of the two $2\to3$ packets. The primitive determinant is exactly $3$, and the largest rooted weight is $25/12$. At threshold weight $2$, the two heavy options point $1\leftrightarrow2$ without a heavy exterior option. Along with the isolated third vertex this gives $s(t)=2$ and at most one heavy choice. The companion rational enumeration `erdos1052-physical-packet-forest-example.py` checks all five values. This is an abstract packet ledger, not a purported solution of any row equation.

## Why coupled cuts cannot bound the determinant by packet count alone

There are abstract two-donor ledgers with positive exact group-cut losses, arbitrarily small global abundance gap, just one cross option at each origin, and arbitrarily large primitive determinant. Use bases $3,5$, exterior valuations $u,1$, transfers $M$ copies of 5 from group 3 and $N$ copies of 3 from group 5, and no self-returns. Take $D=3^u5$ and $b=\lceil\log_2D\rceil$. By irrational rotation of $u\log_2 3$, the global log gap $\delta=b\log2-\log D>0$ can be made arbitrarily small.

For each such $u$ fix an integer $c_3\in[1,b-1]$ and $c_5=b-c_3$. The two group dissipations are

$$
 B_3-\operatorname{out}_3=(N+u)\log3-M\log5,
 \qquad B_5-\operatorname{out}_5=(M+1)\log5-N\log3.
$$

Their sum is exactly $\log D$. By irrational rotation of $N\log3/\log5$, choose positive and arbitrarily large $M,N$ to put the first in the open interval $(c_3\log2-\delta,c_3\log2)$. Then setting $\log A_i=c_i\log2-(B_i-\operatorname{out}_i)$ gives two positive group log abundances summing to $\delta$. All coupled group cuts therefore hold. The primitive determinant is

$$
 \frac{N+uM+u}{\gcd(N,u)},
$$

unbounded as $M,N$ grow with $u$ fixed. The number of rooted choices is nevertheless three and the number of cross options at each origin is one. The example uses specified group abundances rather than actual products of physical row factors. It demonstrates that the cut and determinant identities alone do not control packet amplitudes from packet count, even as the global cut tends to the dyadic ceiling. It does not make the gap exponentially small in the dyadic budget or realise the physical simple forests.
