# A descendant-first bound on charges in the core packet

Fix an odd repeated prime \(q\) and a binary charge \(w\ge1\). Suppose the ordinary core packet \(C\) has gain
\[
 \rho(C)=\frac{2^{D+1}}{q^w(1+q^{-e})},
 \qquad D=\lfloor\log_2(q^w)\rfloor,
\]
dyadic span at most \(D\), and total charge \(e-w\). These identities hold in the [core normalization](high-height-gain-allocation.md#exact-binary-and-core-gain), using effective binary charge when the repeated prime occurs in the binary seed.

Let \(H\) be any nonempty set of charged core vertices. Remove \(H\) and all their upward ancestors, and call the remaining downward-closed forest \(F\). Let \(J_F\) be its charge, and write \(M\) for the vertices of \(H\) with no strict descendant in \(H\). Put \(j=\min_{p\in M}v_q(p+1)\). Then
\[
 \boxed{j\le w+J_F+\lfloor\log_q |M|\rfloor.}
 \tag{1}
\]
In particular when fewer than \(q\) minimal charged vertices remain, some such charge is at most \(w+J_F\) with no additive term. The forest may fork arbitrarily, and the set of removed vertices may involve all core terminals.

## Proof

Write \(A=w+J_F\), and let \(P_F\) be the product of ordinary terminal labels of \(F\). Its exact cancellation formula shows that
\[
 \frac{2^{D+1}/q^w}{\rho(F)}-1
 =\frac{2^{D+1-B_F}P_F-q^A}{q^A}>0 ,
\]
where \(B_F\le D\). The first term of the numerator is a \(q\)-unit because every ordinary terminal label is different from \(q\). Thus the ratio exceeds one by at least \(q^{-A}\).

Every removed label belongs to an upward path starting at a member of \(M\). A path starting at \(p\) has gain at most \((p+1)/(p-1)\), from comparison with repeated doubling minus one. For a starting charge \(j_p\), its label satisfies \(p\ge2q^{j_p}-1\), so the path gain is at most \(1+1/(q^{j_p}-1)\). Define \(X=\sum_{p\in M}1/(q^{j_p}-1)\). The gain of the removed part is at most \(1/(1-X)\) when \(X<1\), by the product inequality. Consequently
\[
 q^{-A}\le \frac{1+q^{-e}}{1-X}-1,
 \qquad
 X\ge \frac{1-q^{A-e}}{q^A+1}.
\]
The lower bound on \(X\) is automatic if \(X\ge1\). Since \(e-A\) is the removed charge sum, \(e-A\ge j\). Also \(X\le|M|/(q^j-1)\). Combining gives
\[
 (q^j-1)(1-q^{-j})\le |M|(q^A+1)
\]
and hence
\[
 q^j\le |M|q^A+|M|+2-q^{-j}<(|M|+1)q^A.
\]
For the last inequality, each ordinary vertex pays at least one dyadic bit, so \(|M|\le D\). The elementary bound \(D+2\le q^w\le q^A\) then applies. If \(j\ge A\), the integer \(q^{j-A}\) is at most \(|M|\); the case \(j<A\) already satisfies (1).

## Consequences for ordered and inherited charges

Start with \(H\) the set of all charged vertices, and at each step remove from \(H\) a member of \(M\) with least charge. The processed charges form a descendant-first order. At every step the charged vertices in \(F\) are exactly those already processed: a previously processed vertex could not have had any of the current members of \(H\) as descendants. If there are \(c\) charged vertices, and \(r\) of them remain at one step, (1) gives a new charge at most \(w\) plus the sum of processed charges plus \(\lfloor\log_q r\rfloor\). Iterating yields
\[
 e\le 2^c w+\sum_{r=1}^c 2^{r-1}\lfloor\log_q r\rfloor.
 \tag{2}
\]
If all charged vertices lie on a single path, or more generally every step has fewer than \(q\) minimal remaining vertices, the correction is absent and \(e\le2^c w\). Independently of shape \(c\le D\), so (2) is an explicit upper bound on the core exponent for each fixed binary charge \(w\), without a numerical core enumeration.

For \(q=5\) and \(v_2(e)=2\), the [inherited root certificates](q5-s2-core-terminal-roots.md) give \(e=4\) or \(e\ge92\). For any surviving \(w\le22\), the case \(e\ge92\) therefore needs at least three positively charged core vertices: with at most two charged vertices (2) gives \(e\le4w\le88\). More generally, a known disjoint family of inherited core terminals can be included in \(F\) at the start; (1) then pays their exact existing charge and their dyadic span reduces the available bound on \(|M|\). The result constrains the core exponent at fixed \(w\); it does not bound the binary height.

## Aggregate charge at a removed subtree

For \(q\ge5\), the bound (1) also holds when \(j\) is replaced by the least **full subtree charge** \(k\) at a member of \(M\). This charge includes paid descendants of the selected vertex, even when only that vertex and its ancestors are removed. Write \(n=|M|\) and \(\sigma=e-A\). The removed charge satisfies \(\sigma\ge n\), since the members of \(M\) have positive local charge. For a member \(p\) with subtree charge \(k_p\), the exact cancellation formula for its subtree of span \(B_p\) is \(p=2^{B_p}q^{k_p}/\rho_p\). Its gain \(\rho_p\) is smaller than two, being at most the core gain. If \(B_p\ge2\), this yields \(p>2q^{k_p}\). If \(B_p=1\), its subtree consists of the leaf \(p=2q^{k_p}-1\). Thus every upward path in the covering argument has gain at most \(1+1/(q^{k_p}-1)\). Use this cap in the same integer separation to get
\[
 \frac{n}{q^k-1}\ge\frac{1-q^{-n}}{q^A+1},\qquad
 q^{k-A}\le n+\frac{n}{q^n-1}+q^{-A}\left(1+\frac{n}{1-q^{-n}}\right).
\]
For \(n=1\), the last two summands total at most \(1/4+(1+5/4)/5=7/10\). For \(n\ge2\), \(n/(q^n-1)\le2/(q^2-1)\le1/12\) by monotonicity in \(n\), and the last summand is bounded by \((D+1)/(q^w(1-5^{-2}))\le5/8\). Here \(\lfloor\log_2 x\rfloor+1\le3x/5\) for \(x\ge5\), by checking \([5,8)\) and then each dyadic interval. As before, integrality whenever \(k\ge A\) proves \(k\le A+\lfloor\log_q n\rfloor\), and smaller \(k\) already satisfy the result. In a descendant-first enumeration this strengthens a local charge bound by subtracting the paid charge already below the chosen vertex.
