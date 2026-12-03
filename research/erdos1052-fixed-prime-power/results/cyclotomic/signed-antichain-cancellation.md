# Precision cancellation in signed forest substitutions

Use the setting of [signed antichain spacing for a binary seed](binary-signed-antichain-spacing.md).
Take each \(j_x=v_2(x-\sigma_x)\) to be exact. Write \(P\) for the
original product of roots and \(\widehat P\) for the product after
replacement. If
\[
  m=\min_x(j_x+C_x),\qquad
  N_m=\#\{x:j_x+C_x=m\},
\]
then
\[
  \frac{P-\widehat P}{2^m}\equiv N_m\pmod2.                    \tag{1}
\]
An odd \(N_m\) gives exact valuation \(m\). An even \(N_m\) gives
precision at least \(m+1\) and allows that higher precision in the
signed-product inequalities.

## Expansion at the replacements

At each mark write the original value as \(\sigma_x+\Delta_x\), where
\(v_2(\Delta_x)=j_x\). Regard \(\Delta_x\) as a variable. Recompute
ancestors with their original equations. The root product is a
multilinear polynomial in the marked variables, since ordinary
children have unique suppliers and the marks form an antichain.
The constant term is \(\widehat P\).

For a nonempty subset \(S\) of marks, let \(A(S)\) be the union of
their proper ancestor sets. The coefficient of \(\prod_{x\in S}\Delta_x\)
is the product of the multipliers at the vertices of \(A(S)\), times
an odd integer. To see the coefficient recursively, at an ancestor
with a nonempty required subset multiply the uniquely specified
coefficient from each child containing a member of the subset. Each
other child contributes its proxy constant, which is odd and nonzero.
The constant subtraction in an ancestor equation affects only the
empty subset. Apply the same product rule to the terminal roots.
In particular the substituted term has exact valuation
\[
  e(S)=\sum_{x\in S}j_x+\sum_{v\in A(S)}v_2(M_v).
\]
For singleton \(S=\{x\}\), this is \(j_x+C_x\). For \(|S|\ge2\),
choosing any \(x\in S\) shows \(e(S)\ge m+1\), because another
mark contributes at least one more bit. Modulo \(2^{m+1}\), exactly
the \(N_m\) singleton terms of valuation \(m\) contribute. Their
normalized values are all odd, giving (1).

## Consequence for the binary seed

Under the seed and non-unit hypotheses of the signed spacing theorem,
write \(k_-\) for the number of negative marks. If \(N_m\) is even,
replace \(m_0\) by \(\min(a,m+1)\) in that theorem's product inequality.
When \(2^{\min j_x}\ge4(2k_-+1)\), the same integer rounding gives
\[
      \sum_x j_x-k_-+m+1\le a.
\]
Indeed a clipped precision of \(a\) is impossible after adding the
strictly positive term \(\sum_x j_x-k_-\). The extra bit counts
cancellation among different marked subtrees and can apply whether
their ancestor paths are disjoint or later join.

For example, the ordinary roots of \((2^{15}+1)/9\) are 11 and 331.
Mark both roots with negative sign. Each has exact precision two, and
the two minimum terms cancel in the next bit. The proxy product is 1,
and the original root product differs from it by \(3640\), of exact
valuation three. The cofactor 9 permits the signed-product argument
even with both roots marked.

The coefficient calculation also applies at an odd core prime \(q\)
when the replacements agree with the ordinary labels modulo \(q\).
Every proxy sibling is then a unit modulo \(q\). In place of counting
minimum terms, one sums their normalized leading residues in
\(\mathbb F_q\). A zero sum again provides one extra unit of
precision.
