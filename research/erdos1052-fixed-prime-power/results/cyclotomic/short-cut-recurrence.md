# Near-minimal rational cuts cannot recur with short steps

Let an infinite ordinary supplier forest have finite fixed rational gain \(R>0\). Ordinary labels are distinct, each has at most one supplier, and the total repeated-prime charge is finite. A finite downward-closed cut \(F\) contains all charges once it contains their finitely many supplying vertices. Write \(S\(F\)\) for its total dyadic span, \(P\(F\)\) for its terminal product, and \(J\) for the total charge. Set
\[
 s\(F\)=S\(F\)+\log_2(q^J/R),\qquad
 \delta\(F\)=P\(F\)-2^{s\(F\)}>0,\qquad d\(F\)=\log_2\delta\(F\).
\]
Here \(\delta\(F\)\) lies in a fixed rational lattice. The normalizing identity \(R/\rho\(F\)=1+\delta\(F\)2^{-s\(F\)}\) follows from exact ordinary cancellation. For the dyadic targets \(R=q^J/2^D\), the defect is an integer for all large cuts.

For any strictly increasing exhaustion \(F_0\subsetneq F_1\subsetneq\cdots\) by finite cuts containing all charges, write \(s_n=s(F_n)\), \(d_n=d(F_n)\), and \(\Delta_n=s_{n+1}-s_n\).

- If the forest has infinitely many leaves, then \(\Delta_n+d_n>s_n\) for infinitely many \(n\).
- If \(d_n=o(s_n)\), then
  \[
   \limsup_n \frac{\Delta_n}{s_n}\ \ge\ \frac{\sqrt5-1}{2}.
  \]
  In particular a bounded-defect exhaustion cannot have eventual span ratios bounded above by a constant strictly below \((1+\sqrt5)/2\).

The conclusions are independent of terminal width and require no relation between any least marked leaf and the retained span. They are recurrence restrictions on a chosen exhausting sequence, and do not assert that very small defects occur.

## Insertion ledger for arbitrary positive defects

Fix \(F\subsetneq F'\) containing all charges. Put \(\Delta=s\(F'\)-s\(F\)>0\), \(\delta=\delta\(F\)\), \(\delta'=\delta\(F'\)\), \(s=s\(F\)\), and \(d=d\(F\)\). Insert the new vertices in any topological order, with children before suppliers. At step \(i\), let \(b_i\ge1\) be the local dyadic shift, \(B_i=b_1+\cdots+b_i\), and let \(Y_i\) be the product of the current terminals not consumed by the new vertex. At that step a terminal product \(X_i\) is replaced by \(2^{b_i}X_i-1\). This gives
\[
 P_i=2^{b_i}P_{i-1}-Y_i,
 \qquad \sum_i 2^{\Delta-B_i}Y_i=2^\Delta\delta-\delta'.
\]
In particular
\[
 Y_i<2^{B_i}\delta.
 \tag{1}
\]
Both the identity and the strict bound extend the [minimal-defect ledger](minimal-dyadic-cut-terminal-ledger.md). If \(Q\) is the product of the old terminals that remain terminal in \(F'\), every \(Y_i\) is divisible by \(Q\). Thus \(Q\mid(2^\Delta\delta-\delta')\), where the difference is a positive integer even when the defects are rational.

If a new leaf enters in the extension, it can be inserted first and then \(Y_1=P\(F\)>2^s\). Hence \(s<\Delta+d\). Each finite interval introduces finitely many leaves, proving the first recurrence claim.

