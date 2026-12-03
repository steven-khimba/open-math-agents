# Dyadic depth cuts in an arbitrary Fermat forest

Fix an odd prime power core \(q^e\) and a pure Fermat packet \(F=2^E+1\), \(E=2^t\), \(t\ge2\). For each ordinary vertex \(v\) write \(b_v=v_2(v+1)\). Let \(B=\sum_v b_v\), and let \(B_v\) be the total dyadic span of its full ordinary descendant subtree. Write \(D_v\) for the sum of \(b\) along the path from the component root to \(v\), including both ends. Ordinary suppliers are unique, so all these paths are defined. A pair of vertices is incomparable when neither is an ancestor of the other, including vertices from different root components.

The exact packet gain is \(2^Bq^J/F<2\), with \(J\le e\). In particular \(B\le E+1\). For the core \(q=3\) some seed root spends positive charge since \(F\equiv2\pmod3\), so \(B\le E-1\).

## Aggregate depth moment

Form the increasing list \(d_0,\ldots,d_s\) from \(0,E\) and all distinct depths \(D_v\) strictly inside \((0,E)\). Let \(\ell_i=d_{i+1}-d_i\) and \(c_q=\max(3,e\log_2q+1)\). Then
\[
 \boxed{\quad
 \sum_v b_v^2+\sum_{i=0}^{s-1}\ell_i^2+(B-E)^2
 \ \le\ 2\sum_{\{u,v\}\text{ incomparable}}b_ub_v+4B+2c_qE .\quad}\tag{1}
\]
When \(B\le E\), the \(4B\) error improves to \(2B\). The pair sum is over unordered pairs. If there are only \(m\) distinct depths strictly inside \((0,E)\), the depth-gap term is at least \(E^2/(m+1)\). The inequality measures incomparable mass even when a significant part of the dyadic span is dispersed over small shifts. It also accounts for macroscopic intervals of missing cumulative depth, irrespective of how those intervals arise.

## The depth-sensitive antichain cut

Take an antichain \(\mathcal C\) of marked vertices. Omit seed roots and the ordinary vertex 3 (when \(q\ne3\)) from the marks. Replace every marked subtree by the label \(-1\), using the original multipliers \(2^{b_v}q^{j_v}\) at all unmarked vertices outside these subtrees. Let \(P_0\) be the product of resulting root labels, \(W\) the sum of dyadic valuations outside the marked subtrees, and \(a=|\mathcal C|\).

Replacing the label at \(v\) by \(-1\) changes it by a multiple of \(2^{b_v}\). Each ancestor on its path multiplies the change by its own shift multiplier and the unchanged sibling labels. Consequently the change at the root is divisible by \(2^{D_v}\). This remains valid as other incomparable marks are replaced, so
\[
 P_0\equiv F\equiv1\pmod{2^h},\qquad
 h=\min\bigl(E,\min_{v\in\mathcal C}D_v\bigr).
\]
With an empty cut take \(h=E\).

