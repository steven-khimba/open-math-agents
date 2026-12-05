# Upward simple feedback forced by a near-ceiling transfer

Let \(n\) be unitary perfect, \(a=v_2(n)\), and let \(D\) be its
binary transfer, \(G=2^{1+\lfloor\log_2D\rfloor}-D\).
Assume \(D\) dominates the binary budget and \(G\le D^{1-\delta}\)
for a fixed \(\delta>0\). For all sufficiently large \(a\), the
[local receiver sieve](erdos1052-local-receiver-sieve.md) supplies
an indirectly fed repeated base \(p\le(\log(a+3))^{O(1)}\).
Let \(Q\) be its downstream closure of repeated groups, including
the simple descendants of their repeated rows. Write \(r\)
for its number of repeated bases and \(P\) for the largest
such base. The receiving bases outside this closure are unrestricted.

Call the height of a physical row \(x\) its bit length
\(\log_2 x\) for the following inequalities. For every simple
row \(y\) in \(Q\), let \(w_y\) be the total log weight it
sends to repeated bases in \(Q\) whose full repeated rows
are strictly larger than \(y\). Put \(\theta_y=w_y/\log_2y\);
then \(0\le\theta_y\le1\). If \(P\le a^\alpha\) for a fixed
\(0<\alpha<1\), then
\[
       \sum_{y\ {\rm simple\ in}\ Q}\theta_y
       \gg_{\alpha,\delta}
       \frac{a^{1-\alpha}\log a}{\log\log(a+3)}.      \tag{1}
\]
In particular a small receiver reaching only repeated bases
below \(a^\alpha\) needs at least this many simple rows
that feed a larger physical row. The same lower bound
applies to the dyadic cost of those rows.

## A cut at a physical row height

This argument refines the [ascending-supply cut](erdos1052-ascending-supply-cut.md) by separating the direct-transfer allowance, using the actual supplier fractions, and applying the result to the closure of the forced small receiver.

Let \(H\) be the largest height in \(Q\), \(K\) its total
dyadic cost, and \(I\) its odd input product from outside
\(Q\). For any threshold \(t\le H\), keep the physical rows
of height at least \(t\). Cancel transfers within this set,
counting each odd valuation individually. If \(I_t,O_t\)
are its odd input and output and \(C_t\) its dyadic cost,
its abundance is \(A_t=2^{C_t}O_t/I_t>1\).
Thus \(2^{C_t}O_t-I_t\) is a positive integer. Since
\[
 A_t-1\le 2\log A_t\le 2K\,2^{-t},
\]
we get \(\log_2 I_t\ge t-\log_2(2K)\).
The threshold is valid even when it equals the height of
one of the rows, because those rows are kept.

The cut receives at most \(\log_2 I\) from outside \(Q\).
No low row can pay a higher simple prime, since a simple
child of \(x\) is at most \((x+1)/2\). A low simple row
can therefore supply at most \(w_y\) to this cut. Bound
the total direct odd transfers between distinct repeated
bases of \(Q\) by \(B_{\rm dir}\). Then every threshold
\(t\le H\) satisfies
\[
 t\le A+\sum_{\substack{y\ {\rm simple}\\\log_2y<t}}w_y,
 \qquad A=\log_2 I+\log_2(2K)+B_{\rm dir}.
 \tag{2}
\]
For \(Q\) downstream closed, \(\log_2 I\le\log_2D\).
Indeed the complement of \(Q\) receives no payment from
\(Q\), and its entire outgoing weight into \(Q\) is at most
its binary input weight by summing the positive group
losses over the complement. Adding the direct binary
input to \(Q\) proves the assertion.

## Paying for successive upward heights

Order the simple rows with \(w_y>0\) by increasing height,
as \(y_1,\ldots,y_m\). At \(t=\log_2 y_i\), (2) gives
\[
 \log_2 y_i\le A+\sum_{j<i}w_{y_j}.
\]
Thus inserting row \(i\) multiplies the running upper
bound by at most \(1+\theta_{y_i}\). Applying (2) also at
\(t=H\) gives the weighted inequality
\[
  H\le A\prod_{i=1}^{m}(1+\theta_{y_i}),
  \qquad \sum_i\theta_{y_i}\ge\log H-\log A.
  \tag{3}
\]
This recursion charges only rows that send actual payments
upwards in physical height. Rows sending all their weight
to smaller full receiving rows do not appear in the product.

