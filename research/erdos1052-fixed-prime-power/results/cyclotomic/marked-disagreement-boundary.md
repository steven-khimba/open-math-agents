# Marked-prime denominator bounds for finite–limit disagreement

Fix a repeated prime power \(q^e\). Let \(T\) be a stabilized ordinary prime forest with rational gain \(R\), and let \(S\) be the ordinary support of a finite witness of binary exponent \(a\), so that
\[
 \rho(T)/\rho(S)=1+2^{-a},\qquad \rho(U)=\prod_{p\in U}(1+1/p).
\]
The case at issue is \(T\) obtained from the same fixed core, by the [uniform gain limit](limit-abundance.txt). The result applies to arbitrarily many roots, terminal primes, and mismatch vertices. It keeps only the labels at the boundary of the disagreement.

At a finite numerical cutoff \(Z\), write \(F=T\cap[1,Z]\), \(G=S\cap[1,Z]\), \(X=F\setminus G\), and \(Y=G\setminus F\). The same cancellation identities below hold for any two finite downward-closed cuts \(F,G\) in the two forests.

## Exact boundary ratio and the marked prime

For \(X\), let \(P_X\) be the product of its vertices with no ordinary supplier in \(X\). Let \(C_X\) be the product of ordinary children of \(X\) that lie in \(F\cap G\). Define \(P_Y,C_Y\) in the other forest. Each child occurs at most once in each boundary product. Cancelling ordinary shifts within \(X\) and within \(Y\) gives
\[
 U_Z:=\frac{\rho(F)}{\rho(G)}
 =2^{b_X-b_Y}q^{j_X-j_Y}\frac{C_XP_Y}{C_YP_X}.
\]
Here \(b_X,j_X\) are the total 2-valuation and \(q\)-charge at vertices of \(X\), and likewise in \(Y\). Common-child factors shared by both boundary products cancel. This leaves an exact ratio \(U_Z=2^bN/D\) with \(N,D\) coprime odd integers, after incorporating and reducing the signed \(q\)-power. No product of interior mismatch labels is needed.

Now let \(s\ne q\) be a common ordinary prime. If its supplier occurs in \(Y\) but not in \(X\) or the common cut, then \(s\) occurs exactly once in \(C_Y\) and nowhere in \(C_XP_YP_X\). Thus \(v_s(U_Z)=-1\), no matter what other mismatch vertices are present. If its supplier occurs on the \(X\) side only, the valuation is \(+1\). In the pure Fermat branch with \(q\ne3\), take \(s=3\): 3 is isolated in \(T\), while its unique finite supplier escapes and gives the valuation \(-1\) at all synchronized cuts including that supplier. This uses the [ordinary 3 escape argument](fermat-finite-limit-disagreement.md) at binary heights avoiding \(q\) in the seed. For \(q=3\), after all charged vertices of both forests enter the cuts, the exact marker is
\[
 v_3(U_Z)=J(T)-e\le-1.
\]
Thus in either case the low gain ratio is different from 1 beyond the appropriate cut.

## A directional mismatch law

Put \(H=D\) when \(b\ge0\), and \(H=N\) when \(b<0\). This is the denominator of either \(U_Z\) or its reciprocal, chosen to have no factor 2. If \(U_Z\ne1\), then
\[
 |\log U_Z|\ge\frac1{2H}.
\]
For a ratio between \(1/2\) and \(2\) this follows by integer spacing in the selected odd denominator and the mean value theorem; outside that interval the logarithmic gap is already larger. Thus \(H\) is bounded by the larger of the two raw odd boundary products, including at most a factor \(q^e\) for the charge difference.

Write \(\gamma=\log(1+2^{-a})\). The difference of the two remaining log gains beyond \(Z\) is exactly \(\gamma-\log U_Z\). For any ordinary forest with the stated charge bound, the log-gain of vertices at least \(x\) is \(O_e((1+\log x)/x)\), by [the same uniform path cover](limit-abundance.txt). Consequently:

- If \(U_Z<1\), there is a \(T\)-only prime beyond the cutoff, and the least such prime is at most \(C_eH\log(2H)\).
- If \(U_Z>1\) and \(H\le2^{a-2}\), there is an \(S\)-only prime beyond the cutoff, and the least such prime is at most \(C_eH\log(2H)\).

Indeed in the first case the \(T\)-side remaining discrepancy must have log-gain at least \(1/(2H)\). In the second the \(S\)-side remaining discrepancy has log-gain at least \(1/(2H)-2^{-a}\ge1/(4H)\). Applying the uniform bound at the least needed prime and inverting \((1+\log x)/x\) gives the claimed bounds. At synchronized numerical cuts the tail really consists only of exclusive labels, because common labels above the cutoff cancel. At asymmetric cuts it instead controls the as-yet unsettled difference of the two tails.

