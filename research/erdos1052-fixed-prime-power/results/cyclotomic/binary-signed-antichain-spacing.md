# Signed antichain spacing for a binary seed

Let the ordinary root product \(P\) of a supplier forest satisfy
\(dP=2^a+1\), with \(a\ge2\) and \(d\) a positive integer. Each
vertex is \(M\prod_c c-1\), where \(M\) is
positive and even and the product runs over its ordinary children.
Choose a nonempty antichain of marked vertices \(x\). Give each a
sign \(\sigma_x\in\{1,-1\}\) and an exponent \(j_x\ge1\) with
\(x\equiv\sigma_x\pmod{2^{j_x}}\). Let \(C_x\) be the sum of the
2-adic valuations of the multipliers on the proper ancestors of
\(x\), \(k_-\) the number of negative marks, and
\(m=\min_x(j_x+C_x)\).

Suppose \(d>1\) or some unmarked ordinary terminal has multiplier
greater than 2. The first condition holds with \(d=3^{v_3(2^a+1)}\)
for odd \(a\) in the repeated-3 setting. The second holds in a pure
Fermat \(3^e\) packet with \(a=2^t\), \(t\ge1\), if a charged
terminal is left unmarked. Then, with \(m_0=\min(a,m)\),
\[
 (2^{m_0}-1)\prod_{\sigma_x=-1}(2^{j_x-1}-1)
             \prod_{\sigma_x=1}2^{j_x}\le2^a+1.                 \tag{1}
\]
In particular, writing \(h=\min_x j_x\), if
\(2^h\ge4(2k_-+1)\) then
\[
  \sum_x j_x-k_-+\min_x(j_x+C_x)\le a.                        \tag{2}
\]
The negative marks include local dyadic valuations of ordinary
shifts. Positive marks contribute valuations of \(x-1\), which need
not be recorded by the local shifts.

## Proof

Replace every marked \(x\) by \(\sigma_x\) and recompute proper
ancestors with the same multipliers. Each recomputed value is an odd
nonzero integer. At a product of children, each error propagates
with at least its current precision, and the even multiplier adds
its 2-adic valuation. Thus the new root product \(\widehat P\) obeys
\(d\widehat P\equiv1\pmod{2^{m_0}}\). If \(d>1\), the integer
\(d\widehat P\) differs from 1. Otherwise the unmarked terminal in the
hypothesis either stays fixed, in which case it remains an ordinary
prime, or is recomputed with multiplier at least four and has
absolute value at least three. In either case
\(|d\widehat P|\ge 2^{m_0}-1\).

For clarity, the possible unit exception also has a precise
characterization. If \(\widehat P=1\), every root has absolute value
one. Any child of absolute value greater than one forces its parent's
absolute value to be still larger. Therefore there can be no unchanged
ordinary subtree outside the marks and their ancestors. Every
recomputed vertex has proxy value one, and the product in its shift
must be two. This forces multiplier two and an even number of directly
attached negative marks at each recomputed vertex. At the root level,
the number of negative marks must also be even. Conversely, these
conditions give \(\widehat P=1\).

The ratio of the absolute recomputed product to the original product
is bounded by
\[
  \frac{|d\widehat P|}{2^a+1}\le 2^{k_-}\prod_x\frac1{x-1}.
\]
Indeed a positive proxy shift gives a local factor at most one. For a
negative proxy shift, choose a negative child. These choices give
pairwise disjoint paths ending at distinct negative marks. If \(y\)
and \(z\) are the absolute child and parent labels along one of these
paths, then \(z\ge2y+1\) and
\(z/(z-1)\le(1+1/y)/(1+1/z)\), so the total local factor is at most
2 per negative mark. The factors from the original ancestor gains
are at most \(\prod_x x/(x-1)\) by telescoping each path from a mark,
with overlaps counted in the upper bound. Multiply by the initial
replacement fractions \(\prod_x1/x\) to get the claimed ratio.
For negative marks, \((x-1)/2\ge2^{j_x-1}-1\). For positive marks,
\(x-1\ge2^{j_x}\). The lower bound for \(|d\widehat P|\) gives (1).

Every ordinary label is at most \(2^a+1\), so \(h\le a\), and also
\(h\le m_0\). The errors when replacing the factors in (1) by their
powers of two have sum at most \((2k_-+1)2^{-h}\). Under the extra
hypothesis their product is therefore at least \(3/4\). If the
combined exponent \(m_0+\sum_x j_x-k_-\) exceeded \(a\), the left side
of (1) would exceed \(2^a+1\). As \(\sum_xj_x-k_->0\), this also forces
\(m<a\), and proves (2).

The proof uses the same product propagation as [signed spacing in
an odd core packet](core-charge-antichain-spacing.md). The cofactor or
unmarked terminal condition eliminates the unit exception in the
binary seed identity.
