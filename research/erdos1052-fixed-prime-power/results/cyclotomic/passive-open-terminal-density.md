# Removing near-dyadic open terminals from a rational gain cut

Fix a repeated odd prime power \(q^e\). Take a numerical downward-closed cut \(F\), retaining every ordinary prime at most \(Y\), in either an infinite ordinary supplier forest of fixed rational gain or a finite packet with seed product \((2^E+1)/M_0\), gain less than 2, and \(M_0\) bounded. Ordinary suppliers are unique. Select any nonempty collection of terminal vertices of \(F\), and remove their entire descendant subtrees from \(F\). Write \(\mathcal P\) for the union of those subtrees, \(F'=F\setminus\mathcal P\) for the retained cut, and \(S'\) for its total dyadic span. Terminals here are roots of the numerical cut. They can still have suppliers outside it and may later merge. There is no bound on the number, sizes, or shapes of the marked subtrees.

Let \(2^K\) be the smallest leaf label among the removed subtrees, taking integer parts in logarithmic estimates. Put \(x=\log_2Y\) in the infinite case, and \(x=\min(\log_2Y,E)\) in the finite case. Then
\[
 S'\ \ge\ \min\{K,x-\log_2(1+x)\}-O(1). \tag{1}
\]
For a sequence where \(K\to\infty\), the constants depend only on the fixed core and the total rational gain or finite packet normalization. In particular at ordinary cutoffs with \(x\ge K-O(1)\), the complement of the marked subtrees still pays at least \(K-O(\log K)\) dyadic bits, even when the marked terminals are arbitrarily numerous.

## The direct mass bound

The marked subtrees are disjoint, and the leaves among them with positive \(q\)-charge number at most \(e\). The other leaves are Mersenne primes of distinct prime exponents. The [path cover](limit-abundance.txt) gives
\[
 0\le \log\rho(\mathcal P)\le O_e(2^{-K})
\]
with a constant independent of their total span or number. In detail the reciprocal sum on the path upward from a leaf \(p\) is at most \(2/(p-1)\). For charged leaves sum over at most \(e\) such paths, and for the distinct neutral exponents use a geometric sum starting at \(K\). The missing vertices above the original numerical cut have log-gain \(O_e((1+x)2^{-x})\).

Use \(\Gamma\) for the total rational gain in the infinite case. In the finite case take the exact rational normalization
\[
 \Gamma=2^{B_{\rm full}-E}q^{J_{\rm full}} M_0,\qquad
 \rho_{\rm full}=\Gamma/(1+2^{-E}).
\]
Here \(B_{\rm full}-E\) is bounded by the fixed parameters, by cancellation and the bound on full gain. Thus \(\Gamma\) ranges over a fixed finite set of rational numbers. The extra normalization error \(2^{-E}\) is included in the tail bound with the stated \(x\).

