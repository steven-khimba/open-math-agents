# Neutral leaves between exact endpoint cuts

Take a numerical cut of a fixed-core supplier forest, and remove
any union of complete disjoint terminal subtrees consisting only of
uncharged vertices. Write \(F'\) for what remains, \(S'\) for its
dyadic span, and \(h>2\) for the least span in the removed forest.
Let \(H\) be the gain of that forest. Suppose the rational reference
\(V\) has reduced denominator dividing \(D_0 2^{S'+C_0}\), for fixed
integers \(D_0,C_0\) with \(D_0\) positive and odd, and
\[
                         |V-H|\le C(1+x)2^{-x}.
\]
For example, take \(V=\Gamma/\rho(F')\) in the
[signed cyclotomic comparison](signed-packet-cut-grid.md), with \(x\)
the numerical cutoff in bits capped at the precision of the lane.

Partition the removed forest into maximal runs of unary unit edges.
A run with first and last spans \(s,t\) contributes
\(2^{1-s}-2^{-t}\) to the sum of first-order vertex terms. A start at
a leaf contributes at the exponent \(k-1\), where \(k\) is the leaf
span. Call every other start and every end an exceptional endpoint,
and count those endpoints with multiplicity even if opposite terms
cancel. Below \(2h\), every exceptional endpoint comes from a
terminal or a break of the unary unit rule. A merger has span at least \(2h+1\),
so its shifted start is outside this range, but a child whose run
ends before the merger can contribute an end.

Consider two integers \(u<v\) at or beyond \(\max(h,S'+C_0)\)
and at most \(\min(x-C_2\log_2 h,,2h-C_3)\). If both
\((u,u+C_1\log_2 h]\) and \((v,v+C_1\log_2 h]\) contain no run
endpoints, including leaf starts, then
\[
\#\{\text{leaves with }u<k-1\le v\}
\ \le\ \#\{\text{exceptional endpoints in }(u,v]\} .
\tag{1}
\]
Here \(C_1,C_2,C_3\) depend only on the fixed parameters, and the result
holds for all sufficiently large \(h\). The endpoint signs and
whether the marked subtrees have future suppliers are unrestricted.

## Why the two prefixes are exact

Let \(T_w\) be one plus the signed run endpoints through exponent
\(w\), each endpoint evaluated at base \(1/2\). The denominator of
\(V-T_w\) divides \(D_0 2^w\). The first-order expansion of \(H\)
has error \(O(2^{-2h})\). Indeed, the sum of reciprocals of marked
labels is \(O(2^{-h})\) by the [leaf path cover](limit-abundance.txt)
and distinct neutral leaf exponents. For a marked vertex \(p\) of span
\(B_p\), exact cancellation gives \(1/p=2^{-B_p}\rho_p\), where
\(\rho_p\) is the gain of its descendant subtree. Uniformly
\(\rho_p=1+O(2^{-h})\), so replacing the sum of reciprocals by
\(\sum_p2^{-B_p}\) costs \(O(2^{-2h})\). The products of two or more
reciprocals in \(H\) contribute another \(O(2^{-2h})\).
At exponent \(j\) the number of endpoints is \(O(j+1)\): starts
are vertices at span \(j+1\) and ends are vertices at span \(j\).
If the next \(C_1\log_2 h\) positions are empty, this bounds the
signed endpoint tail by \(O(h2^{-w-C_1\log_2 h})\). The cutoff error
is \(o(2^{-w})\) for sufficiently large \(C_2\), using \(w\le 2h\).
The first-order error is at most \(O(2^{-C_3})2^{-w}\).
For large \(C_1,C_3\), the sum of the three errors is less than
\(1/(D_0 2^w)\), so \(V=T_w\). This equality applies whether \(V\)
lies above or below the marked gain. If \(V\) has a reduced odd
denominator greater than one, a single empty interval is already
impossible. The argument below concerns the case in which the
prefix can equal \(V\).

## Why neutral starts cannot cancel cheaply

From \(T_u=T_v\), multiply the contributions in \((u,v]\) by
\(2^v\). The leaf starts give distinct powers \(2^{v-(k-1)}\),
all with the same parity of exponent since every Mersenne exponent
\(k>2\) is odd. Factoring out the common parity when it is odd,
the resulting leaf sum has the form \(\sum_i4^{j_i}\) with distinct
\(j_i\). The exceptional endpoints must represent the negative
of the original leaf sum as signed powers of two.

For an integer \(n\), let \(w(n)\) be the minimum number of signed
powers of two needed to represent it. Pair unit terms in a minimum
representation. This gives \(w(2m)=w(m)\) and
\(w(2m+1)=1+\min(w(m),w(m+1))\). Also
\(|w(m+1)-w(m)|\le1\). Consequently
\(w(4m+1)=1+w(m)\): the two candidates in the odd recursion are
\(w(2m)=w(m)\) and \(w(2m+1)\ge w(m)\). Together with
\(w(4m)=w(m)\), this proves that the leaf sum requires one signed
power per leaf even when representations may use carries and
borrows. This proves (1).

## Comparing two forests without an odd denominator marker

The same conclusion holds for a signed comparison of two neutral
marked forests. Assume the same rational denominator and precision
hypotheses with \(H=H_1/H_2\), using the smaller least span to set
\(h\). Expand the ratio to first order, taking endpoint signs from
the second forest with a minus sign. Its error is still
\(O(2^{-2h})\), since each forest has reciprocal sum \(O(2^{-h})\).
Two intervals with no endpoints in either forest give equal exact
prefixes. Leaves of the same exponent in the two forests cancel.
The remaining leaf contribution is a signed sum \(\sum_i\pm4^{j_i}\)
with distinct positions, up to the common factor of two. It still
requires one signed power per occupied position: the recursion above
also gives \(w(4m-1)=1+w(m)\) by symmetry \(w(-n)=w(n)\), so the
same induction applies to digits in \(\{-1,0,1\}\).

Consequently the number of differing leaf starts between the two
exact prefixes is at most the combined exceptional endpoint count
in that interval. The quantitative alternative below also holds
with the differing leaves in place of all marked leaves. This
applies to the [finite–limit disagreement comparison](passive-open-terminal-density.md#removing-passive-mass-from-a-finitelimit-disagreement)
when both marked families are neutral and the retained ratio has
the stated denominator bound.

If the odd denominator bound \(D_0\) grows, add \(\log_2 D_0\)
to each required empty-interval length, cutoff margin and
second-order margin. This makes all three errors smaller than
the grid spacing \(1/(D_0 2^w)\) with the same constants. The
prime-free-block argument still applies if the chosen blocks
exceed that increased empty-interval length.

## A quantitative alternative

Suppose the interior window contains three consecutive disjoint
intervals with \(r\) marked leaf starts in the middle one. Let \(L\)
be the shorter length of the two outer intervals and assume
\(L\ge h^\beta\) for a fixed \(\beta>0\). The number of exceptional
endpoints across the window is at least
\[
                             \min\{r,Lh^{-o(1)}\}.
\]
To see this, lay the periodic [prime-free blocks](prime-free-open-terminal-density.md)
in each outer interval, shifted by one so that they avoid all leaf
starts. There are \(Lh^{-o(1)}\) disjoint blocks in each interval,
each longer than \(C_1\log_2 h\). Either one entire outer family
contains an exceptional endpoint in each block, or there is an
endpoint-free block on both sides. Choose the two cut positions
at the beginnings of those empty blocks and apply (1). In
particular, when both outer lengths are proportional to \(h\) and
the middle interval contains \(\gg h/\log h\)
actual marked leaf starts, the exceptional endpoint count is at least
\(h^{1-o(1)}\), even in the dyadic denominator case. The bound
allows arbitrary terminal width and does not assume the ends of
the unit runs are beyond the window.

If the marked components are unary chains with all terminal spans
above the window, each exceptional endpoint in the window is
attributable to a nonunit edge, with at most two endpoints per
edge. At least half the lower bound therefore counts distinct
nonunit edges. This applies when the terminals stay open until a
cutoff \(Y\), their next suppliers are at most \(\Lambda\) times
their labels, and \(\log_2(Y/\Lambda)\) exceeds the window.

[Exact replay](check_neutral_endpoint_balance.py) checks the minimal
signed weight for small leaf sums by enumerating signed representations
independently of the recurrence, and checks run compression on every
nonempty pattern of ten positions. [Output](neutral-endpoint-balance.out)