Each new label \(v\) also satisfies \(v>2^s/\delta\) from \(R/\rho\(F\)=1+\delta2^{-s}>1+1/v\). Let \(\mathcal A\) be a nonempty antichain of new vertices. Insert their proper predecessors, then all the vertices of \(\mathcal A\) consecutively, choosing any \(a\in\mathcal A\) last. Such an order exists because those predecessors form a downward-closed set and the antichain has no dependencies within it. Immediately before adding \(a\), all the other vertices of \(\mathcal A\) and the old persistent terminals are in its spectator product. Thus (1) gives
\[
 Q\prod_{v\in\mathcal A\setminus\{a\}}v<2^\Delta\delta,
 \qquad
 \log_2 Q+(|\mathcal A|-1)(s-d)<\Delta+d.
 \tag{2}
\]
In the second comparison, strictness comes from (1) even for a singleton. In particular \(\Delta+2d\le s\) forces all new vertices to lie on a single upward path.

The [exact replay](check_short_cut_recurrence.py) uses a finite prime forest with rational nonintegral defects. It checks all 120 valid insertion orders and all 65 choices of an antichain and its last vertex, including a new leaf and an old terminal that persists throughout.

## From one-path steps to a single active ray

Suppose \(d_n=o(s_n)\) and \(\limsup\Delta_n/s_n<(\sqrt5-1)/2\). Choose fixed \(\theta\) strictly between that limsup and \((\sqrt5-1)/2\). Since \(\theta^2+\theta<1\), every sufficiently late step satisfies
\[
 \Delta_n+d_n\le\theta s_n,qquad
 \theta\Delta_n+d_n\le(1-\theta)s_n,qquad
 \Delta_n+2d_n\le s_n.
 \tag{3}
\]
The interval has no new leaves and is a single path. Every additional vertex then replaces at least one current terminal. Consequently the number of terminals is eventually constant, and after that time no merges occur. Each nonempty interval updates just one old terminal along a pure unary path. All other terminal primes remain unchanged in that interval.

Consider one such interval, and let \(Q\) be its unchanged terminal product. The first insertion has spectator product exactly \(Q\), so (1) gives \(\log_2Q<\Delta_n+d_n\). The second inequality in (3) implies
\[
 \log_2Q<(1-\theta)s_{n+1}.
\]
At the new cut, the updated prime \(p\) satisfies \(p=P(F_{n+1})/Q>2^{\theta s_{n+1}}\). A later interval cannot update another terminal while \(p\) has that size, because \(p\) would enter its spectator product, whereas that interval's first inequality in (3) bounds the spectator product by \(2^{\theta s_m}\). If the interval updates \(p\) instead, the same \(Q\) persists and \(s_m\) only increases, so \(P(F_m)/Q>2^{\theta s_m}\) continues to hold at every later cut. Induction shows that only the one ray is updated from then on.

Therefore all but a single eventual pure unary ray form a finite set. Its gain is rational, and dividing \(R\) by that finite gain makes the pure ray gain rational as well. To see the contradiction directly, index that ray by primes \(p_j\), write \(b_j\ge1\) for the shift from \(p_{j-1}\) to \(p_j\), and set \(T_j=\sum_{i=1}^j b_i\). Exact telescoping gives \(p_j/2^{T_j}\downarrow\lambda>0\), and the ray gain through \(p_j\) is \(2^{T_j}(p_0+1)/p_j\). Hence \(\lambda\) is rational. The local recurrence gives
\[
 0<p_j-2^{T_j}\lambda=\sum_{i>j}2^{T_j-T_i}<1.
\]
The bound would be an equality only if every future shift were a unit. Such a tail would have labels \(1+2^k(p_j-1)\) and would reach a larger multiple of \(p_j\) at \(k=\operatorname{ord}_{p_j}(2)\). Thus \(p_j=\lceil 2^{T_j}\lambda\rceil\). For a dyadic \(\lambda\) this already gives a contradiction for \(T_j\) large. Otherwise absorb the fixed dyadic denominator of \(\lambda\) into the index. The [exact rounded quotient orbit](exact-seed-denominator-walk.md#extension-to-any-fixed-positive-rational-coefficient) gives periodically recurring larger odd composite quotients. The actual pure steps cannot skip any odd quotient in this orbit, so an infinite prime tail is impossible.
