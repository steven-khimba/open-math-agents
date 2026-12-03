# A quantitative descendant bound for a highly congruent charged vertex

Let a finite ordinary tree have root \(r\) and vertices satisfying
\[
  p+1=2^{b_p}q^{j_p}\prod_{c\text{ child of }p}c,\qquad
  b_p\ge1,\quad \sum_p j_p\le E ,
\]
where \(q\) is an odd prime. Assume \(j_r>0\) and \(r\equiv1\bmod
2^M\) with \(M\ge2\), so \(b_r=1\).
Let \(N\) count just the vertices whose entire path from the root,
including themselves, has \(b_p<M\). Then
\[
  M+1 \le \bigl(4+\lceil\log_2(q^E)\rceil\bigr)\,2^{N-1}.
\]
In particular a charged Fermat root in the \(3^e\) core has an
unbounded number of ordinary descendants if \(t\) is unbounded,
even after cutting off all subtrees starting at a shift of
\(2\)-valuation at least \(t+2\).

For each cutoff \(2\le k\le M\), replace any vertex with
\(b_p\ge k\) by the integer \(-1\), discarding its descendants in
the recursion, and evaluate the rest by the same shift equations.
The resulting integer \(r_k\) is congruent to \(r\bmod 2^k\).
The root coefficient contains \(q\), so \(r_k\equiv-1\bmod q\)
and \(r_k\ne1\). All evaluated values are odd. At each retained
vertex, its absolute value is at most \(2^{b_p+1}q^{j_p}\) times
the product of the absolute values of its evaluated children.
Cut vertices contribute magnitude 1. Hence, if \(\beta_p\)
is the maximum \(b\)-value along the root path to \(p\),
\[
  2^k \le |r_k-1|
  \le 2^{1+\sum_{\beta_p<k}(b_p+1)} q^E.
\]
Put \(C=1+\lceil\log_2(q^E)\rceil\). Order the \(N\) retained
vertices by \(\beta_p\), putting the root first. For each later
vertex \(i\) with \(\beta_i\ge2\), use \(k=\beta_i\) to obtain
\[
 b_i\le\beta_i\le C+\sum_{j<i}(b_j+1).
\]
The same bound for \(\beta_i=1\) is immediate. The first
partial sum \(C+b_r+1\) is \(C+2\); at each subsequent vertex the
partial sum plus one increases by at most a factor of two.
Applying the cutoff inequality with \(k=M\) gives the result.
For a Fermat seed divisor one can take \(M=t+2\) by multiplicative
order and quadratic reciprocity for 2. At least one Fermat root
is \(2\bmod3\), so the conclusion applies to at least one tree.
