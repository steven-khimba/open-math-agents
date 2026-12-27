# Quarter-layer budgets in the ordinary placement case

This analysis uses only the earlier cut constraints. See [Distance66](Distance66.md) and [Cube66](Cube66.md) for subsequent arithmetic restrictions.

Use the notation of [Top64](Top64.md), but take the ordinary alternative

\[
 d\leq\max(x,2u-1).                                  \tag{1}
\]

This note applies the \(t=1/4\) layer of
[Layers64](Layers64.md) simultaneously to the three incoming products
\(P,I,Q\) and the three side products \(a,m,lC\). The result is a clean
placement simplex and a complete list of the nine possible quarter
attachments. Cut budgets alone do not eliminate any of the nine open
placement types.

As in [Third65](Third65.md), direct attachment means attachment to the
identified two-layer configuration, possibly through a chain whose total
extra and side factors have logarithm \(o(H)\). An additional half-height
core row remains a separate containment alternative.

## Two half-mass simplices

Put

\[
 p=x,\qquad i=u-1/2,\qquad q=1-u-x,
\]

and

\[
 \alpha=b,\qquad \mu=s-1/2,\qquad \delta=d.
\]

These are exactly the normalised logarithmic budgets

\[
 (p,i,q)=\frac1H(\log P,\log I,\log Q),
\]

and

\[
 (\alpha,\mu,\delta)=\frac1H(\log a,\log m,\log(lC)).
\]

The identities in Top64 become

\[
 p+i+q=1/2,qquad
 \alpha+\mu+\delta=1/2,                         \tag{2}
\]

with all six coordinates nonnegative. The ordinary placement inequality
(1) is simply

\[
 \delta\leq\max(p,2i).                           \tag{3}
\]

Thus all the size information relevant to the third layer is contained in
two half-mass triangles and the one-sided constraint (3).

## Both physical quarter jumps

At scale \(1/4\), Layers64 supplies an individual physical input \(r_3\)
and an individual physical output \(z_3\), each of logarithmic weight in
\([1/4,1/2]\) in \(H\)-units. Under direct attachment, \(r_3\) divides one
of \(P,I,Q\), according as its target lies on the long leg, short leg, or
common segment. Similarly, \(z_3\) divides one of \(a,m,lC\), according as
its source lies on the long leg, short leg, or common segment.

Consequently

\[
 \max(p,i,q)\geq1/4,qquad
 \max(\alpha,\mu,\delta)\geq1/4.                 \tag{4}
\]

If the maximum on either side is strictly greater than \(1/4\), it is
unique. If two coordinates are at least \(1/4\), they are both exactly
\(1/4\) and the third is zero. These boundary ties are the only way two
quarter-sized physical attachments can be supported on the same side of
the ledger.

The input alternatives are

\[
\begin{array}{c|c|c}
\text{target location}&\text{large budget}&\text{parameter form}\\ \hline
\text{long leg}&p\geq1/4&x\geq1/4\\
\text{short leg}&i\geq1/4&u\geq3/4\\
\text{common segment}&q\geq1/4&p+i\leq1/4.
\end{array}                                                     \tag{5}
\]

The output alternatives are

\[
\begin{array}{c|c|c}
\text{source location}&\text{large budget}&\text{parameter form}\\ \hline
\text{long leg}&\alpha\geq1/4&b\geq1/4\\
\text{short leg}&\mu\geq1/4&s\geq3/4\\
\text{common segment}&\delta\geq1/4&d\geq1/4.
\end{array}                                                     \tag{6}
\]

Equations (5) and (6) give nine possible placements for the exterior
quarter path.

## The only linear interaction

Constraint (3) affects only a common-segment output. If
\(\delta\geq1/4\), then necessarily

\[
 p\geq1/4\quad\hbox{or}\quad i\geq1/8.             \tag{7}
\]

Thus a quarter output from the common segment requires either a
quarter-capable long-leg input budget, or at least an eighth of input mass
on the short leg.