Use [joint LTE accounting](erdos1052-small-receiver-scc-escape.md#direct-receipts-from-one-exponent-share-its-valuation-budget)
for the direct bound. For each fixed donor \(q^{e_q}\), its
exponent-dependent terms sum to at most \(\log_2 e_q\)
over all receiving primes, since they use distinct prime
parts of \(e_q\). The other terms give at most
\(O(rP\log(3P))\) for that donor. Consequently
\[
 B_{\rm dir}\ll r^2P\log(3P)+r\log(3+H),\qquad
 A\ll 3+a+r^2P\log(3P)+r\log(3+H).
\]

Finally every physical residual row is at least \(D/G\),
since residual abundance is \(1+G/D\). The
[downstream determinant bound](erdos1052-terminal-component-determinant.md#extending-the-bound-across-several-components)
at \(p\) gives
\[
 \log(D/G)\ll \log p\,[1+r\log(3+H)].
\]
Use \(\log(D/G)\gg_\delta a\), \(\log p\ll\log\log(a+3)\),
and \(r\le\pi(a^\alpha)\ll_\alpha a^\alpha/\log a\).
It follows that \(\log H\gg_{\alpha,\delta}
a^{1-\alpha}\log a/\log\log(a+3)\).
Meanwhile \(\log A=O(\log(a+3)+\log(1+\log H))=o(\log H)\)
in this regime. Equation (3) proves (1).

The weighted estimate also limits leakage in a nearly
maximal height hierarchy. Since
\[
 \log_2(1+\theta)\le1-(1-\theta)/(2\log2)
 \qquad(0\le\theta\le1),
\]
we have \(\sum_i(1-\theta_{y_i})\le
2\log2\,\bigl[m-\log_2(H/A)\bigr]\).
Thus if few upward rows are available beyond the number
needed for the height growth, their output must be mostly
upward. Large receiving bases within \(Q\), or many simple
rows making upward payments, remain possible in general.


## Expiring payments and nearly maximal heights

For each upward payment from a simple row of height \(y\)
to a repeated full row of height \(z>y\), let \(w\) be its
log weight. Instead of using every upward payment from a
lower row in (2), keep only payments crossing the actual
threshold \(y<t\le z\). For \(H>A\), integrate
\(t-A\le\sum_{y<t\le z}w\) against \(dt/t^2\) from \(A\)
to \(H\). This gives
\[
 \log(H/A)+A/H-1
 \le\sum_{y<z}w\left(\frac1{\max(A,y)}-\frac1z\right)_+
 \le\sum_{y<z}\left(\frac{w}{y}-\frac{w}{z}\right).
\]
Here \(w/z\) is the fraction of the receiving exponent
supplied by the payment. In particular a payment covering
at least \(1-\varepsilon\) of the receiving exponent
contributes at most \(\varepsilon w/y\) to the last bound,
since \(w/y\le1\). This distinguishes a large payment
from one that actually supports growth across many cutoffs.

The last cutoff also imposes a constraint near equality in
the unweighted bound \(H\le A2^m\). The largest physical
row is repeated, because any simple row is below its repeated
origin. Let \(u_i\) be the upward weight from rank \(i\) that
goes to this largest row. From (2), \(w_{y_i}\le A2^{i-1}\).
At the last cutoff only \(u_i\) contributes, so
\(H\le A+\sum_i u_i\). If \(H\ge(1-\varepsilon)A2^m\), then
\[
 \sum_i (A2^{i-1}-u_i)\le\varepsilon A2^m .
\]
Thus every rank individually satisfies
\(u_i\ge A2^{i-1}-\varepsilon A2^m\), and the combined upward
weight sent to other receivers is at most \(\varepsilon A2^m\).
In particular the last supplier sends at least
\((1/2-\varepsilon)H\) bits to the largest repeated row
when \(\varepsilon<1/2\).
