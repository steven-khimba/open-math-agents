# Independent frontiers charge the rolling cut precision

Use the positive defect normalization
\[
                        D=aP-c2^B>0
\]
on an interval of downward-closed cuts obtained by adjoining
one ordinary vertex at a time. Here \(P\) is the current
terminal product, \(B\) differs from the total cut shift span
by a fixed constant, and \(a,c>0\) are fixed. Assume all
new vertices are neutral. This includes late cuts of an
infinite rational-gain forest and the fixed-charge windows
of exact finite binomial packets. Let \(R_0\) bound the gain
of the vertices present by the end of the interval.

Fix a product \(X\ge1\) of ordinary terminals persistent
throughout this interval. Also mark \(m\ge2\) ordinary
upward path segments that are disjoint through the interval,
distinct from \(X\), and each have a retained vertex at its
start. Assume the highest retained label of each marked
path stays a terminal. In particular no newly adjoined vertex
joins two of the marked paths during the interval.
An event is the insertion of a vertex on a marked path.
Other insertions can occur in any order, with no bound on
their number or their branching.

At an event on path \(i\), let
\(u_j=\log_2 r_j\) be the current log labels of the marked
frontiers and \(u_i'=\log_2 p\) the new one. Write
\(d=\log_2^+(D/X)=\max(0,\log_2(D/X))\) using the defect
just before insertion. Then
\[
                  u_i'\ge\sum_{j=1}^m u_j
                        +\log_2 a-d-\log_2(1+1/p).
 \tag{1}
\]
Thus, if \(N\) events occur, their total normalized
defect cost satisfies
\[
 \sum_{\mathrm{events}} d\
 \ge\sum_{\text{event on }i}\ \sum_{j\ne i}u_j
      -\sum_{j=1}^m(u_j^{\rm end}-u_j^{\rm start})
      +N\log_2 a-\log_2 R_0 .
 \tag{2}
\]
When \(a\) is the positive integer numerator of a rational
gain, its log contributes nonnegatively. No bound on \(D\)
or order condition on \(X\) is needed.

Indeed, the next vertex satisfies
\(p+1=2^b\prod_{v\text{ consumed}}v\).
Let \(Y\) be the product of the unconsumed terminals.
The [rolling ledger](rolling-defect-digit-budget.md) gives
\(D'=2^bD-aY>0\). Every other marked frontier is
unconsumed, as is \(X\). Therefore
\[
 2^b D > aX\prod_{j\ne i}r_j,
 \qquad
 p+1\ge2^b r_i .
\]
Taking logarithms proves (1), even with \(\log_2(D/X)\)
in place of \(d\). Sum over the marked events. The changes
\(u'_i-u_i\) telescope on each path, and the sum of
\(\log_2(1+1/p)\) over the events is at most \(\log_2R_0\).
This gives (2) with a single bounded gain correction for the
whole interval.

## A bounded number of updates under good precision

For example, suppose all marked frontiers stay in
\([2^{\eta x},2^x]\), \(0<\eta<1\), and
\(D/X\le2^{\epsilon x}\) at every event.
If \(\epsilon<(m-1)\eta\), (2) gives
\[
 N\le
 \frac{m(1-\eta)+x^{-1}\log_2R_0}
      {(m-1)\eta-\epsilon}
\]
for integer \(a\ge1\). This allows arbitrarily many unmarked
leaves and insertions. Conversely, many updates on independent
high paths in one polynomial-height interval force a large
normalized defect at a positive share of the events if
their normalized defects have any fixed exponential upper
cap. Equation (2) makes the required aggregate explicit.

There is also a round formulation not restricted to such an
interval. Suppose \(a\ge1\) and \(D/X\le2^d\), where \(d\ge0\),
at every marked event. Subtract \((d+1)/(m-1)\) from each frontier
log and assume the resulting initial values are positive.
Then (1) shows that the new normalized value on an updated
path is at least the sum of all the old normalized values.
As a result, every completed round in which each side
updates at least once multiplies the minimum normalized
frontier by at least \(m\). The update order and the
number of intermediate mergers off the paths are immaterial.

For two paths, choose one event from each successive run
of updates on the same path. Let their new log labels be
\(z_1,z_2,\ldots\), in order, and let \(d_j\) be their
normalized defect costs. Since the frontiers only increase,
for \(j\ge3\),
\[
 z_j\ge z_{j-1}+z_{j-2}-d_j-\log_2(1+1/p_j)
\]
when \(a\ge1\). For uniform \(d_j\le d\), the \(z_j-d-1\)
therefore grow at least as the Fibonacci recurrence, once
the first two are positive. Each alternation forces a large
jump unless the preceding exact defect pays for it.

## Unmarked insertions and spectator turnover

If an insertion lies on none of the marked paths, it
does not consume any marked frontier. At that step the
same positivity bound instead gives
\[
              b>\sum_{j=1}^m u_j+\log_2 a-\log_2(D/X).
\]
Thus the log height of an off-path vertex is at least
the sum of the current path log heights minus the normalized
defect cost and the vertex's own gain correction.

More generally, at any step with \(b\le g\) and
\(D/X\le\delta\), every unconsumed terminal outside \(X\)
has label less than \(2^g\delta/a\).
Consequently a rolling interval of uniformly bounded
shifts and normalized defects must consume every larger
unmarked terminal immediately on the next step. In a late
cofinal exhaustion, every ordinary prime below the fixed
threshold that can be consumed has already been consumed.
During such an interval all unmarked survivors are then
fixed permanent primes. Every new large vertex except the
last is consumed by its immediate successor. This
conclusion needs no equality between the endpoint
defects and no bound on the number of earlier leaves.

Under these uniform bounds, the survivor variation in the
[rolling digit budget](rolling-defect-digit-budget.md)
vanishes on a sufficiently late interval. In the repeated-3
case the shifts are all odd. If the reduced modulus has the
odd half-complement property of period \(L\), the budget then
forces at least
\[
  \frac{\lfloor\Delta B/L\rfloor |I|-L-|J(A)|}
       {4\log_2(1+\delta)}
\]
of its boundary cuts to have \(D\ge X\), where \(A=aY/X\)
is fixed and \(I\) is the periodic signed digit sum.
Here \(\Delta B\) is the whole interval's dyadic span.
If \(\delta<1\), every boundary is below \(X\) and the
numerator itself must be nonpositive.
