# Two-sided bounds for a chain of same-target suppliers

Fix a finite set \(R\) containing all repeated odd bases
in the groups under consideration. Let \(w=p^e\) be one
odd origin, with \(p\in R\), and fix a repeated receiver
\(q\in R\). Use the
[compressed supplier decomposition](erdos1052-compressed-suppliers.md).
Mark some simple rows that supply \(q\), assuming the marked
rows lie on one ancestor path. The rest of the group may
branch arbitrarily, with any number of roots. Enumerate the
marked rows \(x_1,\ldots,x_r\) from the origin towards the
descendants, and put
\[
  L=\log w,\qquad H_i=v_q(x_i+1)\log q.
\]
Let \(W\) be 1 plus the group's dyadic cost in log units,
the log weight of its transfers to other receiving bases,
and the log weight of its transfers to \(q\) from unmarked
rows, including the origin if applicable. Define
\[
  Z_i^-=W+\sum_{j<i}H_j,\qquad
  Z_i^+=W+\sum_{j>i}H_j,\qquad
  F_L(Z)=Z\bigl(1+\log^+(L/Z)\bigr).
\]
Here \(\log^+t=\max(0,\log t)\). Then
\[
  H_i\ll_R F_L(Z_i^-),\qquad H_i\ll_R F_L(Z_i^+).
  \tag{1}
\]
For \(p=q\), the first bound can be strengthened to
\(H_i\le Z_i^-+\log 2\).

In particular, given \(\theta>0\), if a marked row supplies
at least \(\theta L\) while \(W=o(L)\), there is an
\(\epsilon>0\) depending only on \(R,\theta\) such that at
least \(\epsilon L\) of marked transfer lies on each side
of that row for sufficiently large \(L\). Both sides
contain
\[
  \gg_{R,\theta}
    \frac{\log(L/W)}{\log\log(L/W)}
\]
marked rows as \(L/W\to\infty\).

## The bound from the ancestors