For example, if the input itself is on the common segment, then
\(q\geq1/4\), so \(p+i\leq1/4\). Apart from the boundary point
\((p,i,q)=(1/4,0,1/4)\), a simultaneous common-segment output forces

\[
 i\geq1/8,qquad p\leq1/8.                         \tag{8}
\]

In the original variables this places the common-to-common ordinary chord
in

\[
 5/8\leq u\leq3/4,qquad x\leq3/4-u,               \tag{9}
\]

again apart from the boundary point. This is a genuine localisation, but
not a contradiction.

If the input is on the short leg, then \(i\geq1/4\), and (3) places no
further restriction because \(2i\geq1/2\geq\delta\). If it is on the long
leg, (3) is automatic whenever \(\delta\leq p\), but also permits
\(\delta>p\) when \(2i\) is larger.

## All nine open cells are feasible

No other exclusion follows from (2)--(4). The following interior examples
show this directly. All entries are normalised log budgets and each listed
large coordinate is strictly greater than \(1/4\).

For a long-leg input use

\[
 (p,i,q)=(3/10,1/20,3/20).
\]

For a short-leg input use

\[
 (p,i,q)=(1/20,3/10,3/20).
\]

For a common-segment input paired with a long- or short-leg output use

\[
 (p,i,q)=(1/20,1/20,2/5).
\]

The output triples

\[
 (\alpha,\mu,\delta)=(3/10,1/5,0)
 \quad\hbox{and}\quad
 (1/5,3/10,0)
\]

give respectively long- and short-leg outputs and satisfy (3) for every
input triple.

For a common-segment output use

\[
 (\alpha,\mu,\delta)=(1/10,1/10,3/10).
\]

This pairs with the long-leg and short-leg input examples because
\(3/10\leq\max(p,2i)\). For a common-to-common example take instead

\[
 (p,i,q)=(1/20,3/20,3/10),qquad
 (\alpha,\mu,\delta)=(1/10,1/10,3/10),             \tag{10}
\]

where equality holds in (3). Hence every one of the \(3\times3\) cells has
an open feasible point. The ordinary placement inequality plus both
quarter cut budgets cannot finish the argument by convex geometry alone.

## Topological meaning of the nine cells

The exterior path begins at the output location in (6) and ends at the
input location in (5). If the two locations lie on the same directed leg,
their order decides whether the exterior path cuts off a simple subcycle or
returns through the rest of the theta graph. If they lie on different legs,
the path creates another theta graph sharing the split, merge, or part of
the common segment.

These shared pieces prevent a direct sum of the rotated-cycle bounds in
[Split63](Split63.md). Contracting a shared piece charges its positive
budget to a coefficient. The examples above show that the charged budget
can be macroscopic in every placement cell.

The two large quarter payments are nevertheless useful physical markers.
They identify one actual factor on each side, rather than only aggregate
mass. A further arithmetic argument may therefore work cell by cell:

1. same-leg cells need an adjacent-prefix or return-spacing obstruction;
2. different-leg cells need a shared-segment version of the two-path defect;
3. common-to-common needs the localised range (9) plus a second independent
   congruence.

## Containment and remaining scope

If a third-layer endpoint first meets an additional row of height
\(1/2+o(1)\) outside the selected two-layer graph, the factor need not divide
one of the six displayed products at the first contact. As in Third65, one
must either compress the mediating chain with total coefficient log
\(o(H)\), or retain the additional row as a new macroscopic branch.

Therefore the rigorous outcome is:

* under direct or negligibly mediated attachment, the ordinary case lies
  in the nine cells (5)--(6), with the common-output restriction (7)--(9);
* all nine cells survive the current linear and cut constraints;
* without containment, an additional half-height core branch remains.

The next gain cannot come from another use of the quarter mass sums alone.
It must use the two marked physical payments in an integer identity, or
prove that shared segments can be removed without paying their full
macroscopic coefficient budget.