The bound improves to \(C_e(1+K)H\) for a direction with only \(K\) frontier starts, defined as follows. In that direction take the terminal mismatch vertices at the cutoff and all mismatch vertices higher than the cutoff with at least one common child. Count at most \(K\) of these in total. Every future mismatch vertex lies on an upward path from the first successor of an old terminal, a high vertex with a common child, or a new ordinary leaf. This follows by following decreasing mismatch children until reaching the cutoff, a true leaf, or a vertex whose ordinary children include a common one. There is only one possible upward supplier from each start. All starting labels of the high paths are at least the least remaining mismatch prime in that direction. Their union has log-gain bounded by \(O_e((1+K)/x)\): use at most \(K\) existing paths, at most \(e\) charged leaf paths, and distinct Mersenne exponents in the neutral leaf tail. This gives the linear correction scale. The statement places no bound on how many interior vertices lie along those paths.

## Counting discrepancies with a bounded live boundary

Consider a sequence \(a\to\infty\), and fix \(0<\theta<1\). Suppose the first marked discrepancy to which the preceding valuation argument applies has size at most \(2^{a^\theta}\). After that discrepancy, assume that at each synchronized mismatch cutoff up to \(2^{a/(2K)}\), each raw odd boundary product before the fixed \(q\)-charge correction uses at most \(K\) prime labels, for a fixed positive integer \(K\). The count concerns labels in \(C_XP_Y\) and \(C_YP_X\) after cancelling common-child occurrences. There is no bound on the number of interior disagreement vertices.

Then there are the following lower bounds on the number of subsequent disagreement vertices before \(2^{a/(2K)}\):
\[
 \begin{cases}
  \Omega_{q,e}(a/\log a), & K=1,\\[2mm]
  ((1-\theta)/\log K-o(1))\log a,&K\ge2.
 \end{cases}
\]
To see this, list disagreement primes in increasing order and write \(u_i=\log_2 x_i\) for those at or after the marker. At the cutoff \(x_i\), the boundary hypothesis gives \(H\le q^e x_i^K\le2^{a-2}\) for large \(a\) below the stated terminal scale. The marker keeps the ratio nontrivial. The directional law bounds the next actual discrepancy, even if several additional discrepancies occur before the specified corrective direction. Thus
\[
 u_{i+1}\le K u_i+\log_2(1+u_i)+O_{q,e,K}(1).
\]
If \(K=1\), each increment up to the terminal scale is \(O(\log a)\). If \(K\ge2\), the first discrepancy tends to infinity by stabilization, so the multiplicative increment is at most \(K+o(1)\), uniformly up to the last step. Reaching the first discrepancy at or above \(2^{a/(2K)}\) therefore takes the asserted number of steps from \(u_0\le a^\theta\). With a uniformly bounded frontier-start count in both directions, the linear correction-scale bound instead gives \(\Omega(a)\) steps when \(K=1\).

This is a width or density restriction on the finite-to-limit difference. It does not impose a universal bound on the live boundary products or resolve the case of a rapidly growing boundary.

## When a width-one cut isolates one active spine

In the pure Fermat \(q\ne3\) situation, after the finite binary supplier \(r_t\) of ordinary 3 enters the synchronized cutoff, the numerator-side raw odd product already contains \(r_t\) as a terminal label of \(Y\), and the denominator-side product already contains 3. If both raw products have width 1 at that cutoff, then \(X\) is empty: a nonempty finite \(X\) would contribute a terminal label in addition to the marked 3. There is therefore a \(T\)-only discrepancy at a subsequent cutoff, and the directional law places its first label at \(O_{q,e}(r_t\log r_t)\). That discrepancy breaks width 1.

In fact the denominator-side width is at least 3 at arbitrarily large cutoffs in this marked case. Otherwise, 3 uses one slot and the finite \(X\) mismatch prefix \(T\setminus S\) has at most one terminal at every sufficiently large cutoff. When a new \(X\)-label enters this prefix, it must be the supplier of the previous terminal: starting a second unmatched branch would immediately give two terminals. Common-child attachments then cease after finitely many steps because the common support lies in the finite set \(S\). The charges likewise cease. Thus \(T\) would be a fixed finite set followed by one pure infinite prime ray. Dividing the rational abundance of \(T\) by that finite gain contradicts [irrationality of a pure prime ray](limit-abundance.txt). The same argument without the marked denominator slot gives arbitrarily large cutoffs with at least two terminal mismatch vertices on the limit side.