Fix one marked row \(x=x_i\), and write \(h=v_q(x+1)\).
Fold the side subtrees along its ancestor path, along with
the other roots at the origin. This gives
\[
  w=Ux-V,\qquad 0<V<U .
\]
Each simple ancestor is an even multiplier followed by
subtracting 1. At the final odd origin the multiplier is
also even and its final subtraction is 1. These recurrences
give the displayed sign bounds even when \(x\) is itself
a simple root. In particular
\[
 U<\frac{w}{x-1}\le\frac w2.
 \tag{2}
\]
For a folded simple subtree with root \(y\), cost \(c\)
and transfer \(D'\), cancellation gives
\(y A'=2^cD'\), where \(A'>1\) is its abundance. Thus
\(y<2^cD'\). Applying this to the folded subtrees gives
\(\log U\le Z_i^--1\). Every marked row outside the
subtree of \(x_i\) is an ancestor, and the other costs and
weights involved are included in \(W\).

Since \(q^h\mid x+1\), the folded equation gives
\[
  q^h\mid w+U+V .
\]
If \(p=q\), then \(h\le e\) by the full valuation balance.
Hence \(q^h\mid U+V\), giving
\(H_i\le\log(U+V)<\log(2U)\).

For \(p\ne q\), apply Theorem 2 of
[Yu, *p-adic logarithmic forms and group varieties II*](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf#page=3)
with ordered bases \(p,-(U+V)\) and coefficients \(e,-1\).
Both bases are \(q\)-adic units by the divisibility above,
and their multiplicative expression minus one is nonzero.
The fixed field \(\mathbb Q(i)\) contains the required root
of unity and is unramified at odd \(q\). The last coefficient
is a \(q\)-adic unit, so (1.13) holds and \(B_n=1\) is
admissible. Put \(H=1+\log U\). With \(p,q\) fixed, the
two terms in Yu's maximum are bounded by constants times
\(H(1+\log(1/\delta))\) and \(\delta\max(3,e)\).
The permissible upper bound on \(\delta\) is a positive
constant, since the base preceding the last one is \(p\).
Taking \(\delta\) to be a sufficiently small fixed multiple
of \(\min(1,H/e)\) gives
\[
  h\ll_{p,q}H\bigl(1+\log^+(e/H)\bigr).
\]
The function \(F_L\) is increasing, and \(H\le Z_i^-\).
Since \(p,q\) belong to \(R\), this proves the first inequality
of (1).

## The bound from the descendants

Write \(x+1=q^h K\), where \(K\) is even and positive.
The same folded equation now gives the positive approximation
\[
  0<1-\frac{w}{q^hUK}
    =\frac{U+V}{q^hUK}<q^{-h}.
  \tag{3}
\]
Indeed \(q^hUK=U(x+1)=w+U+V\), and (2) gives
\(w+U+V<w+2U\le2w\). Thus every prime exponent in the
positive integer \(q^hUK\) is \(O_R(L)\).

Write \(UK=GJ\), where \(G\) is supported on \(\{2\}\cup R\)
and \(J\) is the product of the simple roots folded into
\(U\) or \(K\). Those roots lie in side subtrees off the
ancestor path, in the other trees at the origin, or below
\(x\). The last set consists of the simple children of
\(x\). These folded subtrees are disjoint. They contain
no marked ancestor of \(x\), and their costs and transfers
therefore give
\[
  \log J\le Z_i^+-1 .
\]
This follows again from \(y<2^cD'\) for the root of each
folded subtree.

Take logarithms in (3). The absolute value of
\(\Lambda=\log(w/(q^hGJ))\) is at most \(2\exp(-H_i)\).
Apply
[Matveev, Corollary 2.3](https://www.mathnet.ru/eng/im314)
to the fixed positive bases in \(\{2\}\cup R\), and put
\(J\) last when \(J>1\), with coefficient \(-1\) and height
parameter \(1+\log J\). The form is nonzero by (3). With the
weighted \(B\) of (1.3), the coefficient parameter is at most
a constant times \(1+L/(1+\log J)\). Thus
\[
  -\log|\Lambda|
  \ll_R (1+\log J)\bigl(1+\log^+(L/(1+\log J))\bigr).
\]
If \(J=1\), omit its logarithm. The fixed-base bound is
\(O_R(1+\log L)\), as in the same display. This proves the
second inequality of (1), including \(p=q\).

To see the mass assertion, divide (1) by \(L\) and use
\(t(1+\log^+(1/t))\to0\) as \(t\to0^+\). Each \(Z_i^\pm\)
must be a positive fraction of \(L\) when \(H_i\ge\theta L\).
For the count of marked rows, on either side start at the
corresponding end of the chain with a running mass \(Z=W\).
At each step (1) bounds the added transfer by
\(O_R(Z(1+\log(L/W)))\) for \(W<L\), since \(Z\ge W\).
Reaching a positive fraction of \(L\) therefore takes at
least a constant times \(\log(L/W)/\log\log(L/W)\) steps
as \(L/W\to\infty\).

## What survives without a single chain

For arbitrary marked suppliers, fix one row \(x\) and
let \(A,B,C\) be the total marked weight at strict
ancestors, strict descendants, and incomparable rows.
The same folding gives the bound from the ancestors
with \(W+A+C\) and the bound from the descendants
with \(W+B+C\). Thus a marked row of weight at least
\(\theta L\) with \(W=o(L)\) requires either two-sided
weight along comparable paths or a positive fraction
of the origin's weight in incomparable branches.

The two numerical inequalities still allow many
suppliers. For example take formal weights
\(H_i=2^{n-|i|}\) for \(-n\le i\le n\), with total
\(L=3\cdot2^n-2\). The smaller strict side sum at
every \(i\) is \(H_i-1\). Hence both inequalities hold
even with constant one, and with \(W=2n+2=o(L)\)
there is also room for the unit dyadic cost of each
site. This is a sequence of weights satisfying the
inequalities. A contradiction for actual prime rows
requires further constraints on the successor factors.