Every proxy label is an odd nonzero integer. At an unmarked vertex write \(U\ge2\) for its multiplier times the absolute product of child proxies. The absolute multiplier ratio there is \((U-1)/U\le1\) when the proxy is positive, and \((U+1)/U\) when it is negative. At each negative unmarked vertex, select one negative child. The selected links form vertex-disjoint negative paths, each beginning at a marked \(-1\) when oriented upward. Consecutive magnitudes on a path satisfy \(y'\ge2y+1\), and
\[
 \frac{y'}{y'-1}\le\frac{1+1/y}{1+1/y'}.
\]
The ratios telescope to at most 2 per marked vertex. Thus \(|P_0|\le2^{W+a}q^e\). This is the [negative-path bound](fermat-dyadic-mass-spread.md) with full subtrees deleted.

Some actual root is \(2\pmod3\), since their product is \(2\pmod3\). It has shift valuation 1. If \(q=3\), the retained shift multiplier at this root has a factor 3. If \(q\ne3\), its ordinary child 3 is an unmarked leaf, so the proxy label there is 3. In either case the root proxy has form \(6u-1\) with \(u\) an odd integer and is neither 1 nor \(-1\). It follows that \(P_0\ne1\) and \(|P_0|\ge2^h-1\). Combining the upper and lower bounds proves
\[
 \boxed{\quad h\le W+a+e\log_2q+1.\quad}\tag{2}
\]

For example, if two incomparable shifts occur at \(u,v\), marking both gives
\[
 B_u+B_v+\min(E,D_u,D_v)\le B+e\log_2q+3,
\]
provided the two marks omit the indicated low vertices. In particular two large shifts with substantial subtree span or depth require additional mass outside those two subtrees. An analogous inequality holds for any number of incomparable marks.

## Summing the cuts

For each integer \(1\le h\le E\), stop on each path at its first vertex with \(D_v\ge h\). This produces an antichain whose marked vertices satisfy \(D_{\mathrm{parent}(v)}<h\le D_v\), taking depth zero before a root. Write \(a(h)\) for their count and \(W(h)=\sum_{D_v<h}b_v\) for their visible dyadic span. For \(h\ge4\) the cut omits seed roots (depth 1) and the ordinary 3 used above (depth 3). The retained product is unchanged modulo \(2^h\). Thus \(W(h)\ge h-a(h)-c_q\) by (2), and the same inequality is automatic for \(h=1,2,3\).

Each vertex is on the frontier for at most \(b_v\) of the integers \(h\), so \(\sum_{h=1}^E a(h)\le B\). On an interval of integers \(d_i<h\le d_{i+1}\), both \(W(h)\) and \(a(h)\) are constant. Applying the inequality at its right endpoint and summing the interval gains an extra \(\ell_i(\ell_i-1)/2\) compared with merely applying it at each integer. It follows that
\[
 \sum_{h=1}^E W(h)\ge\frac{E^2+\sum_i\ell_i^2}{2}-B-c_qE.
\]
The left side is exactly \(EB-\sum_v b_v\min(D_v,E)\). Replacing \(\min(D_v,E)\) by \(D_v\) costs at most \(B\), since \(D_v\le B\le E+1\), and costs nothing if \(B\le E\). Finally
\[
 2\sum_v b_v D_v
 =B^2+\sum_v b_v^2-2\sum_{\{u,v\}\text{ incomparable}}b_ub_v.
\]
Indeed every strict ancestor pair contributes exactly once before doubling, and an incomparable pair contributes zero. Substitution proves (1).

## A single shift is paid by mass outside its ancestry and subtree

For one marked vertex \(v\) there is a stronger direct estimate without any exclusions on the mark. Let \(P\) be the product of the other seed roots. At each ancestor along the path to the root, put the shift multiplier and all sibling child labels into its even affine multiplier. Their composition has form \(r=Cv-D\), with \(C\ge1\) and \(0\le D<C\). Thus replacing \(v\) by \(-1\) gives product \(-P(C+D)\), which is negative. The depth congruence implies
\[
 2^{\min(E,D_v)}\le 1+P(C+D)\le2PC.
\]
Now write \(C=2^{D_v-b_v}q^{J_{\rm anc}}\prod s\), where \(J_{\rm anc}\) is the total charge at the strict ancestors and the product ranges over their off-path ordinary child labels. For \(D_v\le E\) this proves the exact bound
\[
 2^{b_v-1}\le Pq^{J_{\rm anc}}\prod s .\tag{3}
\]
If \(D_v=E+1\), the same assertion holds with \(b_v-2\) in the exponent.

The subtrees of the sibling labels, together with the other root components, are precisely the vertices outside the ancestors and the subtree of \(v\). Denote their total dyadic span by \(S_{\rm side}(v)\) and their charge by \(J_{\rm side}\). Their root product \(P\prod s\) is at most \(2^{S_{\rm side}(v)}q^{J_{\rm side}}\) by ordinary cancellation and gain at least 1. Consequently
\[
 b_v\le S_{\rm side}(v)+(J_{\rm side}+J_{\rm anc})\log_2q+1
\]
when \(D_v\le E\), and with an extra 1 otherwise. Neither the ancestor path nor descendants of \(v\) pay for its shift valuation in this inequality. Thus for two comparable shifts of sizes \(a,b\), their sum plus \(\max(a,b)\) is at most \(B+e\log_2q+2\). More generally, for any set of shifts along one path, their sum plus the largest is bounded by the same quantity. For a single-root packet, every shift along an initial unbranched path is bounded by \(e\log_2q+2\), regardless of the total mass in the subtree at the end of that path.

## Two large shifts

Let \(a\ge b\) be the valuations of any two distinct ordinary vertices. For comparable vertices, (3) gives \(2a+b\le B+O_{q,e}(1)\), hence
\[
 a+b\le 2E/3+O_{q,e}(1).
\]
For incomparable vertices, the two-mark cut gives \(a+2b\le B+O_{q,e}(1)\), by using each shift as a lower bound for its subtree span and for the smaller of the two cumulative depths. Together with the [individual half-span bound](fermat-half-span-transport.md) this gives \(a+b\le3E/4+O_{q,e}(1)\). Any exceptional inadmissible mark here is at a root or at 3 and has valuation at most 2, so the same asymptotic inequality still holds.

If the vertices are in distinct root components, write \(P\) for the complementary seed product at the component of the larger shift \(a\). The other component's root is at least as large as its marked vertex, so \(b\le\log_2P+1\). The [one-mark complement bound](fermat-half-span-transport.md) gives \(\log_2P\le2(E-2a)+\log_2 17\) when \(a\ge2\). Hence \(4a+b\le2E+O(1)\). The linear combination with weights \(3/7\) on \(a+2b\) and \(1/7\) on \(4a+b\) gives
\[
 \boxed{\ a+b\le 5E/7+O_{q,e}(1)\ \text{for vertices in distinct root components.}\ }
\]
These improvements place no restriction on the other shifts or on how many small shifts remain.

### A strict gap for shifts in different root components

For each fixed core \(q^e\), there is \(\eta>0\) such that,
for all sufficiently large \(t\), two shifts in different
Fermat root components obey
\[
                        a+b\le(5/7-\eta)E .
\]
This follows from the
[nonconcentration theorem for a large proper Fermat root](fermat-dyadic-mass-spread.md).

Indeed, suppose there were an escaping sequence with
\(a+b=(5/7+o(1))E\), where \(a\ge b\). The inequalities
\(a+2b\le E+O_{q,e}(1)\) and \(4a+b\le2E+O(1)\)
must both be asymptotic equalities, because a positive
linear combination of them gives the sum bound.
Hence \(a/E\to3/7\) and \(b/E\to2/7\).
The root \(r_b\) in the component of the smaller shift
is at least \(2^b-1\). It is also bounded by the
complementary seed product at the other component.
The exact one-mark estimate bounds that product by
\(17\cdot 2^{2(E-2a)}\). Thus
\(\log_2 r_b/E\to2/7\), and its entire dyadic span
differs from \(b\) by \(o(E)\), since the charge is
bounded and the component gain is below 2. This
contradicts nonconcentration with just one marked
vertex and a proper root carrying positive
logarithmic mass.

Exact comparisons of the two marks give sharper
results beyond the depth-cut estimates alone.
[Nested shifts](fermat-nested-shift-carries.md) have
\(a+b\le7E/12+3\), and [incomparable shifts](fermat-incomparable-shifts.md)
with both valuations at least 3 have
\(a+b+\min(a,b)\le E-3\) for \(E\ge32\).