There is also a local obstruction that does not assume the eventual shape of the limit. Let \(F\) be any finite downward-closed cut of an infinite rational-gain forest \(T\), containing all charged vertices, with exactly one open terminal \(p\). Here open means its ordinary supplier belongs to \(T\setminus F\). The full subtrees of the other terminals are complete finite components of \(T\). Let \(C\) be their union and \(P_C\) their terminal product. Put
\[
  \lambda = q^{J_p}\frac{\rho(C)}{R}
          = \frac{A2^{-r}}{M},
\]
where \(J_p\) is the charge in the subtree of \(p\) and \(A,M\) are coprime odd integers. If \(R=N_0/D_0\) is in lowest terms, then
\(M\mid (N_0)_{\rm odd}P_C\); in the fixed-core limit this divides \(q^eP_C\). When the cut is sufficiently large, there is an ordinary leaf outside \(F\) of size at most
\[
 128M\,2^{M(2\max(A,M)+1)}p. \tag{2}
\]
In particular the leaf bound depends only on the closed terminal denominator, the prescribed rational gain, and the active terminal label. Future components may be arbitrarily numerous and need not merge with the selected spine.

For (2), follow the open terminal upwards whenever it has a supplier, always absorbing complete side subtrees. Until a new leaf enters, the only possible omitted factors are the future spine gains and gains covered by paths from ordinary leaves outside the original cut. The latter bound is \(8/L\) in log gain if \(L\) is the least such leaf. There is no charge outside the cut. The pure-doubling comparison bounds the future spine gain by \(p/(p-1)\) at each active endpoint. Thus the same positive integer defect and upper bound (2) of the [real-limit fresh-leaf argument](one-ended-fresh-leaf-barrier.md) apply with this \(\lambda\). If the old spine ends while \(L\) is beyond the proposed threshold, no spine factors are left, giving the sharper bound \(\delta\le8M p/L<1\), impossible since the gain deficit of a finite cut is positive. Otherwise the [overshoot comparison](one-ended-fresh-leaf-barrier.md#a-deadline-for-finitely-many-pending-side-subtrees) follows the exact synthetic odd-quotient orbit until its forbidden position. The forbidden span is at most \(M(2\max(A,M)+1)\) by the [synthetic quotient period](exact-seed-denominator-walk.md#extension-to-any-fixed-positive-rational-coefficient) and the first-odd-quotient bound in the deadline argument. Assuming a leaf beyond the right side of (2) leaves enough freshness at every predicted step, a contradiction.

When the marked ordinary 3 is isolated and belongs to \(C\), it occurs exactly once in the denominator \(M\) for the fixed-core target with \(q\ne3\). If \(G=\operatorname{ord}_{M}(2)\) is prime to 3, then \(v_3(2^G-1)=1\), so the exact ceiling block of span \(G\) acts as a nonzero translation modulo 3. Outside the isolated 3 every label of \(T\) is \(1\bmod3\). Not even one complete such block can occur. In this case (2) improves to \(L\le128M\,2^G p\). This exhibits the contribution of the characteristic gain of the marked prime in the exact quotient denominator.

## The marked denominator must occur in a rational infinite component

Suppose the stabilized limit has finitely many components and that each infinite component has rational gain. The components can have arbitrary branching and infinitely many leaves. Factor the rational total gain into these component gains and the finitely many finite gains.

For \(q\ne3\) in the pure Fermat limit, the isolated 3 has gain \(4/3\), of 3-valuation \(-1\). Every other finite component has 3-adically unit gain, by closure and the absence of an ordinary supplier of 3. The full fixed-core target has valuation zero at 3: otherwise \(3\mid q^e+1\) would already supply the ordinary 3 on the fixed core side, colliding with its binary supplier. Therefore some infinite component has gain of positive 3-valuation. Since its normalized mantissa is \(q^{J_i}/\rho_i\), with \(\rho_i\) its gain and \(J_i\) its actual charge, its odd reduced denominator contains 3.

For \(q=3\), the total gain has 3-valuation \(e\), whereas the stabilized charge is at most \(e-1\). Each finite component has gain valuation exactly equal to its actual charge. Consequently at least one rational infinite component has gain valuation strictly greater than its actual charge, again putting 3 in the odd denominator of its normalized mantissa. This argument uses only finite products of rational gains; it makes no inference about the 3-adic valuation of an infinite product of finite component gains.
