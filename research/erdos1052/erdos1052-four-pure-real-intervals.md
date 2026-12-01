# Real interval exclusions for four pure seed arms

The [exact replay](erdos1052-four-pure-real-intervals.py) proves two
finiteness results:

- At fixed seed 5, four pure paths all starting at 3 have only
  finitely many solutions, even if the paths overlap.
- At total transfer \(T=3^u\) or \(T=5^u\), for \(1\le u\le100\),
  there are only finitely many unitary perfect numbers with at
  most four unary binary arms and repeated output confined to their
  terminals, apart from direct transfer at the binary seed.

No bound on any arm length is used. Run
`python3 erdos1052-four-pure-real-intervals.py --max-power 100`
in this directory. The default check reaches power 36 for a shorter replay.

## The prefix intervals

A path from a positive odd anchor \(x\), with total dyadic cost
\(S\), gives a normalised endpoint \(P/2^S\). Its forward cumulative
costs are marker positions in a binary expansion, so
\[
 P/2^S=x-\sum_j2^{-c_j}.
\]
Fix a dyadic precision \(H\). Enumerate all path prefixes up to
cumulative cost \(H\), retaining the actual prime vertices in each
prefix. A prefix can stop its visible part at any vertex, as the
next cost can skip the horizon. If the prefix has upper normalised
value \(N/2^H\), unobserved markers subtract at most \(2^{-H}\).
Thus the corresponding interval is \([(N-1)/2^H,N/2^H]\).
The code only rejects integers shown composite by a small divisor
or a Miller–Rabin witness. It need not certify primality of the
integers it retains, as those only enlarge the cover.

For two prefix intervals, scale by \(2^{2H}\). Their product ranges
between \((N-1)(M-1)\) and \(NM\). In the application to a genuine
binary forest, discard any pair of prefixes sharing a prime vertex:
that prime would have two parents in the simple successor graph.
The odd anchors themselves are not included in the disjointness
test. Match two product intervals and test cross-disjointness of
the retained prefix vertices. A target outside this finite closed
cover cannot be a limit of normalised four-arm products.

The matching test sorts pair intervals on their upper endpoints.
For a fixed first pair \([l,h]\) and a product target \(R\), each
candidate second interval \([v,w]\) must have \(w\ge R/h\) and
\(v\le R/l\). Since \(w-v\) is bounded by the maximum sum of the
two one-arm upper endpoints in scaled integer units, the search
can bound \(w\) on both sides. Every candidate in that window is
then checked using both exact endpoints and the vertex masks.

## The two rectangle exclusions

For four paths from 3, normalised endpoints are between 2 and 3.
If \(5\prod_i P_i=2^a+1\) in an infinite family, pass to a subsequence
with \(a-\sum_iS_i=c\) fixed. The limit product is \(2^c/5\).
The only possibilities from the elementary interval are \(c=7,8\).
The 24-bit prefix check excludes both, without using disjointness.

For actual unary binary arms with terminal-only repeated output,
the [four-root reduction](erdos1052-four-unary-seed-arms.md) makes
the only potential unbounded case one with four growing roots and
direct repeated factor \(D_0=2^b+1\). If the total transfer is a
power of 3 or 5, then \(D_0\) equals that prime: any larger
power of the same prime would require a different dyadic exponent
\(b\) despite the order of 2 modulo the prime fixing it. The odd
anchor of each pure arm is its terminal repeated product, so the
four anchors multiply to \(T/D_0\). For \(T=p^u\) the anchors are
\(p^{j_1},\ldots,p^{j_4}\), with \(\sum j_i=u-1\).

Since the whole binary group has abundance \(T2^{\sum_iS_i-a}\)
strictly between one and two, necessarily
\(a-\sum_i S_i=\lfloor\log_2 T\rfloor\). The target limit is
\(2^{\lfloor\log_2T\rfloor}/D_0\). The 34-bit interval check
excludes it for every anchor tuple in each stated power. It skips
tuples whose target is below the product of the one-arm lower
bounds \(\max(1/2,x-1)\). These bounds hold throughout the prefix
intervals, since the total possible subtraction is at most one,
and the first marker from anchor 1 has cost at least two. In fact
the check bounds \(a\) in this remaining branch by
\(\lfloor\log_2 T\rfloor+136\): every interval endpoint has
denominator dividing \(2^{136}\), so the excluded target is at
distance at least \(1/(D_0 2^{136})\) from the cover, and the exact
normalised product differs from the target by
\(2^{\lfloor\log_2 T\rfloor-a}/D_0\). The
[residual enumeration](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite)
then bounds the residual groups.

## Large powers of five in the three-arm gap

There is a further uniform exclusion, independent of the finite
prefix table. At \(T=5^u\), let
\(W=T/2^{\lfloor\log_2T\rfloor}\). With at most four unary arms
and terminal-only repeated output, there is no solution in either
of these ranges:

- \(u\ge22\) and \(399/200\le W\le1999/1000\).
- \(u\ge98\) and \(2-2^{-53}\le W<2\).

To bound the direct contribution, if 5 divides the binary seed,
write \(a=2m\) with \(m\) odd. For each \(1\le j\le v_5(m)\),
put \(Y=2^{2\cdot5^{j-1}}\). The quotient \((Y^5+1)/(Y+1)\)
has exactly one factor of 5 by lifting, and is greater than 5.
A prime factor other than 5 cannot divide \(Y+1\), since the
quotient is \(5\pmod{Y+1}\). Its order for 2 is consequently
exactly \(4\cdot5^j\), since it divides \(Y^5+1\) but not
\(Y+1\). It is a simple seed root, distinct for each \(j\).
Each such root needs its own terminal, so \(v_5(m)\le4\) and
the direct contribution is at most \(5^5\).

The largest odd terminal anchor \(x\) therefore satisfies
\(x\ge5^{\lceil(u-5)/4\rceil}\). Its terminal is at least
\(2x-1\), so the entire arm has abundance at most \(x/(x-1)\)
by the [chain bound](erdos1052-direct-fermat-pure-forest.md#exact-abundance-and-leaf-bounds).
Dropping this arm leaves at
most three unary arms. Their abundance is strictly below \(W\)
and at least \(W(1-1/T)(1-1/x)\), using \(T\le2^a+1\). In
each of the displayed ranges that lower bound exceeds the
appropriate left endpoint of the already verified
[three-arm gaps](erdos1052-unbounded-five-unary-gaps.md):
997/500 or \(2-2^{-52}\). This is impossible. The lower-bound
comparisons hold already at \(u=22\) and \(u=98\) respectively,
and only improve with \(u\). In particular the first interval
excludes a positive-density set of exponents \(u\), by the
irrational rotation of \(u\log_2 5\).
