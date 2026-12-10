# A uniform forest bound for a single repeated base 1 modulo 3

Suppose \(n\) is unitary perfect with a unique repeated odd prime power \(z^e\), where \(z\equiv1\bmod3\), \(e\ge3\), and \(a=v_2(n)\ge8\). The following hold without an upper bound on \(z\) or \(e\).

1. If \(z\ge31\), then \(v_2(a)=1\).
2. If \(z\ge61\), then simple 7 has a simple supplier.
3. If \(z\ge103\), then simple 13 supplies 7. In particular, if also \(z\equiv-1\bmod7\) and \(e\) is odd, the repeated row would supply 7 too. That entire family has \(a\le7\).

The last conclusion applies to bases 223, 433 and 853 among the [fourteen remaining odd-exponent bases](erdos1052-h2-repeated-exponent-phases-2026-12-10.md) below 1269. The result gives a uniform binary-exponent bound for those three bases when their repeated exponent is odd.

## Removing the supply into 3

The [binary seed argument](erdos1052-h2-repeated-exponent-phases-2026-12-10.md#when-the-repeated-row-forces-simple-3) ensures that 3 is present and simple. For odd \(a\), the binary seed supplies 3 and every other simple prime is \(1\bmod3\). For even \(a\), the first Fermat layer supplies a prime \(r\equiv2\bmod3\). It is simple because \(z\equiv1\bmod3\). Its row supplies 3 and no other simple prime can be \(2\bmod3\). The seed already supplies \(r\), so no other row may send to it.

Remove 3 and, when present, \(r\). The remaining simple primes are \(1\bmod3\), and every odd successor recipient is among the remaining primes or is \(z\). The directed edges from a simple row to its simple recipients strictly decrease, and each recipient has at most one supplier. The resulting finite forest has terminal primes \(q=2^k z^b-1\), where \(k\ge1\), \(b\ge0\), and \(k\) is odd by reduction modulo 3.

## Abundance of the remaining forest

Each vertex is on the path from some terminal towards its ancestors. An upward path starting at \(q\) has abundance at most \((q+1)/(q-1)\) since each parent \(p\) satisfies \(p-1\ge 2(q-1)\). The extremal factors telescope. Multiplying the path bounds over terminals gives a forest upper bound, since overlap only increases the product.

For uncharged terminals, \(b=0\) gives a Mersenne prime. The replay enumerates those through 8192, starting with 7. It bounds all upward paths by recursion through that cutoff. A parent has the form \(2jq-1\). Before the cutoff it must be prime, its odd successor factors must all be \(1\bmod3\), and \(q^2\) cannot divide its successor. Above the cutoff the telescoping bound applies. For all larger Mersenne terminals the sum of the excesses of their path factors over one is bounded by
\(\sum_{k\ge14}1/(2^{k-1}-1)\le 2/8191\). The corresponding product is at most \(1/(1-2/8191)\).

For charged terminals, even granting every pair of positive \(b\) and positive odd \(k\), the sum of excesses is at most

$$
 \sum_{b\ge1}\sum_{k\ \mathrm{odd}\ge1}\frac{2}{2^k z^b-2}
 \le \frac{z}{z-1}\sum_{b\ge1}z^{-b}\sum_{k\ \mathrm{odd}\ge1}2^{1-k}
 =\frac{4z}{3(z-1)^2}.
$$

For \(z\ge31\) the sum is below one and the charged product is bounded by its geometric majorant \(1/(1-4z/[3(z-1)^2])\). This weakens all restrictions from the receiving capacity at \(z\) and gives an upper bound uniform in \(e\). The repeated abundance is bounded by \(1+z^{-3}\). Both bounds decrease with \(z\).

## Exact comparisons

The required odd abundance is at least \(512/257\). The [replay](../../experiments/h2_simple_three_forest_bound.py) verifies the following strict comparisons, retaining the factors \(4/3\) for 3 and \(1+1/r\) when the exceptional simple prime exists.

- For odd \(a\) there is no \(r\). For \(v_2(a)\ge2\) one has \(r\equiv1\bmod8\) by its order at 2, so the exceptional factor is at most \(18/17\). Both ceilings are below \(512/257\) for \(z\ge31\).
- For \(v_2(a)=1\) the initial factor is \(F_1=5\), and the combined abundance of 3 and 5 is \(8/5\). If 7 has no simple supplier, its path contributes at most \(8/7\), including the possibility that 7 is absent. The resulting ceiling is below \(512/257\) for \(z\ge61\).
- If 13 does not supply 7, a possible simple parent of 7 is at least 181. The replay checks every smaller candidate. Then the path contributes at most \((8/7)(182/180)\), and the ceiling is below \(512/257\) for \(z\ge103\).

## Odd repeated exponents below 1269

For \(z\ge103\), the forced simple primes \(3,5,7,13\) contribute \(128/65\). Any additional simple prime at most 63 would already bring the odd abundance above two. This rules out \(z=487\) and \(991\) for odd \(e\), because \(487+1\) supplies 61 and \(991+1\) supplies 31. The earlier duplicate-7 test rules out \(223,433,853\). After these tests, the only bases above 61 on the odd-exponent list are \(103,127,823\).

For the remaining comparisons the replay sharpens the charged-tail estimate. It checks primality of each \(2^k z^b-1\le8192\) exactly. For each fixed \(b\) that has a candidate below the cutoff it uses the geometric bound only over the remaining odd \(k\). For all greater \(b\) it sums over every odd \(k\).

- At \(z=61\), the odd repeated row supplies 31, so the simple path at 31 ends there. If 13 supplies 7, simple 31 would violate the four-prime abundance bound. The alternative path bound at 7 applies.
- At \(z=103\), the odd repeated row supplies 13. The simple path from 7 stops at 13, and simple 31 is excluded by the four-prime abundance bound.
- At \(z=127\), simple 127 is absent because the base is repeated, and simple 31 is excluded by the same abundance bound.
- At \(z=823\), the odd repeated row supplies simple 103, which supplies 13. The simple path from 7 stops at 103. Simple 31 is excluded; simple 127 would raise the odd abundance of \(3,5,7,13,103,127\) above two.

For all four bases the calculated ceilings are strictly below \(2048/1025\), the minimum odd abundance for \(a\ge10\). Combined with the [odd-exponent screening lemma](erdos1052-h2-repeated-exponent-phases-2026-12-10.md), **\(a\ge10\) and odd \(e\ge3\), with \(z<1269\), leave only \(z=3,5,7,13,31\)**.

    python3 -B experiments/h2_simple_three_forest_bound.py

A general bound still needs the branch \(v_2(a)=1\) with the forced \(13\to7\) path and the smaller repeated bases.
