# Binary charge 34 needs at least eight charged core vertices

Suppose \(q=5\), \(v_2(e)=2\), and the binary charge is 34 in the [high binary-height split](q5-two-packet-cut.md). The positive core forest must have at least eight vertices whose shifts supply a positive charge to 5. This holds for arbitrary ordinary branching. The argument keeps the lane with eight or more charged vertices open.

## Restriction below the first unseen charged label

The [disjoint core packing](q5-w34-core-packing.md) forces 79 and 199 in the core, with local charges one and two. It rejects every core cut through \(Y=2^{20}\) with at most two charged labels. When exactly three are allowed, it leaves eleven relaxed cuts. Every local charge through \(Y\) is at most eight, because a label with charge nine has size at least \(2\cdot5^9-1>Y\).

Suppose the full core has at most seven charged vertices and the cut contains \(k\ge3\) of them. The cut is downward-closed. Its paid exponent, including the binary charge, is at most \(37+8(k-2)\). There are at most four unpaid charges. The [descendant-first bound](core-descendant-charge-spacing.md) has zero additive term for fewer than five charges, so the final exponent is at most
\[
 2^{7-k}(37+8(k-2)).
\]
For \(4\le k\le7\) this is at most 424, whereas the [new inherited checks](q5-s2-extra-core-orders.md) give \(e=556\) or \(e\ge764\) because \(e=4<34\). Thus \(k=3\). If fewer than four charges remained, the same bound would give \(e\le8\cdot45=360\). Exactly four charges therefore remain and \(e\le16\cdot45=720\), forcing \(e=556\).

The first omitted charged vertex in increasing label order is descendant-minimal among the charged vertices omitted at \(Y\). If its charge is at most 24, some descendant-minimal omitted charge is at most 24. Process that charge first in the same bound and then process the other three. This gives \(e\le8(45+24)=552\), a contradiction. Consequently every omitted charged label is at least \(P_0=2\cdot5^{25}-1\).

## Neutral continuation of the eleven cuts

For each cut let \(J\) be its already paid core charge, \(A=34+J\), let \(r\) be its unspent dyadic span, and let \(P\) be the product of its open labels and the fixed terminal 313. The exact target gain of all omitted labels is
\[
 U=\frac{2^{r+1}P}{5^A(1+5^{-556})}.
\]
Four charged vertices are omitted and each uses one or more units of span. Their total charge has parity \(A\). For a positive ordinary label, the local span and charge sum to an odd integer, by reducing the shift modulo 3. If \(A\) is odd, at least one of the four charged vertices has even span and uses two or more units. The remaining neutral vertices can therefore use at most \(r-4-(A\bmod2)\) span. All inserted neutral shifts have odd span.

Use a new cutoff \(Z=2^{26}<P_0\). For the partial search state, every possible next vertex has gain \(1+1/p<U\), so \(p>1/(U-1)\). Enumerate neutral vertices below \(Z\) by choosing their children among the open labels and their odd span within the remaining budget. Insert them in increasing order and divide \(U\) by their gains. Stop once the omitted reciprocal sum, which has to be at least \(1-1/U\), is larger than its upper bound. One bound charges every remaining neutral vertex at the chosen unseen cutoff and adds \(4/P_0\) for the charged labels. For the other bound, cover the omitted vertices by upward paths from the open roots and from new leaves. A first parent of an open label \(p\) is \(mp-1\) with \(m\equiv2\pmod6\). The replay skips certified composites and charged candidates below \(P_0\) when bounding its minimum. The reciprocal sum along the rest of the path is bounded by doubling of labels minus one. For new neutral leaves, sieve \(2^b-1\) for the first ten odd \(b\) beyond the cutoff, then sum the geometric bound. Potential new charged leaves contribute at most
\[
 \sum_{j\ge25}\sum_{b\ge1}\frac{2}{2^b5^j-2}
 \le 4\sum_{j\ge25}\sum_{b\ge1}2^{-b}5^{-j}=5^{-24}.
\]
The sum bounds allow possible upward paths to overlap and allow pseudoprime labels when a necessary-primality test does not reject them. Both relaxations enlarge the candidate set. The eleven cuts are rejected in 24 states, including the check for any continuation lying entirely above \(Z\).

Run `python3 results/cyclotomic/check_q5_w34_charge_count.py` from the repository root. [Source](check_q5_w34_charge_count.py) · [Output](q5-w34-charge-count.out)
