# Large cycles force independent cycles of physical suppliers

Let \(Q\) be a downstream-closed collection of repeated
origins and all their simple descendants in a unitary perfect
number. Use the actual physical rows as vertices. An edge
into a prime base \(q\) has weight \(v_q(x+1)\log q\) if its
supplier is the row \(x\). The recipient is the full row at
\(q\). Every simple recipient has just one supplier. Let
\(n\) be the number of physical rows, \(r\) the repeated
row count, and \(m\) the number of internal directed edges.
Thus \(m\le n(r+1)\). Write \(J\) for the exterior odd
input log weight and \(J_0\) for the internal direct
repeated-to-repeated log weight.

Suppose that the physical graph contains a directed cycle
with every edge of weight at least \(W\). Put
\[
             A=r(J+J_0)+\log(2n),\qquad B=4rm .
\]
If \(W\ge 2A\), the cycle is part of a union of at least
\[
  1+\left\lfloor
        \frac{\log(W/(2A))}{\log B}
     \right\rfloor
\]
linearly independent directed physical cycles.
More precisely, after \(j\) extensions of the union, all
its edges can be required to have weight at least
\(W/B^j\). Each new cycle enters the old union through
a repeated recipient from a simple row outside the old
union. In particular these new suppliers are physically
distinct, and every new cycle avoids direct repeated edges.

## The extension across a physical cut

Consider the set \(U\) of vertices of the current cycle
union, when every retained cycle edge has weight at least
\(w\). Every row in \(U\) has log height at least \(w\),
because its incoming edge on one retained cycle already
has that weight. A simple row of \(U\) has its unique
supplier in the union, so all incoming edges crossing into
\(U\) have repeated destinations.

Write \(I_U,O_U\) for the odd input and output products
and \(C_U\) for its cost. Cancelling internal valuations
gives
\[
 A_U=\frac{2^{C_U}O_U}{I_U}>1,\qquad
 A_U-1\le 2\log A_U\le 2n e^{-w}.
\]
Thus the positive integer numerator difference gives
\[
                       \log I_U\ge w-\log(2n).             \tag{1}
\]
This cut does not require the selected paths to be closed
under omitted siblings or returns.

Attach the actual exterior source and the dyadic loss
sink to the weighted physical graph. At each row, the
difference between its incoming log height and the odd
successor output is positive. The resulting exact flow
decomposes into source-to-sink paths of total weight
\(J\) and simple directed cycles. Every path or cycle
can enter \(U\) at most \(r\) times, once at each possible
repeated destination. Mark every direct repeated edge
and every edge of weight less than \(t\). The total
weight of cycles using any marked edge is at most
\(J_0+mt\), by charging each such cycle to one marked
edge and using actual edge capacity. Hence paths and
marked cycles can together account for at most
\(r(J+J_0+mt)\) of the incoming log weight in (1).

If \(w\ge2A\), use \(t=w/B\). Then (1) exceeds this last
quantity. Some unmarked cycle must enter \(U\). Its
entering source is simple and outside \(U\); its entering
edge is a new edge, ensuring linear independence of its
incidence vector from all previously selected cycles.
Add it to the union and restart with the lower threshold
\(t\). This proves the claimed bound by induction.

## Consequence for capped near-ceiling transfer

Suppose \(g=\log(D/G)\ge\gamma a\) for fixed \(\gamma>0\),
and \(Q\) is the downstream closure of a polylogarithmic
indirect binary receiver, with repeated cap \(P\le a^\theta\)
for fixed \(0<\theta<1\). The
[heavy mediated donor-cycle bound](erdos1052-multiway-direct-cross-budget.md#heavy-simple-cycles-through-the-large-donors)
provides a compressed cycle with heavy actual packets
from simple rows. Select one such packet per edge and
take its physical ancestry path from the donor.
Every edge along that ancestry supplies a simple prime
of at least the terminal supplier's height, so the
concatenation gives a physical cycle with
\[
       \log W\gg_{\gamma,\theta}
       a^{1-\theta}\log a/\log\log(a+3).
\]
Here \(W\) is itself a log weight. The exterior budget and
[multiway direct bound](erdos1052-multiway-direct-cross-budget.md)
make \(A\) polynomial in \(a\); also \(\log B=O(\log a)\).
Consequently one can take
\(\Omega_{\gamma,\theta}(a^{1-\theta}/\log\log(a+3))\)
independent cycles with every edge still of weight at
least \(\sqrt W\). The witnesses use that many distinct
physical suppliers. Several of the cycles can induce the
same cycle after contracting the simple forests.

## Contracting the retained union improves the scale loss

When the initial cycle already uses no direct repeated edge, set
\(A'=J+J_0+\log(2n)\) and \(B'=4m\). The same expansion bound holds
with \(A',B'\) in place of \(A,B\). In addition, the newly added
parts can be chosen as directed ears with disjoint internal vertices.

Indeed, the retained union \(U\) is strongly connected. Before
decomposing the flow, contract it to one vertex and discard internal
loops. The cut inflow is unchanged. Each simple source-to-sink path
or simple cycle now enters that vertex at most once, so the path and
marked-cycle bound is \(J+J_0+mt\). For \(w\ge2A'\), taking
\(t=w/(4m)\) leaves positive unmarked cycle flow through the contracted
vertex by (1). Its uncontracted segment is an ear with both ends in
\(U\) and every internal vertex outside \(U\). Close it using a simple
path in \(U\) (empty if the two ends coincide). This gives a new cycle
with no direct repeated edge. Its entering edge is new, so it increases
the cycle rank. After adding the ear, the union remains strongly
connected, and a later ear uses entirely new internal vertices.