Since \(F'\) is downward closed, \(\rho(F')=2^{S'}q^{J'}/P'\), with \(P'\) the product of its terminal labels. Removing a collection of entire terminal subtrees cannot break closure. In particular the positive comparison \(\Gamma/\rho(F')-1\) is bounded below by \(c2^{-S'}\): if \(\Gamma=A/D\) in lowest terms, it has integer numerator over \(Dq^{J'}2^{S'}\), with \(J'\le e\). On the other hand
\[
 \frac{\Gamma}{\rho(F')}=\rho(\mathcal P)\frac{\Gamma}{\rho(F)}
       =1+O_e(2^{-K}+(1+x)2^{-x}).
\]
This proves (1).

A relative near-dyadic deficit suffices on its own. If the root \(p_v\) of each marked subtree has total span \(B_v\), charge \(J_v\), and
\[
 (2^{B_v}q^{J_v}-p_v)/p_v\le 2^{-K},
\]
then its smallest leaf is at least \(2^K\), since the ratio on the left equals the subtree's gain minus one and therefore dominates the gain increment of every leaf. In particular (1) applies to any cohort of open terminals with such normalized deficits. For \(r\) distinct Mersenne terminals with exponents \(k_1,\ldots,k_r\), this gives \(B_F\ge\sum_i k_i+\min_i k_i-O(\log \min_i k_i)\) when \(x\ge\min_i k_i-O(1)\), with no clustering or width hypothesis.

There is a cumulative form. For every terminal \(v\) of \(F\), write \(k_v\) for the base-2 logarithm of its least leaf. In an infinite numerical cut let \(x=\log_2Y\). Applying (1) to all terminals with \(k_v\ge K\) gives
\[
 \sum_{v:k_v<K}B_v\ge\min\{K,x-\log_2(1+x)\}-O(1)
 \quad(1\le K\le x).
\]
If that marked collection is empty, the bound is just the original rational tail bound on \(B_F\). Integrating in \(K\) yields
\[
 \sum_{v\text{ terminal}} B_v(x-k_v)\ge x^2/2-O(x\log(x+1)).
\]
Thus near-dyadic high-leaf subtrees cannot account for all span of a cut with logarithmic-size budget, regardless of how its mass is split among open roots.

## A density of internal vertices in the removed group

Let \(h=\min_{v\in\mathcal P}B_v\), using full descendant spans. Then \(h\) is the smallest marked leaf span and \(K-O_{q,e}(1)\le h\le K+O(1)\). If for some fixed \(\eta>0\) along a sequence
\[
 S'\le(2-\eta)h,\qquad x-S'\ge\eta h,
\tag{3}
\]
the removed group contains \(\Omega_\eta(h/\log h)\) nonleaf vertices of span below \(2h\). This density uses no restriction on the widths of either cut or on the number of open roots in \(F'\).

For the proof use the polynomial
\[
 P_v(z)=\prod_{c\text{ child}}P_c(z)-q^{-J_v}z^{B_v}
\]
for each marked subtree vertex. Its normalized value at \(1/2\) is \(p_v/(2^{B_v}q^{J_v})\). The inverse series and the product \(H(z)\) of the inverse polynomials at the marked roots have nonnegative coefficients. Every nonconstant monomial uses one or more generators of degrees \(B_v\). By geometric expansion, the first-order contribution of \(v\) is \(q^{-J_v}z^{B_v}\). Below degree \(2h\), a nonconstant monomial uses exactly one generator. The coefficients in this range therefore consist precisely of the sum of these individual first-order terms, including leaves.

At \(z_0=2^{-4\log_2(h+1)/h}\), the sum of \(z_0^{B_v}\) over the marked vertices is \(O_{q,e}(h^{-2})\). For each \(j\) there are at most \(j+e\) vertices of span \(j\): cover by upward leaf paths along which spans strictly increase, with distinct Mersenne exponents and at most \(e\) other leaves. The same induction as in the [positive series bound](neutral-forest-series-density.md) gives \(H(z_0)\le2\). Thus the positive series tail above a degree \(U<2h\) is \(O(2^{-U+8\log_2(h+1)})\).

By the exact gain comparison, write
\[
 V=\Gamma/\rho(F') = H(1/2)+\varepsilon_0,\qquad
 0\le\varepsilon_0=O\bigl((1+x)2^{-x}\bigr).
\]
The number \(V\) is rational with denominator dividing \(2^{S'+O(1)}D_0\) for a fixed odd \(D_0\). Crucially, the denominator uses only the fixed rational normalization and the bounded charge, regardless of the labels of open roots. Let \(u_0\ge\max(h,S'+O(1))\) be integral, and subtract from \(V\) the terms \(q^{-J_v}2^{-B_v}\) for all marked nonleaves and charged leaves with \(B_v\le u_0\). The new rational number has denominator dividing \(2^{u_0+O(1)}D_1\) for a fixed odd \(D_1\), because all the removed odd denominators divide \(q^e\). This remains true if many terms are removed.

If there is no further marked nonleaf or charged leaf of span in \((u_0,U]\), for \(U<2h\) and \(U\le x\), the series through \(U\) of the rational residual is 1 plus the indicators of neutral leaf exponents. These exponents are distinct odd primes. The residual error beyond degree \(U\) is positive and \(O(2^{-U+O(\log h)})\): the external term is bounded by \(O((1+U)2^{-U})\) when \(x\ge U\), and the rest is the analytic series tail. Its positivity also follows from the infinitely many terms of the series for any nonempty marked forest. For every bit position \(j\le U-O(\log h)\), ordinary binary carry from the odd-exponent leaf terms after \(j\) is at most \((2/3)2^{-j}\), and the margin makes the residual error at most \((1/8)2^{-j}\). Therefore the actual digits through this position are exactly the indicated leaf bits.

If the residual rational is dyadic, after its denominator position the residual tail must vanish, contradicting positivity. Otherwise its digits after that position are periodic with period dividing \(\operatorname{ord}_{D_1}(2)\) and contain a recurring 1. A fixed prime not dividing this period gives a composite position among a fixed number of repetitions of that 1, contrary to its identification with a prime exponent. This is the [binary periodicity argument](leaf-only-window-periodicity.md), now with odd denominator fixed independently of future attachments. It forces a new exceptional generator in every interval of length \(C\log h\), for a fixed sufficiently large \(C\), started at or beyond \(\max(h,S'+O(1))\) and ending below \(2h\) and \(x\). Conditions (3) allow \(\Omega_\eta(h/\log h)\) disjoint intervals of this kind. Only \(e\) vertices counted this way can be charged leaves, proving the nonleaf density.

These internal vertices are inside open or closed terminal subtrees already present in the original numerical cut. Future attachments that join them do not incur boundary denominator penalties in the argument because they occur wholly beyond the numerical window. For example, a family as in (3) consisting of open high-leaf terminals with \(o(h/\log h)\) internal vertices of span below \(2h\) is impossible regardless of the total number of terminals or fresh leaf count.

## Removing passive mass from a finite–limit disagreement

Let \(S_a\) be a finite fixed-core witness and \(T\) its stabilized limit with exact ordinary gain ratio \(\rho(T)/\rho(S_a)=1+2^{-a}\). At the same numerical cutoff \(Y\), remove from both cuts all terminal subtrees whose least leaf label is at least \(2^K\), except for any subtrees intentionally retained to carry a charge marker. These discarded contributions on the two sides each have log-gain \(O_e(2^{-K})\).

If a fixed ordinary marker \(s\) is common to the two cuts and has a supplier in just one cut, that marker survives the stripping whenever \(s<2^K\). Indeed any cut terminal whose subtree contains the marked prime or its supplier also contains a leaf of label at most \(s\). Thus neither the marker nor its differing supplier can be removed. In the pure Fermat branch with \(q\ne3\), use the isolated ordinary 3 from the limit, after its finite supplier enters the numerical cut. For \(q=3\), take the numerical cutoff through all charged vertices on both sides and retain all terminal subtrees with a charged descendant. Then the exact lost-charge valuation remains a marker.

The [marked boundary cancellation](marked-disagreement-boundary.md) now applies to the two retained cuts. If their low gain ratio is \(U=2^bN/D\) with \(N,D\) reduced odd parts, let \(H_b=D\) for \(b\ge0\), and \(H_b=N\) otherwise. The marked valuation makes \(U\ne1\), so \(|\log U|\ge1/(2H_b)\). Yet the finite–limit gain difference and the two deleted tails give
\[
 |\log U|\le O_e\bigl(2^{-a}+2^{-K}+(1+\log_2 Y)/Y\bigr).
\]
Consequently the disagreement boundary consisting only of retained low-leaf or charged subtrees must satisfy
\[
 \log_2 H_b\ge
 \min\{a,K,\log_2Y-\log_2(1+\log_2Y)\}-O(1).
\]
The interior labels of mismatches need not be counted in \(H_b\). Arbitrarily many escaping high-leaf terminal subtrees cannot hide a deficient marked disagreement boundary on this scale.

## The marked denominator forces a second early chain

A stronger conditional obstruction retains the location of the marked prime. Assume \(q\ne3\) and the isolated ordinary 3 in the pure Fermat limit \(T\), with its finite supplier included in the cut of \(S_a\). Remove from both numerical cuts the terminal subtrees whose minimum leaf label is at least \(2^K\), as above. Write the low-cut gain ratio as \(U=2^bN/D\), in reduced odd parts. Assume the odd denominator \(D\) divides a fixed odd integer \(D_0\) with \(v_3(D_0)=1\) and
\[
 3\nmid\operatorname{ord}_{D_0q^e}(2).
\]
In particular this is a restriction on the retained disagreement boundary, not on the number, heights, or widths of removed subtrees. Let \(h\) be the smallest vertex span in the combined two removed groups, \(x=\log_2Y\), and assume the two removed groups are not both empty. Then for a fixed sufficiently large \(C\), every interval of length \(C\log h\) after \(\max(h,-b)\) and below \(\min(2h,x,a)\) contains vertices of two distinct marked leaf-to-root chains, or a charged vertex at which the chain's accumulated charge changes. The constant may depend on the fixed odd denominator and core. If \(\min(2h,x,a)-\max(h,-b)\gg h\), this forces the stated alternatives in \(\Omega(h/\log h)\) disjoint intervals.

To prove this, let \(H_T(z),H_S(z)\) be the inverse forest polynomials of the two removed groups, as formal series. Exact gain comparison gives
\[
 U=\frac{H_S(1/2)}{H_T(1/2)}
      +O_e\bigl(2^{-a}+(1+x)2^{-x}\bigr).
\]
For \(z_0=2^{-4\log_2(h+1)/h}\), the sum of absolute coefficients of \(H_S(z)/H_T(z)\) weighted by \(z_0\) is bounded by an absolute constant for large \(h\). Indeed \(H_S\) has the previous positive majorant, while the coefficient norm of the polynomial \(P_v(z)\) at \(z_0\) is at most \(\prod_{w\text{ below }v}(1+z_0^{B_w})\), by its defining recursion. Summing \(z_0^{B_w}\) over the two forests gives \(O(h^{-2})\). Below degree \(2h\), the nonconstant terms of the ratio are first-order contributions \(+q^{-J_v}z^{B_v}\) on the finite witness side and \(-q^{-J_v}z^{B_v}\) on the limit side.

Suppose an interval \((u_0,u_1]\) as in the claim carries only one marked chain, with constant accumulated charge \(J_*\) there. Below \(2h\) every marked vertex has at most one ordinary child (two such children would already cost \(2h\) in span). Thus the chain is unary, and transitions within the interval are neutral when the accumulated charge is constant. Subtract the first-order contributions of all marked vertices of span at most \(u_0\) and subtract the constant 1 from \(U\). Multiply by \(\pm q^{J_*}\), choosing the sign of the chain, and add 1. The resulting exact rational number \(V\) has denominator dividing \(2^{u_0}D_0q^e\). Its exact 3-valuation is \(-1\), since that is the valuation of \(U\) and the subtracted terms have denominators supported on \(2,q\). Its binary digits after \(u_0\) are therefore periodic, with minimal period \(P\) dividing \(\operatorname{ord}_{D_0q^e}(2)\) and containing both bits. Through position \(u_1\) its only proposed nonconstant bits are the indicators of that unary chain, with a signed real error \(O(2^{-u_1+O(\log h)})\) from higher coefficients and the two external gains. If the interval has no vertex, the same statement applies with no indicated bits.

The signed error cannot disrupt an entire periodic prefix. Take \(J\le u_1-O(\log h)\) so the error is less than \(2^{-J}/4\). The indicated bits after \(J\) and through \(u_1\) have weight less than \(2^{-J}\). Thus the integer \(\lfloor2^JV\rfloor\) differs from the indicated prefix integer by at most 1. A carry or borrow of 1 only flips a trailing run of equal bits and the preceding bit. The actual periodic tail of \(V\) contains both bits, so those final runs have length at most \(P-1\) once \(J\ge u_0+P\). The indicated digits and rational digits therefore agree through \(J-P\).

When \(u_1-u_0\) exceeds a suitable \(O(\log h)\) margin, the identified interval contains one whole recurring bit block from one marked position to the same phase \(P\) positions later. The coefficient \(C\) in the corresponding affine action \(p\mapsto2^Pp-C\) on the actual unary chain is \((2^P-1)\) times the purely periodic fraction at that phase. Its reduced denominator has 3-valuation exactly 1: a dyadic prefix and a cyclic rotation never change the odd reduced denominator of a repeating binary fraction. In particular \(P\) is even, and \(3\nmid P\) gives \(v_3(2^P-1)=1\). Thus \(C\) is a 3-unit. But every label in the marked chain is \(1\bmod3\): in the limit 3 is isolated, while in the finite witness its unique supplier is retained outside the marked subtrees. Hence the block cannot act on two actual endpoints. This proves the claimed obstruction. Only \(e\) marked charge changes per side can occur, so almost all the disjoint windows require at least two distinct leaf-born chains.
